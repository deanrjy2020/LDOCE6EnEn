import collections
import hashlib
import heapq
import json
import re
from pathlib import Path

def analyze(path, output=None):
    keys = collections.Counter()
    classes = collections.Counter()
    schemes = collections.Counter()
    stats = collections.Counter()
    largest = []
    redirects = []
    pending = []
    digest = hashlib.md5()
    tag_re = re.compile(rb'<[^>]*>')
    class_re = re.compile(rb'class="([^"]*)"')
    link_re = re.compile(rb'(?:href|src)="([^"]*)"')

    def record(lines):
        while lines and not lines[0].strip():
            lines.pop(0)
        if not lines:
            stats['empty_records'] += 1
            return
        key = lines[0].strip().decode('utf-8-sig')
        body = b''.join(lines[1:]).strip()
        keys[key] += 1
        stats['records'] += 1
        stats['body_bytes'] += len(body)
        if not body:
            stats['empty_bodies'] += 1
        if body.startswith(b'@@@LINK='):
            stats['redirect_records'] += 1
            redirects.append((key, body[8:].decode('utf-8').strip()))
        else:
            stats['html_records'] += 1
        classes.update(c.decode('utf-8') for c in class_re.findall(body))
        for url in link_re.findall(body):
            schemes[url.split(b':', 1)[0].decode('utf-8') if b':' in url else 'relative'] += 1
        stats['tag_bytes'] += sum(len(m.group()) for m in tag_re.finditer(body))
        stats['replacement_chars'] += body.count(b'\xef\xbf\xbd')
        stats['nul_bytes'] += body.count(b'\x00')
        heapq.heappush(largest, (len(body), key))
        if len(largest) > 10:
            heapq.heappop(largest)


    with path.open('rb') as source:
        for line in source:
            digest.update(line)
            line.decode('utf-8-sig')
            stats['lines'] += 1
            stats['crlf_lines'] += int(line.endswith(b'\r\n'))
            if line.strip() == b'</>':
                record(pending)
                pending = []
            else:
                pending.append(line)
    stats['unterminated_nonempty_tail'] = int(bool(b''.join(pending).strip()))
    result = dict(path=str(path), bytes=path.stat().st_size, md5=digest.hexdigest(), stats=dict(stats), unique_keys=len(keys), duplicate_keys=[(k,v) for k,v in keys.items() if v>1][:20], duplicate_key_count=sum(v>1 for v in keys.values()), largest_records=sorted(largest, reverse=True), classes=classes.most_common(35), link_types=schemes, redirect_samples=redirects[:8], missing_redirect_targets=[(k,v) for k,v in redirects if v not in keys][:20], missing_redirect_target_count=sum(v not in keys for k,v in redirects))
    if output is not None:
        with output.open('x', encoding='utf-8') as report:
            report.write(json.dumps(result, ensure_ascii=True, indent=2) + '\n')
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return result

if __name__ == '__main__':
    import argparse
    from dictionary_tools import input_path
    parser = argparse.ArgumentParser(description='Read-only TXT corpus analysis')
    parser.add_argument('--file', required=True, type=input_path)
    parser.add_argument('--output', type=input_path, help='Optional new JSON report; refuses overwrite')
    args = parser.parse_args()
    analyze(args.file, args.output)
