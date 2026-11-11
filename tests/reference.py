"""Integration test: raw header preservation, real index encryption, rejected modes."""
from pathlib import Path
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'tools'))
from reference_mdx import read_header
from build_version import read_version

(root / 'build/tests').mkdir(parents=True, exist_ok=True)
work = Path(tempfile.mkdtemp(prefix='reference-test-', dir=root / 'build/tests'))
source = work / 'source.txt'
source.write_text('apple\n<p>苹果</p>\n</>\napple\nsecond\n</>\n', encoding='utf-8')

def command(*args, success=True):
    result = subprocess.run([sys.executable, str(root / 'run.py'), *map(str, args)],
                            capture_output=True, env={**os.environ, 'PYTHONUTF8': '1'})
    assert (result.returncode == 0) == success, result.stdout + result.stderr

base = work / 'base.mdx'
command('--pack', '--file', source, '--output', base)
with base.open('rb') as f:
    _, attrs = read_header(f)
    body = f.read()
attrs.update(Compact='No', Compat='No', CreationDate='2024-2-2', DataSourceFormat='107', RegisterBy='EMail')
attrs['StripKey'] = attrs.pop('Stripkey')

def reference_file(path, values):
    from xml.etree.ElementTree import Element, tostring
    raw = (tostring(Element('Dictionary', values), encoding='unicode') + '\r\n\0').encode('utf-16-le')
    # Reference Encrypted=No: reuse the valid unencrypted baseline body.
    path.write_bytes(struct.pack('>I', len(raw)) + raw + struct.pack('<I', zlib.adler32(raw) & 0xffffffff) + body)

plain = work / 'plain-reference.mdx'
reference_file(plain, attrs)
output = work / 'plain-output.mdx'
command('--pack', '--file', source, '--reference', plain, '--output', output)
with plain.open('rb') as a, output.open('rb') as b:
    original, expected = read_header(a)
    actual, received = read_header(b)
    today = read_version()
    current = f'{today.year}-{today.month}-{today.day}'
    old = expected['CreationDate']
    expected['CreationDate'] = current
    assert received == expected
    assert actual[4:-4].decode('utf-16-le') == original[4:-4].decode('utf-16-le').replace(old, current)

# Build a valid encrypted reference from the baseline, using the implementation;
# the reader in the separate pack subprocess verifies actual decryptability.
from reference_mdx import apply_reference
encrypted_header = work / 'encrypted-header.mdx'
reference_file(encrypted_header, {**attrs, 'Encrypted': '2'})
encrypted_reference = work / 'encrypted-reference.mdx'
encrypted_reference.write_bytes(base.read_bytes())
apply_reference(encrypted_reference, encrypted_header)
encrypted_output = work / 'encrypted-output.mdx'
command('--pack', '--file', source, '--reference', encrypted_reference, '--output', encrypted_output)
with encrypted_reference.open('rb') as a, encrypted_output.open('rb') as b:
    original, expected = read_header(a)
    actual, received = read_header(b)
    today = read_version()
    current = f'{today.year}-{today.month}-{today.day}'
    old = expected['CreationDate']
    expected['CreationDate'] = current
    assert received == expected
    assert actual[4:-4].decode('utf-16-le') == original[4:-4].decode('utf-16-le').replace(old, current)
command('--verify', '--file', source, '--output', encrypted_output)
for i, updates in enumerate([{'Encrypted':'1'}, {'Encoding':'UTF-16'}, {'Compact':'Yes'}, {'KeyCaseSensitive':'Yes'}]):
    bad = work / f'unsupported-{i}.mdx'
    reference_file(bad, {**attrs, **updates})
    target = work / f'rejected-{i}.mdx'
    command('--pack', '--file', source, '--reference', bad, '--output', target, success=False)
    assert not target.exists()
print(json.dumps({'passed': True, 'checks': ['No/2 encryption read-back', 'version date; all other header fields/text preserved', 'duplicate Unicode entries', 'unsupported reference rejected before publishing']}))

# A tracked text header must work without the original MDX.
xml_reference = work / 'header.xml'
with encrypted_reference.open('rb') as stream:
    raw, _ = read_header(stream)
xml_reference.write_text(raw[4:-4].decode('utf-16-le').rstrip('\0\r\n'), encoding='utf-8')
xml_output = work / 'xml-output.mdx'
command('--pack', '--file', source, '--reference', xml_reference, '--output', xml_output)
command('--verify', '--file', source, '--output', xml_output)
shutil.rmtree(work)
