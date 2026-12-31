"""Zip a built Hugging Face release folder for staging on the project Drive.

Usage, from anywhere:

    python3 -I tools/pack_hf_release.py OUT NAME:VERSION:FOLDER [NAME:VERSION:FOLDER ...]

FOLDER is one folder built by a repository's tools/build_hf_release.py: it
holds the release's files, its card (README.md) and HF_RELEASE.json, which
lists every other file with its size and SHA-256. For each release this writes
OUT/NAME/, which must be empty or missing, with:

- NAME-VERSION-COMMIT.zip: the folder's files at the top of the zip, sorted,
  with one fixed date, so the same folder gives the same zip (with the same
  Python and zlib);
- README.md and HF_RELEASE.json, copied from the folder, to read on the Drive;
- SHA256SUMS.txt: the zip's own SHA-256.

It checks every release before writing any, and stops, writing nothing,
unless each folder holds exactly the files its manifest lists (plus the
manifest itself), each a regular file with the listed size and hash, the
manifest lists README.md, its commit is a hexadecimal commit id (7 to 40
characters), and its name is NAME. It refuses symbolic links, empty folders
and anything that is not a regular file, and an OUT/NAME/ that already holds
files. After writing each release, it reads the zip back and checks every
file in it, the manifest included, against the folder. If writing or that
check fails, for any reason, including a damaged zip, it removes what it
wrote for that release (and any folders it made for it) and stops with exit
code 1.
"""
import hashlib
import json
import re
import sys
import zipfile
import zlib
from pathlib import Path

DATE = (2026, 12, 31, 0, 0, 0)
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
COMMIT = re.compile(r"[0-9a-f]{7,40}")
USAGE = "python3 -I tools/pack_hf_release.py OUT NAME:VERSION:FOLDER [NAME:VERSION:FOLDER ...]"


class PackError(Exception):
    pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_folder(folder, name):
    """Return (manifest, sorted file list) if the folder matches its manifest."""
    try:
        manifest = json.loads((folder / "HF_RELEASE.json").read_text(encoding="utf-8"))
        listed = {e["path"]: e for e in manifest["files"]}
        commit = manifest["commit"]
        for entry in listed.values():
            int(entry["bytes"]), str(entry["sha256"])
    except (OSError, ValueError, KeyError, TypeError):
        raise PackError(f"{folder}: no readable HF_RELEASE.json")
    if "README.md" not in listed:
        raise PackError(f"{folder}: the manifest lists no README.md (the card)")
    for path in folder.rglob("*"):
        if path.is_symlink():
            raise PackError(f"{folder}: {path.relative_to(folder)} is a symbolic link")
        if path.is_dir():
            if not any(path.iterdir()):
                raise PackError(f"{folder}: {path.relative_to(folder)} is an empty folder")
        elif not path.is_file():
            raise PackError(f"{folder}: {path.relative_to(folder)} is not a regular file")
    if manifest.get("name") != name:
        raise PackError(f"{folder}: manifest names {manifest.get('name')!r}, not {name!r}")
    files = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
    expected = sorted(set(listed) | {"HF_RELEASE.json"})
    if files != expected:
        extra = sorted(set(files) - set(expected))
        missing = sorted(set(expected) - set(files))
        raise PackError(f"{folder}: files differ from the manifest (extra {extra}, missing {missing})")
    for path, entry in listed.items():
        data = (folder / path).read_bytes()
        if len(data) != entry["bytes"] or sha(data) != entry["sha256"]:
            raise PackError(f"{folder}: {path} does not match the manifest")
    if not isinstance(commit, str) or not COMMIT.fullmatch(commit):
        raise PackError(f"{folder}: the manifest's commit is not a commit id")
    return manifest, files


def check(out, name, version, folder):
    """Everything pack() checks before it writes: return (manifest, files, dest)."""
    for word in (name, version):
        if not WORD.fullmatch(word):
            raise PackError(f"not a plain name or version: {word!r}")
    manifest, files = check_folder(Path(folder), name)
    dest = Path(out) / name
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise PackError(f"{dest} already holds files; pack into an empty folder")
    return manifest, files, dest


def pack(out, name, version, folder):
    folder = Path(folder)
    manifest, files, dest = check(out, name, version, folder)
    made = []
    for parent in [dest, *dest.parents]:
        if parent.exists():
            break
        made.append(parent)
    try:
        dest.mkdir(parents=True, exist_ok=True)
        return write(dest, name, version, folder, manifest, files)
    except (PackError, OSError, zipfile.BadZipFile, zlib.error) as e:
        if dest.is_dir():
            for child in dest.iterdir():
                child.unlink()
        for path in made:
            if path.is_dir():
                path.rmdir()
        if isinstance(e, PackError):
            raise
        raise PackError(f"{dest}: {type(e).__name__}: {e}; nothing kept") from e


def write(dest, name, version, folder, manifest, files):
    zname = f"{name}-{version}-{manifest['commit'][:7]}.zip"
    with zipfile.ZipFile(dest / zname, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            info = zipfile.ZipInfo(rel, date_time=DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (folder / rel).read_bytes())
    for copied in ("README.md", "HF_RELEASE.json"):
        (dest / copied).write_bytes((folder / copied).read_bytes())
    zsha = sha((dest / zname).read_bytes())
    (dest / "SHA256SUMS.txt").write_text(f"{zsha}  {zname}\n", encoding="utf-8")
    read_back(dest / zname, folder, manifest, files)
    return dest / zname, zsha, len(files)


def read_back(zpath, folder, manifest, files):
    """Open the written zip and check every file in it against the folder."""
    listed = {e["path"]: e["sha256"] for e in manifest["files"]}
    with zipfile.ZipFile(zpath) as z:
        if sorted(z.namelist()) != files:
            raise PackError(f"{zpath.name}: the zip's file list differs from the folder")
        for path, digest in listed.items():
            if sha(z.read(path)) != digest:
                raise PackError(f"{zpath.name}: {path} differs from the manifest")
        if z.read("HF_RELEASE.json") != (folder / "HF_RELEASE.json").read_bytes():
            raise PackError(f"{zpath.name}: HF_RELEASE.json differs from the folder's")


def main(argv):
    if len(argv) < 3:
        print(f"usage: {USAGE}", file=sys.stderr)
        return 2
    try:
        specs = []
        for spec in argv[2:]:
            parts = spec.split(":", 2)
            if len(parts) != 3 or not all(parts):
                raise PackError(f"expected NAME:VERSION:FOLDER, got {spec!r}")
            specs.append(parts)
        names = [parts[0] for parts in specs]
        if len(set(names)) != len(names):
            raise PackError("each NAME may appear only once")
        for parts in specs:
            check(argv[1], *parts)
        for parts in specs:
            path, zsha, count = pack(argv[1], *parts)
            print(f"{path.name}: {path.stat().st_size} bytes, {count} files, sha256 {zsha}")
    except PackError as e:
        print(f"pack_hf_release: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
