"""Preserve a compatible reference MDX header and its key-index encryption mode.

This changes a freshly packed archive, never the reference or source TXT.
It does not reproduce another packer's compression stream or key sorting.
"""
from pathlib import Path
import re
import shutil
import struct
import xml.etree.ElementTree as ET
import zlib

from fsutil import move_with_retry
from build_version import read_version


def read_header(stream):
    prefix = stream.read(4)
    if len(prefix) != 4:
        raise ValueError('Truncated MDX header')
    size = struct.unpack('>I', prefix)[0]
    if not 0 < size <= 16 * 1024 * 1024:
        raise ValueError('Invalid MDX header size')
    raw = stream.read(size)
    checksum = stream.read(4)
    if len(raw) != size or checksum != struct.pack('<I', zlib.adler32(raw) & 0xffffffff):
        raise ValueError('MDX header checksum mismatch')
    node = ET.fromstring(raw.decode('utf-16-le').rstrip('\0\r\n'))
    if node.tag.lower() != 'dictionary':
        raise ValueError('Reference must be an MDX dictionary')
    return prefix + raw + checksum, node.attrib


def encryption(header):
    value = header.get('Encrypted', 'No')
    if value in ('No', '0'):
        return 0
    if value == '2':
        return 2
    raise ValueError('Reference supports only Encrypted=No/0/2; registration encryption is unsupported')


def validate_reference(path):
    path = Path(path)
    if path.suffix.lower() == '.xml':
        text = path.read_text(encoding='utf-8').rstrip('\r\n')
        node = ET.fromstring(text)
        if node.tag.lower() != 'dictionary':
            raise ValueError('Header config must be a Dictionary element')
        header = node.attrib
        payload = (text + '\r\n\0').encode('utf-16-le')
        raw = struct.pack('>I', len(payload)) + payload + struct.pack('<I', zlib.adler32(payload) & 0xffffffff)
    else:
        with path.open('rb') as f:
            raw, header = read_header(f)
    fields = {k.lower(): v for k, v in header.items()}
    for name in ('generatedbyengineversion', 'requiredengineversion'):
        if fields.get(name) != '2.0':
            raise ValueError('Reference must use MDX format 2.0')
    if fields.get('encoding', '').lower().replace('-', '') != 'utf8':
        raise ValueError('Reference must use UTF-8')
    if fields.get('format', '').lower() != 'html':
        raise ValueError('Reference must use HTML entries')
    if fields.get('stylesheet', '') or fields.get('compact', 'No') != 'No' or fields.get('compat', 'No') != 'No':
        raise ValueError('Reference with compact text/StyleSheet is unsupported')
    if fields.get('keycasesensitive', 'No') != 'No' or fields.get('stripkey', 'Yes') != 'Yes':
        raise ValueError('Reference key handling differs from this writer')
    encryption(header)
    return raw, header


def version_date_header(original_header, version=None):
    """Change only CreationDate, keeping other XML text and attribute spelling intact."""
    version = read_version() if version is None else version
    value = f'{version.year}-{version.month}-{version.day}'
    text = original_header[4:-4].decode('utf-16-le')
    pattern = r"(\sCreationDate\s*=\s*)([\"'])(.*?)\2"
    text, count = re.subn(pattern, lambda m: m[1] + m[2] + value + m[2], text, count=1)
    if count != 1:
        raise ValueError('Reference has no CreationDate attribute')
    raw = text.encode('utf-16-le')
    return struct.pack('>I', len(raw)) + raw + struct.pack('<I', zlib.adler32(raw) & 0xffffffff), value


def apply_creation_date(archive, version):
    """Set the version date even when packing without a reference header."""
    archive = Path(archive)
    rewritten = archive.with_name(archive.name + '.date-stage')
    with archive.open('rb') as source, rewritten.open('xb') as target:
        raw, _ = read_header(source)
        header, creation_date = version_date_header(raw, version)
        target.write(header)
        shutil.copyfileobj(source, target, 1024 * 1024)
    move_with_retry(rewritten, archive, replace=True)
    return creation_date


def apply_reference(archive, reference, version=None):
    from mdict_utils.base.writemdict import _mdx_encrypt
    original_header, attrs = validate_reference(reference)
    expected_header, creation_date = version_date_header(original_header, version)
    archive = Path(archive)
    rewritten = archive.with_name(archive.name + '.reference-stage')
    with archive.open('rb') as source, rewritten.open('xb') as target:
        _, generated = read_header(source)
        if encryption(generated) != 0:
            raise ValueError('Expected unencrypted intermediate archive')
        key_header = source.read(44)
        if len(key_header) != 44 or key_header[40:] != struct.pack('>I', zlib.adler32(key_header[:40]) & 0xffffffff):
            raise ValueError('Invalid key-section header')
        key_info_size = struct.unpack('>5Q', key_header[:40])[3]
        key_info = source.read(key_info_size)
        if len(key_info) != key_info_size:
            raise ValueError('Truncated key index')
        if encryption(attrs) == 2:
            key_info = _mdx_encrypt(key_info)
        target.write(expected_header)
        target.write(key_header)
        target.write(key_info)
        shutil.copyfileobj(source, target, 1024 * 1024)
    move_with_retry(rewritten, archive, replace=True)
    with archive.open('rb') as f:
        actual_header, _ = read_header(f)
    if actual_header != expected_header:
        raise ValueError('Reference header verification failed')
    return {'header_matches_reference_except_creation_date': True, 'encrypted': attrs.get('Encrypted', 'No'),
            'creation_date': creation_date, 'reference': str(reference)}
