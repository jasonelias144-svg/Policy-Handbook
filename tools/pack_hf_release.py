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
OUT/NAME/ that is a symbolic link, a file or a folder that already holds
files, and an OUT inside FOLDER. OUT's own symbolic links are followed before
`..` is applied, so OUT names the folder it really is; the paths it prints are
those real paths.

For the zip and the copies it reads each file once, checks those bytes against
the manifest again, and builds the zip in memory. It creates every file it
writes as new, so it never overwrites a file, writes the zip under a temporary
name, reads it back, checks every member, both copies, SHA256SUMS.txt and the
written bytes, and only then gives the zip its name. Packing needs up to about
five times the release's size in memory.

If anything fails while writing a release, for any reason, it removes the
files it created for that release, and any folders it made for it if they are
empty, and stops with exit code 1.

Until it makes its first folder it has written nothing, and an interrupt
(Ctrl-C), a termination signal (SIGTERM) or a hang-up (SIGHUP) acts as it does
for any program that doesn't catch it: SIGTERM and SIGHUP end the run where it
stands, which the system can do even in most reads stuck on a stalled network
or FUSE folder. From the first folder until the run ends, the three are only
recorded when they arrive, and acted on at the next step: between files, before
each file is written and between the checks. So a signal can't come between
creating a file and recording it, or during the cleanup, and two signals
together are acted on once. An interrupt is cleaned up and then passed on;
SIGTERM and SIGHUP are cleaned up and stop it with exit code 128 plus the
signal's number. Files are compressed and read back in 4 MiB pieces, with a
check between pieces, so on a local disk a signal is acted on within seconds
for files of up to a few GiB: reading a whole file to check its size and hash,
hashing the zip and writing it are single steps, which take longer for larger
files and on slow storage. The same signal sent again, a second or more after
the first (Ctrl-C pressed again, or SIGTERM sent again), ends the run at once,
as the system would, without cleaning up. A copy that comes sooner is taken as
the same signal: GNU timeout sends SIGTERM to the packer and then to its
process group, and a launcher may pass on a Ctrl-C that the terminal also
sends. The repeat ends a step that waits for something that never comes, such
as a pipe that is never written. It does not end a read or write stuck inside
the system itself, as on a stalled network or FUSE folder: no signal the packer
catches wakes such a step. After the first folder only SIGKILL (kill -9) ends
it, and not even that once a FUSE daemon has taken the request; the files it
had written are then left in OUT/NAME/ and must be removed by hand. A signal
that is ignored when it starts (as SIGHUP is under nohup) stays ignored.
Releases already written by the same run are kept. These guarantees assume
nothing else writes into OUT/NAME/ while it runs: it checks again just before
writing that OUT/NAME/ is still the real folder, and its cleanup removes
nothing through a folder that has been swapped for a link, at OUT/NAME/ or
above it.
"""
import hashlib
import io
import json
import math
import os
import re
import signal
import stat
import sys
import time
import unicodedata
import zipfile
import zlib
from pathlib import Path

DATE = (2026, 12, 31, 0, 0, 0)
CHUNK = 4 * 1024 * 1024  # bytes compressed or read back between two checkpoints
REPEAT = 1.0  # seconds: a copy of a signal sooner than this is the same signal
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
COMMIT = re.compile(r"[0-9a-f]{7,40}")
SHA256 = re.compile(r"[0-9a-f]{64}")
USAGE = "python3 -I tools/pack_hf_release.py OUT NAME:VERSION:FOLDER [NAME:VERSION:FOLDER ...]"


class PackError(Exception):
    pass


class Stopped(BaseException):
    """A termination signal, acted on at a checkpoint so that pack() cleans up."""

    def __init__(self, signum):
        super().__init__(signum)
        self.signum = signum
        self.during = None  # the release being written, if any


CAUGHT = [getattr(signal, n) for n in ("SIGINT", "SIGTERM", "SIGHUP") if hasattr(signal, n)]
received = []  # signals recorded since main() began
recorded_at = {}  # when each was first recorded (time.monotonic())


def forget_signals():
    received.clear()
    recorded_at.clear()


def note(signum, frame):
    """main()'s signal handler, from the first folder on: record the signal and
    nothing else. The same signal sent again REPEAT seconds or more after the
    first ends the run at once, as the system would, without cleaning up: a way
    out of a step that waits for something that never comes, but not of one
    stuck inside the system. A copy that comes sooner is the same signal (GNU
    timeout sends SIGTERM to the packer and then to its process group)."""
    now = time.monotonic()
    if signum in received:
        if now - recorded_at[signum] < REPEAT:
            return
        if os.name == "posix":
            signal.signal(signum, signal.SIG_DFL)
            os.kill(os.getpid(), signum)
        os._exit(128 + signum)
    received.append(signum)
    recorded_at[signum] = now


def checkpoint():
    """Act on the first signal recorded: Ctrl-C as an interrupt, others as Stopped."""
    if received:
        if received[0] == getattr(signal, "SIGINT", None):
            raise KeyboardInterrupt
        raise Stopped(received[0])


def catch_signals():
    """Record SIGINT, SIGTERM and SIGHUP instead of acting on them at once.
    main() calls it just before the first folder is made; until then they keep
    the actions they had. A signal that is ignored stays ignored. Returns the
    handlers to restore."""
    forget_signals()
    previous = {}
    for signum in CAUGHT:
        try:
            current = signal.getsignal(signum)
            if current in (signal.SIG_IGN, None):
                continue
            previous[signum] = signal.signal(signum, note)
        except (ValueError, OSError):  # not the main thread: leave signals alone
            pass
    return previous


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
    """The real path, symbolic links followed; a loop or an unreadable path is refused."""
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
        checkpoint()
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
    except OSError as e:
        raise PackError(f"{dest}: can't be checked ({e.strerror or e})")
    return manifest, files, dest, raw


def pack(out, name, version, folder, before_writing=None):
    """Write one release. before_writing, if given, is called just before the
    first folder is made: main() uses it to start recording signals."""
    folder = Path(folder)
    manifest, files, dest, raw = check(out, name, version, folder)
    made, created = [], []
    if before_writing is not None:
        before_writing()
    try:
        make_folders(dest, made)
        if dest.is_symlink() or resolved(dest) != dest or any(dest.iterdir()):
            raise PackError(f"{dest} changed after it was checked")
        return write(dest, name, version, folder, manifest, files, raw, created)
    except BaseException as e:
        failures = clean(made, created)
        if isinstance(e, Stopped) and e.during is None:
            e.during, e.left = name, failures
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
        try:
            path.mkdir()
        except FileExistsError:
            continue
        made.insert(0, path)


def create(path, data, created):
    """Write data to a new file and record it; never replace a file that exists.
    No signal acts between the open and the record: main()'s handler only
    records a signal, and the next checkpoint() acts on it."""
    with open(path, "xb") as f:
        created.append(path)
        f.write(data)


def clean(made, created):
    """Remove the files pack() created, then the folders it made if they are
    empty. Nothing is removed through a folder that is no longer the real one.
    Returns how many could not be removed."""
    failures = 0
    for path in reversed(created):
        try:
            if path.parent.is_symlink() or resolved(path.parent) != path.parent:
                raise OSError(f"{path.parent} is no longer the folder it was written into")
            path.unlink(missing_ok=True)
        except (OSError, PackError) as e:
            failures += 1
            say(f"could not remove {path}: {e}")
    for path in made:
        try:
            if not path.exists() and not path.is_symlink():
                continue
            if path.is_symlink() or resolved(path) != path:
                raise OSError(f"{path} is no longer the folder this run made")
            path.rmdir()
        except (OSError, PackError) as e:
            failures += 1
            say(f"could not remove {path}: {e}")
    return failures


def write(dest, name, version, folder, manifest, files, raw, created):
    entries = {e["path"]: e for e in manifest["files"]}
    data = {}
    for rel in files:
        checkpoint()
        data[rel] = matches(folder, rel, entries[rel]) if rel in entries else (folder / rel).read_bytes()
    if data["HF_RELEASE.json"] != raw:
        raise PackError(f"{folder}: HF_RELEASE.json changed while packing")
    zname = f"{name}-{version}-{manifest['commit'][:7]}.zip"
    partial = dest / (zname + ".partial")
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            checkpoint()
            info = zipfile.ZipInfo(rel, date_time=DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            info.file_size = len(data[rel])  # as writestr() sets it, so the zip is the same
            view = memoryview(data[rel])
            with z.open(info, "w") as member:
                for at in range(0, len(view), CHUNK):
                    checkpoint()
                    member.write(view[at:at + CHUNK])
    zbytes = buffer.getvalue()
    zsha = sha(zbytes)
    checkpoint()
    if dest.is_symlink() or resolved(dest) != dest:
        raise PackError(f"{dest} changed while the zip was built")
    create(partial, zbytes, created)
    for copied in ("README.md", "HF_RELEASE.json"):
        checkpoint()
        create(dest / copied, data[copied], created)
    checkpoint()
    create(dest / "SHA256SUMS.txt", f"{zsha}  {zname}\n".encode("utf-8"), created)
    checkpoint()
    read_back(partial, dest, data, zsha)
    checkpoint()
    create(dest / zname, b"", created)  # claims the name, so the rename replaces only this run's file
    os.replace(partial, dest / zname)
    if sha((dest / zname).read_bytes()) != zsha:
        raise PackError(f"{zname}: changed after it was checked")
    checkpoint()
    return dest / zname, zsha, len(files)


def read_back(zpath, dest, data, zsha):
    """Open the written zip and check every member, the copies, SHA256SUMS.txt
    and the written bytes against the zip built in memory."""
    with zipfile.ZipFile(zpath) as z:
        if sorted(z.namelist()) != sorted(data):
            raise PackError(f"{zpath.name}: the zip's file list differs from the folder")
        for rel, expected in data.items():
            checkpoint()
            at = 0
            with z.open(rel) as member:
                while True:
                    piece = member.read(CHUNK)
                    if not piece:
                        break
                    checkpoint()
                    if piece != expected[at:at + len(piece)]:
                        raise PackError(f"{zpath.name}: {rel} differs from the folder")
                    at += len(piece)
            if at != len(expected):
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
        if sys.stderr is not None:
            try:
                print(f"usage: {USAGE}", file=sys.stderr)
            except (OSError, ValueError):
                pass
        return 2
    forget_signals()
    previous = {}  # the handlers to restore, once recording has started
    started = []

    def start_recording():
        if not started:
            started.append(True)
            previous.update(catch_signals())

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
            checkpoint()
            path, zsha, count = pack(argv[1], *parts, before_writing=start_recording)
            written.append(parts[0])
            try:
                print(f"{path}: {path.stat().st_size} bytes, {count} files, sha256 {zsha}")
            except (OSError, ValueError):
                pass
        checkpoint()
    except PackError as e:
        say(e)
        return 1
    except Stopped as e:
        if e.during and getattr(e, "left", 0):
            where = f"while writing {e.during}; some of its files could not be removed (see above)"
        elif e.during:
            where = f"while writing {e.during}; the files it had written were removed"
        else:
            where = "while no release was being written"
        kept = f"; kept: {', '.join(written)}" if written else ""
        say(f"stopped by signal {e.signum} {where}{kept}")
        return 128 + e.signum
    except KeyboardInterrupt:
        say("interrupted" + (f"; kept: {', '.join(written)}" if written else ""))
        raise
    finally:
        forget_signals()
        sigint = getattr(signal, "SIGINT", None)
        for signum in sorted(previous, key=lambda n: n == sigint):  # SIGINT last
            signal.signal(signum, previous[signum])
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
