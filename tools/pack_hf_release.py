"""Zip a built Hugging Face release folder for staging on the project Drive.

Usage, from anywhere:

    python3 -I tools/pack_hf_release.py OUT NAME:VERSION:FOLDER [NAME:VERSION:FOLDER ...]

FOLDER is one folder built by a repository's tools/build_hf_release.py: it
holds the release's files, its card (README.md) and HF_RELEASE.json, which
lists every other file with its size and SHA-256. For each release this writes
OUT/NAME/ with:

- NAME-VERSION-COMMIT.zip: the folder's files at the top of the zip, sorted,
  with one fixed date, so the same folder always gives the same zip;
- README.md and HF_RELEASE.json, copied from the folder, to read on the Drive;
- SHA256SUMS.txt: the zip's own SHA-256.

It stops, and writes nothing for that release, unless the folder holds exactly
the files its manifest lists (plus the manifest itself), each with the listed
size and hash, and the manifest's name is NAME. After writing, it reads the zip
back and checks every file against the manifest again.
"""
import hashlib
import json
import sys
import zipfile
from pathlib import Path

DATE = (2026, 12, 31, 0, 0, 0)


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
    except (OSError, ValueError, KeyError, TypeError):
        raise PackError(f"{folder}: no readable HF_RELEASE.json")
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
    if not isinstance(commit, str) or len(commit) < 7:
        raise PackError(f"{folder}: the manifest's commit is not a commit id")
    return manifest, files


def pack(out, name, version, folder):
    folder = Path(folder)
    manifest, files = check_folder(folder, name)
    dest = Path(out) / name
    dest.mkdir(parents=True, exist_ok=True)
    zname = f"{name}-{version}-{manifest['commit'][:7]}.zip"
    with zipfile.ZipFile(dest / zname, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in files:
            info = zipfile.ZipInfo(rel, date_time=DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (folder / rel).read_bytes())
    for copied in ("README.md", "HF_RELEASE.json"):
        (dest / copied).write_bytes((folder / copied).read_bytes())
    zsha = sha((dest / zname).read_bytes())
    (dest / "SHA256SUMS.txt").write_text(f"{zsha}  {zname}\n", encoding="utf-8")
    listed = {e["path"]: e["sha256"] for e in manifest["files"]}
    with zipfile.ZipFile(dest / zname) as z:
        if sorted(z.namelist()) != files:
            raise PackError(f"{zname}: the zip's file list differs from the folder")
        for path, digest in listed.items():
            if sha(z.read(path)) != digest:
                raise PackError(f"{zname}: {path} differs from the manifest")
    return dest / zname, zsha, len(files)


def main(argv):
    if len(argv) < 3:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        for spec in argv[2:]:
            parts = spec.split(":", 2)
            if len(parts) != 3 or not all(parts):
                raise PackError(f"expected NAME:VERSION:FOLDER, got {spec!r}")
            path, zsha, count = pack(argv[1], *parts)
            print(f"{path.name}: {path.stat().st_size} bytes, {count} files, sha256 {zsha}")
    except PackError as e:
        print(f"pack_hf_release: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
