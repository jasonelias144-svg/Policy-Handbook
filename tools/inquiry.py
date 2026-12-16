"""Build or check the public Open Inquiry inventory and small offline kit."""
from hashlib import sha256
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile, ZipInfo
import argparse
import subprocess

BASE = Path(__file__).resolve().parent.parent
BOOK = BASE / 'open-inquiry'
INDEX = BOOK / 'SHA256SUMS'
KIT = BOOK / 'Open-Inquiry-Starter.zip'
START = """Open Inquiry · A fifteen-minute exercise

Read open-inquiry/relay/question.md first. Write your answer before comparing.
Use open-inquiry/relay/README.md to lead the exercise. You can do it on paper.
Optional check with Python 3.10 or later from this directory

    python3 open-inquiry/relay/replay.py

The question, worksheet and check work offline. The additional references
and the complete collection are online at
https://github.com/jasonelias144-svg/policy-handbook/tree/main/open-inquiry

Written by Codex (AI) with project direction from Jason. See LICENSE.
"""


def kit_files():
    files = {'START-HERE.txt': START.encode()}
    for name in ('LICENSE', 'open-inquiry/relay/README.md',
                 'open-inquiry/relay/question.md', 'open-inquiry/relay/replay.py',
                 'open-inquiry/relay/check.md', 'open-inquiry/relay/transfer.md',
                 'open-inquiry/relay/return-01.md', 'open-inquiry/relay/cue.py',
                 'standards/round-table.md', 'templates/round-table.md',
                 'templates/decision-record.md', 'CONTRIBUTING.md', 'SECURITY.md'):
        data = (BASE / name).read_bytes()
        if name.endswith('.md'):
            data = data.replace(
                b'](../protocols/',
                b'](https://github.com/jasonelias144-svg/policy-handbook/blob/main/protocols/')
        if name == 'standards/round-table.md':
            data = data.replace(b'](../open-inquiry/README.md)',
                                b'](https://github.com/jasonelias144-svg/policy-handbook/tree/main/open-inquiry)')
        files[name] = data
    return files


def kit():
    # Storing the short text files directly makes the bytes independent of zlib.
    buffer = BytesIO()
    with ZipFile(buffer, 'w') as archive:
        for name, data in kit_files().items():
            entry = ZipInfo(name, date_time=(2026, 12, 16, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
    return buffer.getvalue()


def checksum(path):
    h = sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def inventory():
    # Index only reviewed paths under version control, never local data or caches.
    raw = subprocess.check_output(
        ['git', 'ls-files', '-z', '--', 'open-inquiry/'], cwd=BASE)
    paths = sorted(BASE / name.decode() for name in raw.split(b'\0') if name)
    if KIT not in paths:
        raise ValueError("Stage the starter kit before building the inventory")
    for path in paths:
        if path == INDEX:
            continue
        name = path.relative_to(BOOK).as_posix()
        if not path.is_file() or path.is_symlink() or any(c in name for c in '\n\r\\'):
            raise ValueError(f"Unexpected path {name!r}")
        yield f'{checksum(path)}  {name}\n'


def check():
    with ZipFile(KIT) as archive:
        expected = kit_files()
        if archive.namelist() != list(expected) or any(
                archive.read(k) != v for k, v in expected.items()):
            raise ValueError("Starter contents differ from the lesson")
    if INDEX.read_bytes() != ''.join(inventory()).encode():
        raise ValueError("Public inventory differs from the files")
    print(f'Checked {len(INDEX.read_text().splitlines())} files and the starter kit')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true',
                        help='rebuild after staging reviewed public files')
    if parser.parse_args().build:
        KIT.write_bytes(kit())
        tracked = subprocess.run(
            ['git', 'ls-files', '--error-unmatch', '--', str(KIT)],
            cwd=BASE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if tracked.returncode != 0:
            raise SystemExit("Stage the new ZIP, then run --build again")
        INDEX.write_bytes(''.join(inventory()).encode())
    check()
