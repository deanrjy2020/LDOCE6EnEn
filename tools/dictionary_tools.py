"""Lossless, fixed-shard maintenance for three-line MDict text exports."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

from fsutil import move_with_retry


class DictionaryError(ValueError):
    """Invalid dictionary input or an unsafe maintenance operation."""


FORMAT_VERSION = 1
DEFAULT_TARGET_BYTES = 2 * 1024 * 1024
SEPARATOR = b"</>"
_IO_BUF = 2 * 1024 * 1024  # 2 MiB read/write buffer for large shard files
BODY_BREAK = re.compile(
    rb'(?=<(?:div\b|ul\b|li\b|link\b|script\b|'
    rb'span\s+class="(?:entry|entryhead|sense|def|example|collocate|'
    rb'phrase|exponent|category|wswd|secheading|popheader)(?:[ "])))'
)


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _without_eol(line: bytes) -> tuple[bytes, bytes]:
    if line.endswith(b"\r\n"):
        return line[:-2], b"\r\n"
    if line.endswith(b"\n"):
        return line[:-1], b"\n"
    return line, b""


def _utf8(data: bytes, context: str) -> str:
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError as error:
        raise DictionaryError(f"Invalid UTF-8 in {context}: {error}") from error


def _key_is_valid(key: str) -> bool:
    return bool(key.lstrip("\ufeff").strip()) and "\n" not in key and "\r" not in key and key != "</>"


def _raw_records(path: Path):
    """Read exact physical lines, without universal-newline conversion."""
    count = 0
    with path.open("rb") as source:
        while True:
            key_line = source.readline()
            if not key_line:
                break
            count += 1
            record_id = f"r{count:06d}"
            body_line = source.readline()
            footer_line = source.readline()
            key_bytes, key_eol = _without_eol(key_line)
            body, body_eol = _without_eol(body_line)
            footer, footer_eol = _without_eol(footer_line)
            key = _utf8(key_bytes, f"{record_id} key")
            _utf8(body, f"{record_id} body")
            if not _key_is_valid(key) or not key_eol:
                raise DictionaryError(f"{record_id}: invalid or unterminated key")
            if not body or not body_eol or b"\r" in body or body == SEPARATOR:
                raise DictionaryError(f"{record_id}: expected one nonempty physical body line")
            if footer != SEPARATOR:
                raise DictionaryError(f"{record_id}: expected exact </> on the third line")
            raw = key_line + body_line + footer_line
            yield {
                "id": record_id,
                "key": key,
                "sha256": _digest(raw),
                "eol": [item.decode("ascii") for item in (key_eol, body_eol, footer_eol)],
            }, body, raw
    if not count:
        raise DictionaryError("Input dictionary is empty")


def _format_body(body: bytes) -> bytes:
    # Insert LF only. Joining the physical lines restores the exact body.
    formatted = BODY_BREAK.sub(b"\n", body).removeprefix(b"\n")
    # A literal delimiter in HTML must never become a physical footer line.
    if (formatted.startswith(b"</>\n") or b"\n</>\n" in formatted
            or formatted.endswith(b"\n</>")):
        return body
    return formatted


def _path_exists(path: Path) -> bool:
    return os.path.lexists(path)


def split_dictionary(input_path: Path, output_dir: Path, target_bytes: int = DEFAULT_TARGET_BYTES) -> dict:
    input_path = Path(input_path)
    output_dir = Path(output_dir).absolute()
    if type(target_bytes) is not int or target_bytes <= 0:
        raise DictionaryError("target_bytes must be a positive integer")
    if _path_exists(output_dir):
        raise DictionaryError(f"Destination already exists: {output_dir}")
    if not output_dir.parent.is_dir():
        raise DictionaryError(f"Destination parent must exist: {output_dir.parent}")
    manifest = {
        "version": FORMAT_VERSION,
        "source": {"sha256": "", "bytes": 0, "records": 0},
        "target_bytes": target_bytes,
        "chunks": [],
    }
    source_hash = hashlib.sha256()
    stage = Path(tempfile.mkdtemp(prefix=".dict-split-", dir=output_dir.parent))
    handle = None
    try:
        (stage / "entries").mkdir()
        chunk_size = 0
        chunk = None
        for metadata, body, raw in _raw_records(input_path):
            if chunk is None or (chunk_size and chunk_size + len(raw) > target_bytes):
                if handle is not None:
                    handle.close()
                relative = f"entries/part-{len(manifest['chunks']) + 1:03d}.txt"
                chunk = {"file": relative, "records": []}
                manifest["chunks"].append(chunk)
                handle = (stage / relative).open("xb")
                chunk_size = 0
            chunk["records"].append(metadata)
            handle.write(metadata["key"].encode("utf-8") + b"\n")
            handle.write(_format_body(body) + b"\n</>\n")
            chunk_size += len(raw)
            source_hash.update(raw)
            manifest["source"]["bytes"] += len(raw)
            manifest["source"]["records"] += 1
        if handle is not None:
            handle.close()
            handle = None
        manifest["source"]["sha256"] = source_hash.hexdigest()
        (stage / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=True, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
        (stage / ".gitattributes").write_text(
            "entries/*.txt text eol=lf\nmanifest.json text eol=lf\n", encoding="ascii", newline="\n"
        )
        (stage / ".editorconfig").write_text(
            "root = true\n\n[entries/*.txt]\ncharset = utf-8\nend_of_line = lf\n"
            "insert_final_newline = true\ntrim_trailing_whitespace = false\n", encoding="ascii", newline="\n"
        )
        if _path_exists(output_dir):
            raise DictionaryError(f"Destination already exists: {output_dir}")
        move_with_retry(stage, output_dir)
        return {"records": manifest["source"]["records"], "chunks": len(manifest["chunks"]),
                "bytes": manifest["source"]["bytes"], "sha256": source_hash.hexdigest()}
    finally:
        if handle is not None:
            handle.close()
        # Only the unique temporary directory created by this invocation is removed.
        if stage.exists() and stage.parent.resolve() == output_dir.parent.resolve() and stage.name.startswith(".dict-split-"):
            shutil.rmtree(stage)


def _validate_record_metadata(metadata: dict, source_count: int) -> None:
    if not isinstance(metadata, dict) or not re.fullmatch(r"r[0-9]{6}", str(metadata.get("id", ""))):
        raise DictionaryError("Invalid record ID")
    number = int(metadata["id"][1:])
    if not 1 <= number <= source_count:
        raise DictionaryError("Record ID outside imported range")
    if not isinstance(metadata["key"], str) or not _key_is_valid(metadata["key"]):
        raise DictionaryError(f"Invalid key metadata: {metadata['id']}")
    if not re.fullmatch(r"[0-9a-f]{64}", metadata["sha256"]):
        raise DictionaryError(f"Invalid record SHA-256: {metadata['id']}")
    endings = metadata["eol"]
    if not isinstance(endings, list) or len(endings) != 3:
        raise DictionaryError("Invalid EOL metadata")
    if any(item not in ("\n", "\r\n") for item in endings[:2]) or endings[2] not in ("", "\n", "\r\n"):
        raise DictionaryError("Invalid EOL metadata")
    if endings[2] == "" and number != source_count:
        raise DictionaryError("Only the last footer may have no newline")


def _load_manifest(project_dir: Path) -> dict:
    project_dir = Path(project_dir)
    path = project_dir / "manifest.json"
    if path.is_symlink():
        raise DictionaryError("manifest.json must not be a symlink")
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if type(manifest["version"]) is not int or manifest["version"] != FORMAT_VERSION:
            raise DictionaryError("Unsupported manifest version")
        source = manifest["source"]
        if type(source["records"]) is not int or source["records"] <= 0:
            raise DictionaryError("Invalid source record count")
        if type(source["bytes"]) is not int or source["bytes"] <= 0:
            raise DictionaryError("Invalid source byte count")
        if not re.fullmatch(r"[0-9a-f]{64}", source["sha256"]):
            raise DictionaryError("Invalid source SHA-256")
        chunks = manifest["chunks"]
        if not isinstance(chunks, list) or not chunks:
            raise DictionaryError("Manifest has no chunks")
        removed = manifest.get("removed_records", [])
        if not isinstance(removed, list):
            raise DictionaryError("Invalid removed records")
        removed_ids = []
        for metadata in removed:
            _validate_record_metadata(metadata, source["records"])
            removed_ids.append(metadata["id"])
        if removed_ids != sorted(set(removed_ids)):
            raise DictionaryError("Removed record IDs must be unique and ordered")
        removed_ids = set(removed_ids)
        count = 0
        for index, chunk in enumerate(chunks, 1):
            expected = f"entries/part-{index:03d}.txt"
            if chunk["file"] != expected:
                raise DictionaryError(f"Invalid chunk path or order: expected {expected}")
            if not isinstance(chunk["records"], list) or not chunk["records"]:
                raise DictionaryError(f"Empty chunk metadata: {expected}")
            for metadata in chunk["records"]:
                count += 1
                while f"r{count:06d}" in removed_ids:
                    count += 1
                if metadata["id"] != f"r{count:06d}":
                    raise DictionaryError("Record IDs or their order changed")
                _validate_record_metadata(metadata, source["records"])
        while f"r{count + 1:06d}" in removed_ids:
            count += 1
        if count != source["records"]:
            raise DictionaryError("Manifest record count mismatch")
        entries = project_dir / "entries"
        if entries.is_symlink() or not entries.is_dir():
            raise DictionaryError("Missing or symlinked entries directory")
        actual = set()
        for entry in entries.iterdir():
            if entry.is_symlink() or not entry.is_file():
                raise DictionaryError(f"Unexpected entry: {entry.name}")
            actual.add("entries/" + entry.name)
        expected_files = {item["file"] for item in chunks}
        if actual != expected_files:
            raise DictionaryError(f"Chunk inventory mismatch: missing={sorted(expected_files - actual)}, extra={sorted(actual - expected_files)}")
        return manifest
    except (KeyError, TypeError, AttributeError, UnicodeError, json.JSONDecodeError) as error:
        raise DictionaryError(f"Invalid manifest: {error}") from error


def _source_records(project_dir: Path, manifest: dict):
    for chunk in manifest["chunks"]:
        with (project_dir / chunk["file"]).open("rb", buffering=_IO_BUF) as source:
            for metadata in chunk["records"]:
                key_line = source.readline()
                expected_key = metadata["key"].encode("utf-8")
                if key_line != expected_key + b"\n":
                    raise DictionaryError(f"{metadata['id']}: key/order changed or source does not use LF")
                parts = []
                while True:
                    line = source.readline()
                    if not line:
                        raise DictionaryError(f"{metadata['id']}: missing </> footer")
                    if not line.endswith(b"\n") or b"\r" in line:
                        raise DictionaryError(f"{metadata['id']}: source must use LF and end with a newline")
                    if line == b"</>\n":
                        break
                    parts.append(line[:-1])
                body = b"".join(parts)
                if not body or body == SEPARATOR:
                    raise DictionaryError(f"{metadata['id']}: empty body or body equals record separator")
                _utf8(body, f"{metadata['id']} body")
                endings = [item.encode("ascii") for item in metadata["eol"]]
                raw = expected_key + endings[0] + body + endings[1] + SEPARATOR + endings[2]
                yield metadata, body, raw
            if source.read(1):
                raise DictionaryError(f"Extra data or records in {chunk['file']}")


def merge_dictionary(project_dir: Path, output_path: Path, pristine: bool = False) -> dict:
    project_dir = Path(project_dir).absolute()
    output_path = Path(output_path).absolute()
    if _path_exists(output_path):
        raise DictionaryError(f"Destination already exists: {output_path}")
    if output_path.resolve().is_relative_to(project_dir.resolve()):
        raise DictionaryError("Build output must be outside the source project")
    if not output_path.parent.is_dir():
        raise DictionaryError(f"Destination parent must exist: {output_path.parent}")
    manifest = _load_manifest(project_dir)
    output_hash = hashlib.sha256()
    size = 0
    records = 0
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(prefix=".dict-build-", dir=output_path.parent,
                                         delete=False, buffering=_IO_BUF) as build:
            temporary = Path(build.name)
            for metadata, body, raw in _source_records(project_dir, manifest):
                if pristine and _digest(raw) != metadata["sha256"]:
                    raise DictionaryError(f"{metadata['id']}: content differs from imported baseline")
                build.write(raw)
                output_hash.update(raw)
                size += len(raw)
                records += 1
        result = {"records": records, "bytes": size, "sha256": output_hash.hexdigest()}
        if pristine and (size != manifest["source"]["bytes"] or result["sha256"] != manifest["source"]["sha256"]):
            raise DictionaryError("Rebuilt dictionary differs from imported baseline")
        # Same-directory hard link publishes exclusively, after all validation passes.
        os.link(temporary, output_path)
        return result
    except FileExistsError as error:
        raise DictionaryError(f"Destination already exists: {output_path}") from error
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def check_dictionary(project_dir: Path, baseline_path: Path | None = None, allowed_ids: set[str] | None = None) -> dict:
    project_dir = Path(project_dir)
    manifest = _load_manifest(project_dir)
    removed = manifest.get("removed_records", [])
    allowed = set(allowed_ids or ())
    known_ids = {item["id"] for chunk in manifest["chunks"] for item in chunk["records"]}
    known_ids.update(item["id"] for item in removed)
    if allowed - known_ids:
        raise DictionaryError(f"Unknown allowed IDs: {sorted(allowed - known_ids)}")
    baseline = _raw_records(Path(baseline_path)) if baseline_path is not None else None
    changed = []
    violations = [f"{item['id']} ({item['key']}): removal outside allowed scope"
                  for item in removed if item['id'] not in allowed]
    pending_removed = iter(removed)
    next_removed = next(pending_removed, None)

    def consume_removed(before_id=None):
        nonlocal next_removed
        while next_removed is not None and (before_id is None or next_removed['id'] < before_id):
            if baseline is not None:
                previous = next(baseline, None)
                if previous is None or previous[0] != next_removed:
                    raise DictionaryError("Removed record differs from imported baseline")
            next_removed = next(pending_removed, None)

    count = 0
    output_hash = hashlib.sha256()
    try:
        for metadata, body, raw in _source_records(project_dir, manifest):
            consume_removed(metadata["id"])
            count += 1
            output_hash.update(raw)
            previous_body = None
            expected_hash = metadata["sha256"]
            if baseline is not None:
                previous = next(baseline, None)
                if previous is None:
                    raise DictionaryError("Baseline has fewer records")
                previous_metadata, previous_body, previous_raw = previous
                if metadata["key"] != previous_metadata["key"]:
                    raise DictionaryError(f"{metadata['id']}: key/order differs from baseline")
                if metadata["eol"] != previous_metadata["eol"]:
                    raise DictionaryError(f"{metadata['id']}: EOL metadata differs from baseline")
                expected_hash = previous_metadata["sha256"]
            if _digest(raw) != expected_hash:
                changed.append({"id": metadata["id"], "key": metadata["key"]})
                if metadata["id"] not in allowed:
                    violations.append(f"{metadata['id']} ({metadata['key']}): change outside allowed scope")
                if previous_body is not None:
                    from dictionary_structure import new_html_diagnostics
                    for diagnostic in new_html_diagnostics(previous_body, body):
                        violations.append(f"{metadata['id']}: new HTML diagnostic: {diagnostic}")
        consume_removed()
        if baseline is not None and next(baseline, None) is not None:
            raise DictionaryError("Baseline has more records")
    finally:
        if baseline is not None:
            baseline.close()
    if violations:
        raise DictionaryError("\n".join(violations))
    if baseline is None and not changed and not removed and output_hash.hexdigest() != manifest["source"]["sha256"]:
        raise DictionaryError("Manifest source checksum is inconsistent with its records")
    return {"records": count, "changed_records": changed, "removed_records": [{"id": item["id"], "key": item["key"]} for item in removed],
            "unchanged_records": count - len(changed),
            "sha256": output_hash.hexdigest(), "structure_comparison": baseline_path is not None,
            "baseline": str(baseline_path) if baseline_path is not None else "imported record hashes"}


def lookup_records(project_dir: Path, query: str) -> list[dict]:
    manifest = _load_manifest(Path(project_dir))
    return [{"id": item["id"], "key": item["key"], "file": chunk["file"]}
            for chunk in manifest["chunks"] for item in chunk["records"]
            if item["key"].lstrip("\ufeff").casefold() == query.casefold()]


def input_path(value: str) -> Path:
    match = re.fullmatch(r'/([a-zA-Z])(?:/(.*))?', value)
    if os.name == 'nt' and match:
        value = f"{match[1]}:/{match[2] or ''}"
    return Path(value)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    split = commands.add_parser("split", help="Import a three-line export into fixed text shards")
    split.add_argument("input", type=input_path)
    split.add_argument("output", type=input_path)
    split.add_argument("--target-bytes", type=int, default=DEFAULT_TARGET_BYTES)
    check = commands.add_parser("check", help="Check record integrity, edit scope and new HTML diagnostics")
    check.add_argument("project", type=input_path)
    check.add_argument("--baseline", type=input_path)
    check.add_argument("--allow", action="append", default=[])
    lookup = commands.add_parser("lookup", help="Find record IDs and shards for a query key")
    lookup.add_argument("project", type=input_path)
    lookup.add_argument("query")
    args = parser.parse_args(argv)
    try:
        if args.command == "split":
            result = split_dictionary(args.input, args.output, args.target_bytes)
        elif args.command == "check":
            result = check_dictionary(args.project, args.baseline, set(args.allow))
        else:
            result = lookup_records(args.project, args.query)
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except (DictionaryError, OSError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
