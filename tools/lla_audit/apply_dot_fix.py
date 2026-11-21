"""
One-off script: fix 'word .' spacing errors in dictionary shards and LLA export.
Run from repo root: python tools/lla_audit/apply_dot_fix.py
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent

SHARD_DIR = ROOT / "dictionary" / "entries"
LLA_PATH = ROOT / "dictionary" / "lla" / "extracted_lla.txt"

# (old, new) pairs for shard body fixes
SHARD_FIXES = [
    ("in fact .",        "in fact."),
    ("back of his head .", "back of his head."),
    ("by telephone . Telephone", "by telephone. Telephone"),
    ("other liquids . This", "other liquids. This"),
    ("messy divorce .",   "messy divorce."),
    ("world development .", "world development."),
    ("protective headgear .", "protective headgear."),
    ("perfectly possible .", "perfectly possible."),
    ("this scene was cut .", "this scene was cut."),
    ('"RoboCop" .',       '"RoboCop".'),
    ("conductor</span></span> . He", "conductor</span></span>. He"),
]

# (old, new) pairs for LLA export fixes
LLA_FIXES = [
    ("in fact .",        "in fact."),
    ("by telephone . Telephone", "by telephone. Telephone"),
    ('"RoboCop" .',       '"RoboCop".'),
]


def apply_fixes(path: pathlib.Path, fixes: list, label: str) -> int:
    """Apply all fixes to a single file. Returns total replacement count."""
    text = path.read_text(encoding="utf-8")
    total = 0
    for old, new in fixes:
        count = text.count(old)
        if count:
            text = text.replace(old, new)
            print(f"  [{label}] {path.name}: '{old}' -> '{new}'  x{count}")
            total += count
    path.write_text(text, encoding="utf-8", newline="\n")
    return total


def main():
    grand_total = 0

    # --- Shards ---
    shards = sorted(SHARD_DIR.glob("part-*.txt"))
    if not shards:
        print(f"ERROR: no shards found in {SHARD_DIR}", file=sys.stderr)
        sys.exit(1)

    shard_total = 0
    for shard in shards:
        text = shard.read_text(encoding="utf-8")
        changed = False
        for old, new in SHARD_FIXES:
            if old in text:
                changed = True
                break
        if changed:
            shard_total += apply_fixes(shard, SHARD_FIXES, "shard")

    print(f"\nShard total replacements: {shard_total}")

    # --- LLA ---
    if not LLA_PATH.exists():
        print(f"ERROR: LLA not found at {LLA_PATH}", file=sys.stderr)
        sys.exit(1)

    lla_total = apply_fixes(LLA_PATH, LLA_FIXES, "lla")
    print(f"LLA total replacements:   {lla_total}")

    grand_total = shard_total + lla_total
    print(f"\nGrand total: {grand_total} replacements")

    # --- Verification: confirm old strings are gone ---
    print("\n--- Post-fix verification ---")
    errors = 0
    all_texts = [(s, s.read_text(encoding="utf-8")) for s in shards]
    all_texts.append((LLA_PATH, LLA_PATH.read_text(encoding="utf-8")))
    for path, text in all_texts:
        for old, _new in SHARD_FIXES + LLA_FIXES:
            if old in text:
                print(f"  STILL PRESENT in {path.name}: '{old}'")
                errors += 1
    if errors == 0:
        print("  All old strings absent. OK.")
    else:
        print(f"  {errors} error(s) found!", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
