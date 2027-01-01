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
repeats no key, holds no NaN or infinite number, lists README.md and lists
each path once, as text that is valid UTF-8, with no two paths (or folders on
their paths) that differ only in letter case or Unicode form, since they would
collide on file systems that ignore them (case on macOS and Windows, Unicode
form on macOS); with a whole-number size and a 64-character lowercase
SHA-256, its commit is a hexadecimal commit id (7 to 40 characters), and its
name is NAME. It refuses symbolic links, empty folders and anything that is
not a regular file (HF_RELEASE.json is checked before it is read), an
OUT/NAME/ that is a symbolic link, a file, a folder that already holds
files or an empty folder that belongs to another user, and an OUT inside
FOLDER. OUT's own symbolic links are followed before `..` is applied, so OUT
names the folder it really is; the paths it prints are those real paths.

For the zip and the copies it reads each file once, checks those bytes against
the manifest again, and builds the zip in memory. It writes the release into a
folder of its own beside OUT/NAME/ (the private folder: OUT/.NAME.partial-,
then 16 random hex digits), made as any new folder there would be, so OUT
itself must be writable and the release gets the mode, group and default
access list a new OUT/NAME/ gets. It creates each file there as new, reads the
zip back, checks every member, both copies, SHA256SUMS.txt and the written
bytes, and only then renames the folder to OUT/NAME/, in one step. An empty
OUT/NAME/ is replaced by the rename, and the release is given its mode first
if that differs (not its owner, group or access list; a note says so if the
mode can't be given); anything else found there by then, a
symbolic link included, makes the rename fail and is left as it is. So
OUT/NAME/ is either a complete, checked release or as it was before the run
(missing, or an empty folder). On Windows, which renames only onto a missing
name, an empty OUT/NAME/ is removed just before the rename and made again if
the rename fails or is interrupted, including by a Ctrl-C that lands in a
rename that then fails (a note says so if it can't be); a second Ctrl-C, or a
kill at that instant, can leave it missing or without its mode. A power cut is
another matter: nothing is synced to disk. Packing needs up to about five
times the release's size in memory.

If anything fails while writing a release, for any reason, it removes the
private folder, and any folders it made for OUT if they are still empty, and
stops with exit code 1. An interrupt (Ctrl-C) is cleaned up the same way and
then passed on: every folder is recorded before it is made, and an interrupt
that Python raises while the cleanup is removing a folder is held, once,
until the cleanup is done: that removal is tried again, and if the retry
fails the failure is said and the cleanup still goes on. A second interrupt, or one
raised at another moment of a failure or of the cleanup, can stop the
cleanup, which then leaves what a SIGTERM leaves: one that lands in a slow
removal that then fails is raised only as the failure is handled, say, and
one can land before the cleanup's first removal. It catches no other
signal: SIGTERM, SIGHUP or SIGKILL end it at once, as they
would any program, including in a read or write stuck on a stalled network or
FUSE folder wherever the system itself can end it (Ctrl-C can't, there, since
Python catches it). A run ended that way leaves at most its private folder,
which is not a release and can be deleted (the next run for the same NAME says
it is there), and any folders it made for OUT. Releases already written by the
same run are kept. These guarantees assume that nothing else writes into OUT
while it runs: it checks just before it makes the private folder that OUT is
still the real folder, and its cleanup removes nothing through a folder that
has been swapped for a link.
"""
import errno
import hashlib
import io
import json
import math
import os
import re
import secrets
import shutil
import stat
import sys
import unicodedata
import zipfile
import zlib
from pathlib import Path

DATE = (2026, 12, 31, 0, 0, 0)
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
COMMIT = re.compile(r"[0-9a-f]{7,40}")
SHA256 = re.compile(r"[0-9a-f]{64}")
USAGE = "python3 -I tools/pack_hf_release.py OUT NAME:VERSION:FOLDER [NAME:VERSION:FOLDER ...]"


class PackError(Exception):
    pass


def say(message):
    """Print to stderr; a closed terminal (EIO) or broken pipe does not stop the
    run, and with no stderr at all (2>&-) nothing is printed."""
    if sys.stderr is None:
        return
    try:
        print(f"pack_hf_release: {message}", file=sys.stderr)
    except (OSError, ValueError):
        pass


def sha(data):
    return hashlib.sha256(data).hexdigest()


def unique(pairs):
    """json object_pairs_hook: refuse an object that repeats a key."""
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)):
        raise ValueError("a key appears twice")
    return dict(pairs)


def no_constant(name):
    """json parse_constant: refuse NaN, Infinity and -Infinity anywhere."""
    raise ValueError(f"{name} is not a JSON number")


def finite(text):
    """json parse_float: refuse a number too large to be finite, such as 1e400."""
    value = float(text)
    if not math.isfinite(value):
        raise ValueError(f"{text} is not a finite number")
    return value


def parse_manifest(raw):
    return json.loads(raw.decode("utf-8") if isinstance(raw, bytes) else raw,
                      object_pairs_hook=unique, parse_constant=no_constant, parse_float=finite)


def fold(text):
    """Unicode's canonical caseless form, NFD(casefold(NFD(text)))."""
    return unicodedata.normalize("NFD", unicodedata.normalize("NFD", text).casefold())


def resolved(path):
    """The real path, symbolic links followed; a path that can't be resolved is refused."""
    try:
        return Path(path).resolve()
    except (OSError, RuntimeError) as e:
        raise PackError(f"{path}: can't be resolved ({e})")


def check_folder(folder, name):
    """Return (manifest, sorted file list, manifest bytes) if the folder matches its manifest."""
    try:
        mode = os.lstat(folder / "HF_RELEASE.json").st_mode
    except OSError:
        raise PackError(f"{folder}: no readable HF_RELEASE.json")
    if not stat.S_ISREG(mode):
        raise PackError(f"{folder}: HF_RELEASE.json is not a regular file")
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
    seen = {}
    for path in sorted(set(listed) | {"HF_RELEASE.json"}):
        parts = path.split("/")
        for i in range(1, len(parts) + 1):
            prefix = "/".join(parts[:i])
            first = seen.setdefault(fold(prefix), prefix)
            if first != prefix:
                raise PackError(f"{folder}: {first!r} and {prefix!r} differ only in letter case or Unicode form")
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
    dest = resolved(out) / name
    source = resolved(folder)
    if dest == source or source in dest.parents:
        raise PackError(f"{dest} is inside {source}; pack outside the release folder")
    try:
        if dest.is_symlink():
            raise PackError(f"{dest} is a symbolic link; pack into a real folder")
        if dest.exists() and not dest.is_dir():
            raise PackError(f"{dest} is a file, not a folder")
        if dest.is_dir() and any(dest.iterdir()):
            raise PackError(f"{dest} already holds files; pack into an empty folder")
        if dest.is_dir() and not owned(dest.stat()):
            raise PackError(f"{dest} belongs to another user; pack into a missing folder or an empty one of your own")
    except OSError as e:
        raise PackError(f"{dest}: can't be checked ({e.strerror or e})")
    return manifest, files, dest, raw


def pack(out, name, version, folder):
    """Write one release into a private folder beside OUT/NAME/, check it there,
    then rename it to OUT/NAME/. Returns (zip path, its SHA-256, file count)."""
    folder = Path(folder)
    manifest, files, dest, raw = check(out, name, version, folder)
    made, private = [], []  # each recorded before it is made, so an interrupt can't skip one
    try:
        make_folders(dest.parent, made)
        left = sorted(p.name for p in dest.parent.glob(f".{name}.partial-*"))
        if left:
            say(f"{dest.parent}: {', '.join(left)} left by a run that was stopped, or by one "
                "still running; not a release, and once no other run is going it can be deleted")
        if dest.parent.is_symlink() or resolved(dest.parent) != dest.parent:
            raise PackError(f"{dest.parent} changed after it was checked")
        tmp = make_private(dest.parent, name, private)
        zname, zsha = write(tmp, name, version, folder, manifest, files, raw)
        publish(tmp, dest)
        private.clear()  # it is OUT/NAME/ now
        return dest / zname, zsha, len(files)
    except BaseException as e:
        try:
            failures = clean(private, made)
        except KeyboardInterrupt:
            if isinstance(e, Exception):  # say what failed before the interrupt is passed on
                say(e if isinstance(e, PackError) else f"{dest}: {type(e).__name__}: {e}")
            raise
        if isinstance(e, PackError) or not isinstance(e, Exception):
            raise
        kept = "some files could not be removed (see above)" if failures else "nothing kept"
        raise PackError(f"{dest}: {type(e).__name__}: {e}; {kept}") from e


def make_folders(dest, made):
    """Make dest and its missing parents, recording (deepest first) only the
    folders this run made."""
    missing = []
    for parent in [dest, *dest.parents]:
        if parent.exists() or parent.is_symlink():
            break
        missing.append(parent)
    for path in reversed(missing):
        made.insert(0, path)
        try:
            path.mkdir()
        except FileExistsError:
            made.remove(path)  # someone else made it: not this run's to remove


def make_private(parent, name, private):
    """Make this run's own folder in parent, recording its path in private
    before it is made. It is made as any new folder there would be, so it gets
    the mode, group and default access list a new OUT/NAME/ gets."""
    for _ in range(100):
        path = parent / f".{name}.partial-{secrets.token_hex(8)}"
        private.append(path)
        try:
            os.mkdir(path)
            return path
        except FileExistsError:
            private.remove(path)
    raise PackError(f"{parent}: can't make a private folder there")


def create(path, data):
    """Write data to a new file; never replace a file that exists."""
    with open(path, "xb") as f:
        f.write(data)


def remove_private(tmp):
    if not tmp.exists() and not tmp.is_symlink():
        return
    if tmp.is_symlink() or resolved(tmp) != tmp:
        raise OSError(f"{tmp} is no longer the folder this run made")
    shutil.rmtree(tmp)


def remove_made(path):
    if not path.exists() and not path.is_symlink():
        return
    if path.is_symlink() or resolved(path) != path:
        raise OSError(f"{path} is no longer the folder this run made")
    if any(path.iterdir()):
        return  # it holds something now: not this run's to remove
    path.rmdir()


def clean(private, made):
    """Remove the private folder, whose files this run wrote, then the folders
    this run made for OUT if they are empty. Nothing is removed through a
    folder that is no longer the real one. A Ctrl-C that Python raises while
    a folder is being removed is held, once: that step is tried again (if the
    retry fails, that is said and counted), the cleanup goes on, and the
    interrupt is passed on at the end. One that lands in a removal that then
    fails (Python raises it only as the failure is handled), one at another
    moment of the cleanup, or a second one, can stop it. The Ctrl-C or failure
    the cleanup is for is not one of these: a removal that fails after it is
    said and counted. Returns how many could not be removed."""
    failures = 0
    held = None
    started_by = sys.exc_info()[1]  # the failure or Ctrl-C this cleanup is for: the context of every error raised here
    for step, paths in ((remove_private, private), (remove_made, made)):
        for path in paths:
            for _ in range(2):
                try:
                    step(path)
                    break
                except KeyboardInterrupt as e:
                    if held is not None:
                        raise
                    held = e
                except (OSError, PackError) as e:
                    if isinstance(e.__context__, KeyboardInterrupt) and e.__context__ is not started_by:
                        # a Ctrl-C during this step, which rmtree on 3.11 and 3.12 can turn into EBADF
                        if held is not None:
                            raise e.__context__ from None
                        held = e.__context__
                        continue
                    failures += 1
                    say(f"could not remove {path}: {e}")
                    break
    if held is not None:
        raise held
    return failures


def write(tmp, name, version, folder, manifest, files, raw):
    """Write the zip, the two copies and SHA256SUMS.txt into the private folder
    tmp, then read them back. Returns (zip name, its SHA-256)."""
    entries = {e["path"]: e for e in manifest["files"]}
    data = {rel: matches(folder, rel, entries[rel]) if rel in entries else (folder / rel).read_bytes()
            for rel in files}
    if data["HF_RELEASE.json"] != raw:
        raise PackError(f"{folder}: HF_RELEASE.json changed while packing")
    zname = f"{name}-{version}-{manifest['commit'][:7]}.zip"
    buffer = io.BytesIO()
    z = None
    try:
        with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
            for rel in files:
                info = zipfile.ZipInfo(rel, date_time=DATE)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                z.writestr(info, data[rel])
    except ValueError as e:
        # An interrupt inside a member leaves it open, and zipfile then refuses
        # to close the zip with a ValueError: pass the interrupt on instead.
        if isinstance(e.__context__, KeyboardInterrupt):
            if z is not None:
                z.fp = None  # the zip is dropped: keep zipfile from closing it again when collected
            raise e.__context__ from None
        raise
    zbytes = buffer.getvalue()
    zsha = sha(zbytes)
    create(tmp / zname, zbytes)
    for copied in ("README.md", "HF_RELEASE.json"):
        create(tmp / copied, data[copied])
    create(tmp / "SHA256SUMS.txt", f"{zsha}  {zname}\n".encode("utf-8"))
    read_back(tmp / zname, tmp, data, zsha)
    return zname, zsha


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
    if (dest / "SHA256SUMS.txt").read_bytes() != f"{zsha}  {zpath.name}\n".encode("utf-8"):
        raise PackError(f"{dest / 'SHA256SUMS.txt'}: differs from the zip's checksum")
    if sha(zpath.read_bytes()) != zsha:
        raise PackError(f"{zpath.name}: differs from the zip that was built")


def owned(st):
    """Whether this run's user owns the file st describes (always, where the
    system has no user ids)."""
    return not hasattr(os, "geteuid") or st.st_uid == os.geteuid()


def publish(tmp, dest):
    """Rename the checked private folder to dest in one step. dest must still be
    missing or an empty folder: the rename replaces an empty folder and fails
    on anything else, a link included, which it leaves as it is. The private
    folder was made as a new folder there would be; one that replaces an empty
    dest is first given that folder's mode, if it differs, and the mode is
    checked after. On Windows, which renames only onto a missing name, an
    empty dest is removed just before the rename and made again if the rename
    fails or is interrupted."""
    try:
        before = os.lstat(dest)
    except FileNotFoundError:
        before = None
    except OSError as e:
        raise PackError(f"{dest}: can't be checked ({e.strerror or e})")
    folder_before = before is not None and stat.S_ISDIR(before.st_mode)
    if folder_before and not owned(before):
        raise PackError(f"{dest}: it belongs to another user now; it changed after it was checked")
    if folder_before:
        want = stat.S_IMODE(before.st_mode)
        try:
            if stat.S_IMODE(os.stat(tmp).st_mode) != want:
                os.chmod(tmp, want)  # a system may drop the setgid bit here: checked below
                if stat.S_IMODE(os.stat(tmp).st_mode) != want:
                    raise OSError(errno.EPERM, f"the system set {oct(stat.S_IMODE(os.stat(tmp).st_mode))}, not {oct(want)}")
        except OSError as e:
            say(f"{dest}: the empty folder's mode can't be given to the release ({e.strerror or e}); "
                "the release keeps the mode the system gave it")
    removed = False
    try:
        if os.name == "nt" and folder_before:
            removed = True  # set first: an interrupt as rmdir returns must still make dest again
            dest.rmdir()  # this fails if dest holds anything
        os.rename(tmp, dest)
    except BaseException as e:
        if removed:
            try:
                make_again(dest, before)
            except KeyboardInterrupt:
                # A Ctrl-C that lands in a rename that then fails is raised only as the failure
                # is handled (on Windows, the only order): make the folder again all the same.
                make_again(dest, before, again=True)
                raise
        if not isinstance(e, OSError):
            raise
        if e.errno in (errno.ENOTEMPTY, errno.EEXIST, errno.ENOTDIR, errno.EISDIR):
            raise PackError(f"{dest}: {e.strerror}; it changed after it was checked, "
                            "or this file system can't replace an empty folder")
        raise PackError(f"{dest}: can't be written ({e.strerror or e})")


def empty_folder(path):
    """Whether path is a real, empty folder; False if that can't be told."""
    try:
        return path.is_dir() and not path.is_symlink() and not any(path.iterdir())
    except OSError:
        return False


def make_again(dest, before, again=False):
    """Make again, as far as possible, the empty folder publish() removed, with
    its mode. Called again after a Ctrl-C, it gives that mode to an empty
    folder there that lacks it (one the first call made); a folder that
    already has it, or anything else there, is left as it is."""
    try:
        os.mkdir(dest)
    except FileExistsError:
        if not (again and empty_folder(dest)):
            return  # the rename went through, or something else is there now: leave it
    except OSError as e:
        say(f"{dest}: the empty folder that was there could not be made again ({e.strerror or e})")
        return
    try:
        want = stat.S_IMODE(before.st_mode)
        if stat.S_IMODE(os.stat(dest).st_mode) != want:
            os.chmod(dest, want)
    except OSError as e:
        say(f"{dest}: made again, but its mode can't be set ({e.strerror or e})")


def main(argv):
    if len(argv) < 3:
        if sys.stderr is not None:
            try:
                print(f"usage: {USAGE}", file=sys.stderr)
            except (OSError, ValueError):
                pass
        return 2
    written = []
    try:
        specs = []
        for spec in argv[2:]:
            parts = spec.split(":", 2)
            if len(parts) != 3 or not all(parts):
                raise PackError(f"expected NAME:VERSION:FOLDER, got {spec!r}")
            specs.append(parts)
        names = [parts[0] for parts in specs]
        if len({fold(name) for name in names}) != len(names):
            raise PackError("each NAME may appear only once (letter case and Unicode form aside)")
        for parts in specs:
            check(argv[1], *parts)
        for parts in specs:
            path, zsha, count = pack(argv[1], *parts)
            written.append(parts[0])
            try:
                print(f"{path}: {path.stat().st_size} bytes, {count} files, sha256 {zsha}")
            except (OSError, ValueError):
                pass
    except PackError as e:
        say(e)
        return 1
    except KeyboardInterrupt:
        say("interrupted" + (f"; kept: {', '.join(written)}" if written else ""))
        raise
    return 0


def settle_output():
    """Flush stdout and stderr. If that fails (a closed terminal or pipe, or a
    full disk), point them at os.devnull: what could not be printed is dropped,
    and Python's own flush at exit can't change the exit code, which says
    whether the releases were written and checked."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except (OSError, ValueError, AttributeError):
            try:
                devnull = os.open(os.devnull, os.O_WRONLY)
                try:
                    os.dup2(devnull, stream.fileno())
                finally:
                    os.close(devnull)
            except (OSError, ValueError, AttributeError):
                pass


if __name__ == "__main__":
    try:
        code = main(sys.argv)
    finally:
        settle_output()
    sys.exit(code)
