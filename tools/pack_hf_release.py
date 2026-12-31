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
- README.md and HF_RELEASE.json, from the same bytes as the zip, to read on
  the Drive;
- SHA256SUMS.txt: the zip's own SHA-256.

It checks every release before writing any, and stops, writing nothing, unless
each folder holds exactly the files its manifest lists (plus the manifest
itself), each a regular file with the listed size and hash, the manifest
repeats no key, lists README.md and lists each path once, as text that is
valid UTF-8, with a whole-number size and a 64-character lowercase SHA-256,
its commit is a hexadecimal commit id (7 to 40 characters), and its name is
NAME. It refuses symbolic links, empty folders and anything that is not a
regular file, an OUT/NAME/ that already holds files or is a file, and an OUT
inside FOLDER (symbolic links followed). For the zip and the copies it reads
each file once, checks those bytes against the manifest again, and builds the
zip in memory. It writes the zip under a temporary name, reads it back, checks
every member, both copies, SHA256SUMS.txt and the written bytes, and only then
gives the zip its name. Building the zip in memory needs about twice the
release's size in memory. If anything fails while writing a release, for any
reason, it removes the files it wrote for that release (and any folders it
made for it) and stops with exit code 1; an interrupt is cleaned up the same
way and then passed on. Releases already written by the same run are kept.
"""
import hashlib
import io
import json
import os
import re
import sys
import zipfile
import zlib
from pathlib import Path

DATE = (2026, 12, 31, 0, 0, 0)
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
COMMIT = re.compile(r"[0-9a-f]{7,40}")
SHA256 = re.compile(r"[0-9a-f]{64}")
WRITTEN = ("README.md", "HF_RELEASE.json", "SHA256SUMS.txt")
USAGE = "python3 -I tools/pack_hf_release.py OUT NAME:VERSION:FOLDER [NAME:VERSION:FOLDER ...]"


class PackError(Exception):
    pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def unique(pairs):
    """json object_pairs_hook: refuse an object that repeats a key."""
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("a key appears twice")
    return dict(pairs)


def parse_manifest(raw):
    return json.loads(raw.decode("utf-8") if isinstance(raw, bytes) else raw, object_pairs_hook=unique)


def check_folder(folder, name):
    """Return (manifest, sorted file list, manifest bytes) if the folder matches its manifest."""
    try:
        raw = (folder / "HF_RELEASE.json").read_bytes()
        manifest = parse_manifest(raw)
        entries = manifest["files"]
        listed = {e["path"]: e for e in entries}
        commit = manifest["commit"]
        for entry in listed.values():
            size, digest = entry["bytes"], entry["sha256"]
            if type(size) is not int or size < 0 or not isinstance(digest, str) or not SHA256.fullmatch(digest):
                raise ValueError("a size or hash is not well formed")
    except (OSError, ValueError, KeyError, TypeError, RecursionError, OverflowError):
        raise PackError(f"{folder}: no readable HF_RELEASE.json")
    if not isinstance(entries, list) or not all(isinstance(path, str) for path in listed):
        raise PackError(f"{folder}: the manifest's files are not a list of text paths")
    if len(listed) != len(entries):
        raise PackError(f"{folder}: the manifest lists a path more than once")
    if "README.md" not in listed:
        raise PackError(f"{folder}: the manifest lists no README.md (the card)")
    try:
        found = list(folder.rglob("*"))
        for path in found:
            if path.is_symlink():
                raise PackError(f"{folder}: {path.relative_to(folder)} is a symbolic link")
            if path.is_dir():
                if not any(path.iterdir()):
                    raise PackError(f"{folder}: {path.relative_to(folder)} is an empty folder")
            elif not path.is_file():
                raise PackError(f"{folder}: {path.relative_to(folder)} is not a regular file")
    except OSError as e:
        raise PackError(f"{folder}: can't list its files ({e.strerror or e})")
    for path in listed:
        try:
            path.encode("utf-8")
        except UnicodeEncodeError:
            raise PackError(f"{folder}: {path!r} is not a valid UTF-8 path")
    if manifest.get("name") != name:
        raise PackError(f"{folder}: manifest names {manifest.get('name')!r}, not {name!r}")
    files = sorted(p.relative_to(folder).as_posix() for p in found if p.is_file())
    expected = sorted(set(listed) | {"HF_RELEASE.json"})
    if files != expected:
        extra = sorted(set(files) - set(expected))
        missing = sorted(set(expected) - set(files))
        raise PackError(f"{folder}: files differ from the manifest (extra {extra}, missing {missing})")
    for path, entry in listed.items():
        matches(folder, path, entry)
    if not isinstance(commit, str) or not COMMIT.fullmatch(commit):
        raise PackError(f"{folder}: the manifest's commit is not a commit id")
    return manifest, files, raw


def matches(folder, path, entry):
    """Read one listed file and return its bytes if they match the manifest."""
    try:
        data = (folder / path).read_bytes()
    except OSError as e:
        raise PackError(f"{folder}: {path} can't be read ({e.strerror or e})")
    if len(data) != entry["bytes"] or sha(data) != entry["sha256"]:
        raise PackError(f"{folder}: {path} does not match the manifest")
    return data


def check(out, name, version, folder):
    """Everything pack() checks before it writes: return (manifest, files, dest, raw)."""
    for word in (name, version):
        if not WORD.fullmatch(word):
            raise PackError(f"not a plain name or version: {word!r}")
    manifest, files, raw = check_folder(Path(folder), name)
    dest = Path(os.path.abspath(Path(out) / name))
    source = Path(folder).resolve()
    if dest.resolve() == source or source in dest.resolve().parents:
        raise PackError(f"{dest} is inside {source}; pack outside the release folder")
    try:
        if dest.exists() and not dest.is_dir():
            raise PackError(f"{dest} is a file, not a folder")
        if dest.is_dir() and any(dest.iterdir()):
            raise PackError(f"{dest} already holds files; pack into an empty folder")
    except OSError as e:
        raise PackError(f"{dest}: can't be checked ({e.strerror or e})")
    return manifest, files, dest, raw


def pack(out, name, version, folder):
    folder = Path(folder)
    manifest, files, dest, raw = check(out, name, version, folder)
    made = []
    for parent in [dest, *dest.parents]:
        if parent.exists():
            break
        made.append(parent)
    try:
        dest.mkdir(parents=True, exist_ok=True)
        return write(dest, name, version, folder, manifest, files, raw)
    except BaseException as e:
        clean(dest, made, f"{name}-{version}-{manifest['commit'][:7]}.zip")
        if isinstance(e, PackError) or not isinstance(e, Exception):
            raise
        raise PackError(f"{dest}: {type(e).__name__}: {e}; nothing kept") from e


def clean(dest, made, zname):
    """Remove the files pack() wrote into dest, and the folders it made."""
    for written in (zname, zname + ".partial", *WRITTEN):
        try:
            (dest / written).unlink(missing_ok=True)
        except OSError as e:
            print(f"pack_hf_release: could not remove {dest / written}: {e}", file=sys.stderr)
    for path in made:
        try:
            if path.is_dir():
                path.rmdir()
        except OSError as e:
            print(f"pack_hf_release: could not remove {path}: {e}", file=sys.stderr)


def write(dest, name, version, folder, manifest, files, raw):
    entries = {e["path"]: e for e in manifest["files"]}
    data = {rel: matches(folder, rel, entries[rel]) if rel in entries else (folder / rel).read_bytes()
            for rel in files}
    if data["HF_RELEASE.json"] != raw:
        raise PackError(f"{folder}: HF_RELEASE.json changed while packing")
    zname = f"{name}-{version}-{manifest['commit'][:7]}.zip"
    partial = dest / (zname + ".partial")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            info = zipfile.ZipInfo(rel, date_time=DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data[rel])
    zbytes = buffer.getvalue()
    zsha = sha(zbytes)
    partial.write_bytes(zbytes)
    for copied in ("README.md", "HF_RELEASE.json"):
        (dest / copied).write_bytes(data[copied])
    (dest / "SHA256SUMS.txt").write_bytes(f"{zsha}  {zname}\n".encode("utf-8"))
    read_back(partial, dest, data, zsha)
    partial.rename(dest / zname)
    if sha((dest / zname).read_bytes()) != zsha:
        raise PackError(f"{zname}: changed after it was checked")
    return dest / zname, zsha, len(files)


def read_back(zpath, dest, data, zsha):
    """Open the written zip and check every member, the copies, SHA256SUMS.txt
    and the written bytes against the zip built in memory."""
    with zipfile.ZipFile(zpath) as z:
        if sorted(z.namelist()) != sorted(data):
            raise PackError(f"{zpath.name}: the zip's file list differs from the folder")
        for rel, expected in data.items():
            if z.read(rel) != expected:
                raise PackError(f"{zpath.name}: {rel} differs from the folder")
    for copied in ("README.md", "HF_RELEASE.json"):
        if (dest / copied).read_bytes() != data[copied]:
            raise PackError(f"{dest / copied}: differs from the zip")
    zname = zpath.name[:-len(".partial")] if zpath.name.endswith(".partial") else zpath.name
    if (dest / "SHA256SUMS.txt").read_bytes() != f"{zsha}  {zname}\n".encode("utf-8"):
        raise PackError(f"{dest / 'SHA256SUMS.txt'}: differs from the zip's checksum")
    if sha(zpath.read_bytes()) != zsha:
        raise PackError(f"{zpath.name}: differs from the zip that was built")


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
