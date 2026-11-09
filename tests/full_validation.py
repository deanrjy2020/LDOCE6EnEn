"""Full-corpus integration checks, with mutations confined to a temporary copy."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import time
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from dictionary_tools import DictionaryError, check_dictionary, merge_dictionary, split_dictionary


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def compare_files(first: Path, second: Path) -> dict:
    sha256 = hashlib.sha256()
    md5 = hashlib.md5()
    size = 0
    with first.open("rb") as left, second.open("rb") as right:
        while True:
            a = left.read(4 * 1024 * 1024)
            b = right.read(4 * 1024 * 1024)
            require(a == b, f"Byte mismatch near offset {size}")
            if not a:
                break
            sha256.update(a)
            md5.update(a)
            size += len(a)
    return {"bytes": size, "sha256": sha256.hexdigest(), "md5": md5.hexdigest()}


def expect_rejection(operation, text: str) -> None:
    try:
        operation()
    except DictionaryError as error:
        require(text in str(error), f"Unexpected rejection: {error}")
    else:
        raise AssertionError(f"Expected rejection containing {text!r}")


def run(input_path: Path, project: Path, output_dir: Path) -> dict:
    start = time.monotonic()
    output_dir.mkdir(exist_ok=False)
    report = {"source": str(input_path), "project": str(project), "checks": {}}
    workspace = Path(__file__).resolve().parents[1]
    report["tool_sha256"] = {
        name: hashlib.sha256((workspace / name).read_bytes()).hexdigest()
        for name in ("tools/dictionary_tools.py", "tools/dictionary_structure.py", "tests/full_validation.py")
    }
    rebuilt = output_dir / "roundtrip.txt"
    print("Reimporting full corpus with current splitter...", flush=True)
    with tempfile.TemporaryDirectory(prefix="reimport-", dir=output_dir) as temporary:
        fresh = Path(temporary) / "project"
        report["split"] = split_dictionary(input_path, fresh)
        compare_files(fresh / "manifest.json", project / "manifest.json")
        fresh_manifest = json.loads((fresh / "manifest.json").read_text(encoding="utf-8"))
        for chunk in fresh_manifest["chunks"]:
            compare_files(fresh / chunk["file"], project / chunk["file"])
    report["checks"]["current_splitter_reproduces_source_shards"] = True
    print("Building full corpus with pristine checks...", flush=True)
    report["build"] = merge_dictionary(project, rebuilt, pristine=True)
    report["independent_byte_comparison"] = compare_files(input_path, rebuilt)
    report["checks"]["full_byte_roundtrip"] = True
    print("Checking full corpus against the original...", flush=True)
    report["scope"] = check_dictionary(project, input_path)
    require(report["scope"]["changed_records"] == [], "Unexpected changes")
    report["checks"]["full_scope_check"] = True
    manifest = json.loads((project / "manifest.json").read_text(encoding="utf-8"))
    report["chunk_count"] = len(manifest["chunks"])
    report["formatted_source_bytes"] = sum((project / chunk["file"]).stat().st_size for chunk in manifest["chunks"])
    first_chunk = manifest["chunks"][0]
    record_id = first_chunk["records"][0]["id"]
    old = b"telephone number"
    new = b"telephone contact number"
    with tempfile.TemporaryDirectory(prefix="fault-injection-", dir=output_dir) as temporary:
        scratch = Path(temporary) / "project"
        shutil.copytree(project, scratch)
        shard = scratch / first_chunk["file"]
        original_shard = shard.read_bytes()
        first_footer = original_shard.index(b"\n</>\n")
        require(old in original_shard[:first_footer], "Expected first-record fixture phrase is absent")
        edited_shard = original_shard.replace(old, new, 1)
        shard.write_bytes(edited_shard)
        print("Testing intentional edit and scope rejection...", flush=True)
        expect_rejection(lambda: check_dictionary(scratch, input_path), "outside allowed scope")
        allowed_report = check_dictionary(scratch, input_path, {record_id})
        require([item["id"] for item in allowed_report["changed_records"]] == [record_id], "Wrong changed record")
        report["checks"]["allowed_edit_passes_and_undeclared_edit_fails"] = True
        rejected_output = Path(temporary) / "rejected.txt"
        expect_rejection(lambda: merge_dictionary(scratch, rejected_output, pristine=True), "differs from imported")
        require(not rejected_output.exists(), "Failed build published an output")
        report["checks"]["pristine_build_rejects_edit_without_output"] = True
        edited_output = Path(temporary) / "edited.txt"
        merge_dictionary(scratch, edited_output)
        with input_path.open("rb") as expected, edited_output.open("rb") as actual:
            for index in range(3):
                source_line = expected.readline()
                expected_line = source_line.replace(old, new, 1) if index == 1 else source_line
                require(actual.readline() == expected_line, "Edited first record differs from expected bytes")
            while True:
                left = expected.read(4 * 1024 * 1024)
                right = actual.read(4 * 1024 * 1024)
                require(left == right, "Intentional edit changed other bytes")
                if not left:
                    break
        report["checks"]["edited_build_matches_independent_expected_bytes"] = True
        # Inject a second-record edit, while allowing only the first record.
        offset = edited_shard.index(b"\n</>\n") + len(b"\n</>\n")
        second_key_end = edited_shard.index(b"\n", offset)
        two_edits = edited_shard[:second_key_end + 1] + b"UNEXPECTED " + edited_shard[second_key_end + 1:]
        shard.write_bytes(two_edits)
        expect_rejection(lambda: check_dictionary(scratch, input_path, {record_id}), "outside allowed scope")
        report["checks"]["second_record_edit_is_rejected"] = True
        print("Testing HTML fault injection...", flush=True)
        shard.write_bytes(edited_shard.replace(b"\n</>\n", b"\n<span>\n</>\n", 1))
        expect_rejection(lambda: check_dictionary(scratch, input_path, {record_id}), "new HTML diagnostic")
        report["checks"]["new_html_error_is_rejected_even_when_record_allowed"] = True
        shard.write_bytes(edited_shard.replace(b"\n</>\n", b"\n<span/>\n</>\n", 1))
        expect_rejection(lambda: check_dictionary(scratch, input_path, {record_id}), "nonvoid-self-close")
        report["checks"]["html_self_closing_regression_is_rejected"] = True
    report["elapsed_seconds"] = round(time.monotonic() - start, 3)
    report["status"] = "passed"
    (output_dir / "validation_report.json").write_text(json.dumps(report, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=True, indent=2), flush=True)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("project", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.input, args.project, args.output)
