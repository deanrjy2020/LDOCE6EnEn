import os

def extract_keys_from_file(path):
    """Extract record keys from MDict source files (jumps or links format)."""
    with open(path, encoding='utf-8') as f:
        content = f.read()
    keys = []
    # Records are separated by </> on its own line.
    # The key is the first non-empty line of each record block.
    records = content.split('\n</>')
    for rec in records:
        lines = rec.strip().splitlines()
        if lines:
            key = lines[0].strip()
            if key:
                keys.append(key)
    return keys

def check_sorted(folder):
    results = {}
    for fname in sorted(os.listdir(folder)):
        if not fname.endswith('.txt'):
            continue
        path = os.path.join(folder, fname)
        keys = extract_keys_from_file(path)
        violations = []
        for i in range(1, len(keys)):
            if keys[i].casefold() < keys[i-1].casefold():
                violations.append((i, keys[i-1], keys[i]))
        results[fname] = {'total': len(keys), 'violations': violations}
    return results

for folder_name in ['dictionary/entries-jumps', 'dictionary/entries-links']:
    print(f"\n=== {folder_name} ===")
    res = check_sorted(folder_name)
    for fname, info in res.items():
        v = info['violations']
        status = "OK (sorted)" if not v else f"UNSORTED: {len(v)} violation(s)"
        print(f"  {fname}: {info['total']} keys — {status}")
        for idx, prev, cur in v[:10]:
            print(f"    at key #{idx}: '{prev}' > '{cur}'")
