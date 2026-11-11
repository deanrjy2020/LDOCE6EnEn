"""I/O fault injection and seeded byte-preservation properties."""
import errno
import hashlib
import json
from pathlib import Path
import random
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import dictionary_tools as dt

RAW = b'a\r\n<span>first</span>\r\n</>\r\na\n<div>second</div>\n</>'


class FaultyFile:
    def __init__(self, stream, operation):
        self.stream = stream
        self.operation = operation
        self.calls = 0

    def __getattr__(self, name):
        return getattr(self.stream, name)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return self.stream.__exit__(*args)

    def write(self, data):
        if self.operation == "write":
            self.stream.write(data[:max(1, len(data) // 2)])
            raise OSError(errno.ENOSPC, "simulated disk full")
        return self.stream.write(data)

    def readline(self, *args):
        self.calls += 1
        if self.operation == "read" and self.calls == 4:
            raise OSError(errno.EIO, "simulated read failure")
        return self.stream.readline(*args)


class DictionaryIOTests(unittest.TestCase):
    def setUp(self):
        base = ROOT / "build" / "tests"
        base.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=base)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "original.txt"
        self.source.write_bytes(RAW)
        self.project = self.root / "project"

    def assert_clean(self):
        self.assertEqual(self.source.read_bytes(), RAW)
        self.assertEqual(list(self.root.glob(".dict-*")), [])

    def test_split_partial_write_failure_cleans_up_and_can_retry(self):
        real = Path.open
        def opened(path, mode="r", *args, **kwargs):
            stream = real(path, mode, *args, **kwargs)
            return FaultyFile(stream, "write") if mode == "xb" else stream
        with patch.object(Path, "open", opened):
            with self.assertRaises(OSError) as caught:
                dt.split_dictionary(self.source, self.project)
        self.assertEqual(caught.exception.errno, errno.ENOSPC)
        self.assertFalse(self.project.exists())
        self.assert_clean()
        dt.split_dictionary(self.source, self.project)
        dt.merge_dictionary(self.project, self.root / "retry.txt", pristine=True)
        self.assertEqual((self.root / "retry.txt").read_bytes(), RAW)

    def test_split_read_failure_after_first_record_cleans_up(self):
        real = Path.open
        def opened(path, mode="r", *args, **kwargs):
            stream = real(path, mode, *args, **kwargs)
            return FaultyFile(stream, "read") if path == self.source and mode == "rb" else stream
        with patch.object(Path, "open", opened):
            with self.assertRaises(OSError) as caught:
                dt.split_dictionary(self.source, self.project)
        self.assertEqual(caught.exception.errno, errno.EIO)
        self.assertFalse(self.project.exists())
        self.assert_clean()
        dt.split_dictionary(self.source, self.project)

    def test_merge_failures_preserve_source_and_allow_retry(self):
        dt.split_dictionary(self.source, self.project)
        snapshot = {p.relative_to(self.project): p.read_bytes() for p in self.project.rglob("*") if p.is_file()}
        real_open = Path.open
        real_temp = dt.tempfile.NamedTemporaryFile
        def opened(path, mode="r", *args, **kwargs):
            stream = real_open(path, mode, *args, **kwargs)
            return FaultyFile(stream, "read") if path.suffix == ".txt" and mode == "rb" else stream
        def temporary(*args, **kwargs):
            return FaultyFile(real_temp(*args, **kwargs), "write")
        faults = [
            ("read", patch.object(Path, "open", opened), errno.EIO),
            ("write", patch.object(dt.tempfile, "NamedTemporaryFile", temporary), errno.ENOSPC),
            ("publish", patch.object(dt.os, "link", side_effect=OSError(errno.EACCES, "simulated publish failure")), errno.EACCES),
        ]
        for name, fault, code in faults:
            with self.subTest(fault=name):
                output = self.root / (name + ".txt")
                with fault:
                    with self.assertRaises(OSError) as caught:
                        dt.merge_dictionary(self.project, output)
                self.assertEqual(caught.exception.errno, code)
                self.assertFalse(output.exists())
                self.assert_clean()
                self.assertEqual(snapshot, {p.relative_to(self.project): p.read_bytes() for p in self.project.rglob("*") if p.is_file()})
                retry = self.root / (name + "-retry.txt")
                dt.merge_dictionary(self.project, retry, pristine=True)
                self.assertEqual(retry.read_bytes(), RAW)

    def test_destination_created_during_publish_is_not_overwritten(self):
        dt.split_dictionary(self.source, self.project)
        output = self.root / "output.txt"
        real_link = dt.os.link
        def raced(source, destination):
            Path(destination).write_bytes(b"other writer")
            return real_link(source, destination)
        with patch.object(dt.os, "link", side_effect=raced):
            with self.assertRaises(dt.DictionaryError):
                dt.merge_dictionary(self.project, output)
        self.assertEqual(output.read_bytes(), b"other writer")
        self.assert_clean()
        dt.merge_dictionary(self.project, self.root / "retry.txt", pristine=True)
        self.assertEqual((self.root / "retry.txt").read_bytes(), RAW)


class DictionaryPropertyTests(unittest.TestCase):
    def test_seeded_roundtrips_preserve_independent_input_bytes(self):
        rng = random.Random(20261110)
        base = ROOT / "build" / "tests"
        base.mkdir(parents=True, exist_ok=True)
        keys = ["same", "same", "A", "a", "CON", "2:1", "caf\u00e9", "\u4e2d\u6587", "e\u0301"]
        bodies = [
            '<span class="def">  X <i>word</i> &amp; Y  </span>',
            '<span class="example">X\tY &nbsp; </span>',
            '</><span class="def">X</span>',
            '<script>const s="<span class=\"def\">";</script>',
            '<div>X</div><span class="sense"><span class="example">Y</span></span>',
            'Literal </> marker X',
        ]
        with tempfile.TemporaryDirectory(dir=base) as temp:
            root = Path(temp)
            for case in range(80):
                count = rng.randint(2, 12)
                records = []
                for index in range(count):
                    key = "same" if index < 2 else rng.choice(keys)
                    if case % 4 == 0 and index == 0:
                        key = "\ufeff" + key
                    body = rng.choice(bodies).replace("X", rng.choice(["\u03b1", "\u4e2d", "a  b", "\U0001f600", "e\u0301"]))
                    endings = [rng.choice([b"\n", b"\r\n"]) for _ in range(3)]
                    if index == count - 1 and case % 2 == 0:
                        endings[2] = b""
                    records.append(key.encode() + endings[0] + body.encode() + endings[1] + b"</>" + endings[2])
                raw = b"".join(records)
                source = root / f"input-{case}.txt"
                source.write_bytes(raw)
                for target in (1, len(records[0]), max(1, len(raw) // 3), len(raw) + 1):
                    with self.subTest(seed=20261110, case=case, target=target):
                        project = root / f"project-{case}-{target}"
                        if project.exists():
                            continue
                        dt.split_dictionary(source, project, target_bytes=target)
                        output = root / f"output-{case}-{target}.txt"
                        dt.merge_dictionary(project, output, pristine=True)
                        self.assertEqual(output.read_bytes(), raw)
                        self.assertEqual(source.read_bytes(), raw)
                        manifest = json.loads((project / "manifest.json").read_text())
                        metadata = [r for c in manifest["chunks"] for r in c["records"]]
                        self.assertEqual([r["sha256"] for r in metadata], [hashlib.sha256(r).hexdigest() for r in records])
                        self.assertEqual(dt.check_dictionary(project, source)["unchanged_records"], count)


if __name__ == "__main__":
    unittest.main()
