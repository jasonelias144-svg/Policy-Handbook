"""The Drive packer must refuse a folder that differs from its manifest."""
import contextlib
import errno
import hashlib
import io
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path
from unittest import TestCase, main

import pack_hf_release as pack

# The child process for the signal tests: argv is TOOLS MODE OUT FOLDER.
# The packer catches no signal of its own, so each mode sends one at a set
# moment and the test looks at what is left.
CHILD = r"""
import builtins, os, signal, sys
sys.path.insert(0, sys.argv[1])
import pack_hf_release as pack

mode, out, folder = sys.argv[2:5]
me = os.getpid()
if mode.startswith("int-"):
    signal.signal(signal.SIGINT, signal.default_int_handler)  # live, even if the test runner ignores it
if mode in ("report-handlers", "block-in-check", "block-in-write") or mode.startswith("kill-"):
    for s in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(s, signal.SIG_DFL)  # as a shell starts it, even under nohup
real_read_back, real_pack, real_matches = pack.read_back, pack.pack, pack.matches

if mode.startswith("kill-in-read-back-"):  # SIGTERM, SIGHUP or SIGKILL once the zip is checked
    s = getattr(signal, mode.rsplit("-", 1)[1])
    def hook(*args):
        real_read_back(*args)
        os.kill(me, s)
    pack.read_back = hook
elif mode == "int-in-read-back":
    def hook(*args):
        real_read_back(*args)
        os.kill(me, signal.SIGINT)
    pack.read_back = hook
elif mode == "int-just-after-open":
    def opened(*args, **kwargs):
        f = builtins.open(*args, **kwargs)
        os.kill(me, signal.SIGINT)
        return f
    pack.open = opened
elif mode.startswith("int-after-mkdir-"):  # Ctrl-C as the Nth folder is made
    nth, made = int(mode.rsplit("-", 1)[1]), []
    real_mkdir = os.mkdir
    def mkdir(*args, **kwargs):
        real_mkdir(*args, **kwargs)
        made.append(1)
        if len(made) == nth:
            os.kill(me, signal.SIGINT)
    os.mkdir = mkdir
elif mode == "kill-in-check":
    reads = []
    def hook(*args):
        reads.append(1)
        if len(reads) == 1:
            os.kill(me, signal.SIGTERM)
        return real_matches(*args)
    pack.matches = hook
elif mode == "hup-ignored":
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    def hook(*args):
        real_read_back(*args)
        os.kill(me, signal.SIGHUP)
    pack.read_back = hook
elif mode == "block-in-check":
    import time
    def hook(*args):
        print("ready", flush=True)
        time.sleep(60)
        return real_matches(*args)
    pack.matches = hook
elif mode == "block-in-write":
    import time
    def hook(*args):
        print("ready", flush=True)
        time.sleep(60)
        return real_read_back(*args)
    pack.read_back = hook
elif mode == "report-handlers":
    real_check, real_write = pack.check, pack.write
    def kinds():
        def kind(s):
            h = signal.getsignal(s)
            return "inherited" if h == signal.SIG_DFL else repr(h)
        return " ".join(kind(s) for s in (signal.SIGTERM, signal.SIGHUP))
    def check_hook(*args):
        print("check", kinds(), flush=True)
        return real_check(*args)
    def write_hook(*args):
        print("write", kinds(), flush=True)
        return real_write(*args)
    pack.check, pack.write = check_hook, write_hook
elif mode == "kill-after-writing":
    def hook(*args, **kwargs):
        result = real_pack(*args, **kwargs)
        os.kill(me, signal.SIGTERM)
        return result
    pack.pack = hook
sys.exit(pack.main(["pack", out, "M:v1:" + folder]))
"""


def build(folder, files, name="M", commit="c0ffee1234"):
    folder.mkdir(parents=True)
    entries = []
    for path, data in sorted(files.items()):
        (folder / path).parent.mkdir(parents=True, exist_ok=True)
        (folder / path).write_bytes(data)
        entries.append({"path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    (folder / "HF_RELEASE.json").write_text(json.dumps({"name": name, "commit": commit, "files": entries}))


class Pack(TestCase):
    def test_zip_matches_and_repeats(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n", "a/b.py": b"x = 1\n"})
            z1, s1, n = pack.pack(t / "out1", "M", "v1", t / "M")
            z2, s2, _ = pack.pack(t / "out2", "M", "v1", t / "M")
            self.assertEqual(z1.name, "M-v1-c0ffee1.zip")
            self.assertEqual((n, s1), (3, s2))
            with zipfile.ZipFile(z1) as z:
                self.assertEqual(sorted(z.namelist()), ["HF_RELEASE.json", "README.md", "a/b.py"])
            self.assertIn(s1, (t / "out1" / "M" / "SHA256SUMS.txt").read_text())

    def test_refusals(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n", "a.py": b"x\n"})
            with self.assertRaisesRegex(pack.PackError, "manifest names"):
                pack.pack(t / "out", "Other", "v1", t / "M")
            (t / "M" / "a.py").write_bytes(b"edited\n")
            with self.assertRaisesRegex(pack.PackError, "does not match"):
                pack.pack(t / "out", "M", "v1", t / "M")
            (t / "M" / "a.py").write_bytes(b"x\n")
            (t / "M" / "trained.db").write_bytes(b"someone's own work")
            with self.assertRaisesRegex(pack.PackError, "extra"):
                pack.pack(t / "out", "M", "v1", t / "M")
            (t / "M" / "trained.db").unlink()
            (t / "M" / "a.py").unlink()
            with self.assertRaisesRegex(pack.PackError, "missing"):
                pack.pack(t / "out", "M", "v1", t / "M")
            self.assertFalse((t / "out").exists())
            with self.assertRaisesRegex(pack.PackError, "no readable"):
                pack.pack(t / "out", "M", "v1", t / "nowhere")

    def test_more_refusals(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n", "a.py": b"x\n"})
            pack.pack(t / "out", "M", "v1", t / "M")
            with self.assertRaisesRegex(pack.PackError, "already holds files"):
                pack.pack(t / "out", "M", "v2", t / "M")
            for bad in ("v1/../x", "", "v 1"):
                with self.assertRaisesRegex(pack.PackError, "plain name"):
                    pack.pack(t / "out2", "M", bad, t / "M")
            build(t / "N", {"a.py": b"x\n"}, name="N")
            with self.assertRaisesRegex(pack.PackError, "no README.md"):
                pack.pack(t / "out3", "N", "v1", t / "N")
            self.assertFalse((t / "out3").exists())
            build(t / "K", {"README.md": b"# card\n"}, name="K")
            m = json.loads((t / "K" / "HF_RELEASE.json").read_text())
            del m["files"][0]["sha256"]
            (t / "K" / "HF_RELEASE.json").write_text(json.dumps(m))
            with self.assertRaisesRegex(pack.PackError, "no readable"):
                pack.pack(t / "out4", "K", "v1", t / "K")
            build(t / "L", {"README.md": b"# card\n"}, name="L")
            (t / "L" / "link.py").symlink_to(t / "M" / "a.py")
            with self.assertRaisesRegex(pack.PackError, "symbolic link"):
                pack.pack(t / "out5", "L", "v1", t / "L")
            build(t / "E", {"README.md": b"# card\n"}, name="E")
            (t / "E" / "empty").mkdir()
            with self.assertRaisesRegex(pack.PackError, "empty folder"):
                pack.pack(t / "out6", "E", "v1", t / "E")

    def test_bad_spec(self):
        self.assertEqual(pack.main(["pack", "out", "M:v1"]), 1)
        self.assertEqual(pack.main(["pack", "out"]), 2)

    def test_bad_commit(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            for n, bad in enumerate(("ab/../../cd", "C0FFEE1", "c0ffee", "c0ffee1 ", 1234567)):
                build(t / f"M{n}", {"README.md": b"# card\n"}, commit=bad)
                with self.assertRaisesRegex(pack.PackError, "not a commit id"):
                    pack.pack(t / "out", "M", "v1", t / f"M{n}")
            self.assertFalse((t / "out").exists())

    def test_all_checked_before_any_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            good, missing = f"M:v1:{t / 'M'}", f"N:v1:{t / 'nowhere'}"
            self.assertEqual(pack.main(["pack", str(t / "out"), good, missing]), 1)
            self.assertFalse((t / "out").exists())
            self.assertEqual(pack.main(["pack", str(t / "out"), good, good]), 1)
            self.assertFalse((t / "out").exists())
            self.assertEqual(pack.main(["pack", str(t / "out"), good]), 0)
            self.assertEqual(len(list((t / "out" / "M").iterdir())), 4)

    def test_damaged_zip_is_refused_and_removed(self):
        real = pack.read_back

        def damage_at(offset):
            # 40: a member's name in its header; 60: its compressed bytes
            # (zlib fails); 200: later bytes (the CRC check fails).
            def damage_then_check(zpath, *rest):
                data = bytearray(zpath.read_bytes())
                data[offset] ^= 0xFF
                zpath.write_bytes(bytes(data))
                return real(zpath, *rest)
            damage_then_check.__name__ = f"damage at {offset}"
            return damage_then_check

        def directory(field, value):
            # Set a field of the first central-directory entry: the method
            # (offset 10) or the flags (offset 8), which zipfile refuses with
            # NotImplementedError or RuntimeError rather than BadZipFile.
            def change_then_check(zpath, *rest):
                data = bytearray(zpath.read_bytes())
                at = data.find(b"PK\x01\x02") + field
                data[at:at + 2] = value.to_bytes(2, "little")
                zpath.write_bytes(bytes(data))
                return real(zpath, *rest)
            change_then_check.__name__ = f"directory field {field} = {value}"
            return change_then_check

        def swap_manifest_then_check(zpath, *rest):
            with zipfile.ZipFile(zpath) as z:
                members = {n: z.read(n) for n in z.namelist()}
            members["HF_RELEASE.json"] = members["HF_RELEASE.json"].replace(b'"M"', b'"X"')
            with zipfile.ZipFile(zpath, "w") as z:
                for n, d in sorted(members.items()):
                    z.writestr(n, d)
            return real(zpath, *rest)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n" * 40, "a.py": b"x = 1\n" * 40})
            for broken in (damage_at(40), damage_at(60), damage_at(200), directory(10, 99),
                           directory(8, 0x01), directory(8, 0x20), swap_manifest_then_check):
                pack.read_back = broken
                try:
                    self.assertEqual(pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"]), 1)
                finally:
                    pack.read_back = real
                self.assertFalse((t / "deep").exists(), broken.__name__)

    def test_failed_read_back_removes_what_was_written(self):
        real = pack.read_back

        def fail(*args):
            real(*args)
            raise pack.PackError("read-back failed")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n", "a.py": b"x\n"})
            (t / "keep" / "M").mkdir(parents=True)
            pack.read_back = fail
            try:
                for out in (t / "out", t / "keep", t / "x1" / ".." / "dd" / "out"):
                    with self.assertRaisesRegex(pack.PackError, "read-back failed"):
                        pack.pack(out, "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertFalse((t / "out").exists())
            self.assertEqual(list((t / "keep" / "M").iterdir()), [])
            self.assertEqual(sorted(p.name for p in (t / "keep").iterdir()), ["M"])
            self.assertFalse((t / "x1").exists() or (t / "dd").exists())

    def test_an_interrupt_is_cleaned_up_and_passed_on(self):
        real = pack.read_back

        def interrupt(*args):
            raise KeyboardInterrupt

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            pack.read_back = interrupt
            try:
                with self.assertRaises(KeyboardInterrupt):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertFalse((t / "out").exists())

    def test_copies_come_from_the_zipped_bytes(self):
        real = pack.read_back

        def edit_card_then_check(zpath, dest, *rest):
            (folder / "README.md").write_bytes(b"# a different card\n")
            return real(zpath, dest, *rest)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            folder = t / "M"
            build(folder, {"README.md": b"# card\n"})
            pack.read_back = edit_card_then_check
            try:
                zpath, _, _ = pack.pack(t / "out", "M", "v1", folder)
            finally:
                pack.read_back = real
            with zipfile.ZipFile(zpath) as z:
                self.assertEqual(z.read("README.md"), b"# card\n")
            self.assertEqual((t / "out" / "M" / "README.md").read_bytes(), b"# card\n")
            self.assertEqual(sorted(p.name for p in (t / "out" / "M").iterdir()),
                             ["HF_RELEASE.json", "M-v1-c0ffee1.zip", "README.md", "SHA256SUMS.txt"])

    def test_more_paths_refused_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "U", {"README.md": b"# card\n", "\udcff.py": b"x\n"}, name="U")
            with self.assertRaisesRegex(pack.PackError, "not a valid UTF-8 path"):
                pack.pack(t / "out", "U", "v1", t / "U")
            self.assertFalse((t / "out").exists())
            build(t / "M", {"README.md": b"# card\n"})
            (t / "file").mkdir()
            (t / "file" / "M").write_bytes(b"not a folder")
            with self.assertRaisesRegex(pack.PackError, "is a file, not a folder"):
                pack.pack(t / "file", "M", "v1", t / "M")

    def test_manifest_paths_listed_once_as_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            good = json.loads((t / "M" / "HF_RELEASE.json").read_text())
            wrong = {"path": "README.md", "bytes": 999, "sha256": "0" * 64}
            for files, message in (([wrong] + good["files"], "more than once"),
                                   (good["files"] + [wrong], "more than once"),
                                   (good["files"] + [{"path": 7, "bytes": 1, "sha256": "0" * 64}], "text paths")):
                m = dict(good, files=files)
                (t / "M" / "HF_RELEASE.json").write_text(json.dumps(m))
                with self.assertRaisesRegex(pack.PackError, message):
                    pack.pack(t / "out", "M", "v1", t / "M")
            self.assertFalse((t / "out").exists())

    def test_out_inside_the_folder_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            with self.assertRaisesRegex(pack.PackError, "inside"):
                pack.pack(t / "M" / "out", "M", "v1", t / "M")
            self.assertFalse((t / "M" / "out").exists())

    def test_checksum_file_is_read_back(self):
        real = pack.read_back

        def damage_sums_then_check(zpath, dest, *rest):
            (dest / "SHA256SUMS.txt").write_text("0" * 64 + "  x.zip\n")
            return real(zpath, dest, *rest)

        def unexpected(*args):
            raise NotImplementedError("compression type 99")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            for hook in (damage_sums_then_check, unexpected):
                pack.read_back = hook
                try:
                    self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 1)
                finally:
                    pack.read_back = real
                self.assertFalse((t / "out").exists(), hook.__name__)

    def test_repeated_keys_and_malformed_entries_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n", "private.py": b"x\n"})
            good = json.loads((t / "M" / "HF_RELEASE.json").read_text())
            entry = json.dumps(good["files"][0])
            both = json.dumps(good["files"])
            card = next(e for e in good["files"] if e["path"] == "README.md")
            texts = [
                # A repeated "files" key, the shorter list first.
                '{"name": "M", "commit": "c0ffee1234", "files": [%s], "files": %s}' % (json.dumps(card), both),
                # A repeated key inside an entry.
                '{"name": "M", "commit": "c0ffee1234", "files": [%s]}'
                % both[1:-1].replace('"bytes": %d' % card["bytes"], '"bytes": 999, "bytes": %d' % card["bytes"], 1),
                # A repeated name.
                '{"name": "X", "name": "M", "commit": "c0ffee1234", "files": %s}' % both,
            ]
            for size in ("7.0", "true", "1e400", "Infinity", "-1"):
                texts.append(json.dumps(good).replace('"bytes": %d' % card["bytes"], '"bytes": ' + size, 1))
            texts.append(json.dumps(good).replace(card["sha256"], card["sha256"].upper(), 1))
            texts.append(json.dumps(good).replace(card["sha256"], card["sha256"][:63], 1))
            for text in texts:
                (t / "M" / "HF_RELEASE.json").write_text(text)
                with self.assertRaisesRegex(pack.PackError, "no readable HF_RELEASE.json", msg=text[:80]):
                    pack.pack(t / "out", "M", "v1", t / "M")
            self.assertFalse((t / "out").exists())

    def test_out_linked_into_the_folder_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "link").symlink_to(t / "M")
            with self.assertRaisesRegex(pack.PackError, "inside"):
                pack.pack(t / "link", "M", "v1", t / "M")
            self.assertEqual(sorted(p.name for p in (t / "M").iterdir()), ["HF_RELEASE.json", "README.md"])

    def test_checksum_file_must_match_byte_for_byte(self):
        real = pack.read_back

        def carriage_return_then_check(zpath, dest, *rest):
            sums = dest / "SHA256SUMS.txt"
            sums.write_bytes(sums.read_bytes().replace(b"\n", b"\r"))
            return real(zpath, dest, *rest)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            pack.read_back = carriage_return_then_check
            try:
                self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 1)
            finally:
                pack.read_back = real
            self.assertFalse((t / "out").exists())

    def test_nan_and_infinity_are_refused_anywhere(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            good = (t / "M" / "HF_RELEASE.json").read_text()
            for constant in ("NaN", "Infinity", "-Infinity"):
                (t / "M" / "HF_RELEASE.json").write_text(good[:-1] + ', "extra": %s}' % constant)
                with self.assertRaisesRegex(pack.PackError, "no readable HF_RELEASE.json", msg=constant):
                    pack.pack(t / "out", "M", "v1", t / "M")
            self.assertFalse((t / "out").exists())

    def test_paths_that_differ_only_in_case_or_unicode_form_are_refused(self):
        for files in ({"a.py": b"1\n", "A.py": b"2\n"},
                      {"\u00e9.py": b"1\n", "e\u0301.py": b"2\n"},
                      {"hf_release.json": b"{}\n"}):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n", **files})
                with self.assertRaisesRegex(pack.PackError, "differ only in letter case or Unicode form"):
                    pack.pack(t / "out", "M", "v1", t / "M")
                self.assertFalse((t / "out").exists())

    def test_a_linked_destination_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "elsewhere").mkdir()
            (t / "out").mkdir()
            (t / "out" / "M").symlink_to(t / "elsewhere")
            with self.assertRaisesRegex(pack.PackError, "symbolic link"):
                pack.pack(t / "out", "M", "v1", t / "M")
            self.assertEqual(list((t / "elsewhere").iterdir()), [])

    def test_a_destination_swapped_after_the_check_is_refused(self):
        real = pack.check

        def check_then_swap(out, name, *rest):
            result = real(out, name, *rest)
            (Path(out) / name).symlink_to(elsewhere)
            return result

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            elsewhere = t / "elsewhere"
            elsewhere.mkdir()
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out").mkdir()
            pack.check = check_then_swap
            try:
                with self.assertRaisesRegex(pack.PackError, "changed after it was checked"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.check = real
            self.assertEqual(list(elsewhere.iterdir()), [])

    def test_a_link_loop_is_an_error_not_a_traceback(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "a").symlink_to(t / "b")
            (t / "b").symlink_to(t / "a")
            self.assertEqual(pack.main(["pack", str(t / "a"), f"M:v1:{t / 'M'}"]), 1)
            self.assertEqual(pack.main(["pack", str(t / "a" / "x"), f"M:v1:{t / 'M'}"]), 1)

    def test_out_is_resolved_before_dot_dot(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "deep" / "real").mkdir(parents=True)
            (t / "link").symlink_to(t / "deep" / "real")
            zpath, _, _ = pack.pack(t / "link" / ".." / "out", "M", "v1", t / "M")
            self.assertEqual(zpath.parent, (t / "deep" / "out" / "M").resolve())
            self.assertFalse((t / "out").exists())

    def child_args(self, mode, t, files=None):
        child = t / "child.py"
        child.write_text(CHILD)
        build(t / "M", files or {"README.md": b"# card\n", "a.py": b"x = 1\n"})
        return [sys.executable, "-I", "-B", str(child), str(Path(pack.__file__).parent),
                mode, str(t / "deep" / "out"), str(t / "M")]

    def run_child(self, mode, t, files=None):
        """Run the packer's main() in a child Python, with one hook set by mode,
        so that the signal it sends itself can't end the test run."""
        return subprocess.run(self.child_args(mode, t, files), capture_output=True, text=True, timeout=60)

    def private_folders(self, out):
        return sorted(out.glob(".M.partial-*")) if out.is_dir() else []

    def new_folder_mode(self, parent):
        """The mode, setgid bit included, that a new folder gets in parent."""
        fresh = parent / "fresh-folder-for-its-mode"
        fresh.mkdir()
        try:
            return fresh.stat().st_mode & 0o7777
        finally:
            fresh.rmdir()

    def odd_mode(self, parent):
        """A folder mode that differs from the one a new folder gets in parent,
        under any umask."""
        return 0o700 if self.new_folder_mode(parent) & 0o777 != 0o700 else 0o750

    def test_a_killed_run_leaves_no_release(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        for name in ("SIGTERM", "SIGHUP", "SIGKILL"):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                r = self.run_child("kill-in-read-back-" + name, t)
                out = t / "deep" / "out"
                self.assertEqual(r.returncode, -getattr(signal, name), (name, r.stderr))
                self.assertFalse((out / "M").exists(), name)
                # What is left is the private folder, made as a new folder there would be.
                left = self.private_folders(out)
                self.assertEqual(len(left), 1, name)
                self.assertEqual(left[0].stat().st_mode & 0o7777, self.new_folder_mode(out), name)
                self.assertEqual(sorted(p.name for p in left[0].iterdir()),
                                 ["HF_RELEASE.json", "M-v1-c0ffee1.zip", "README.md", "SHA256SUMS.txt"], name)
                # The next run says it is there, leaves it, and writes the release.
                err = io.StringIO()
                with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(pack.main(["pack", str(out), f"M:v1:{t / 'M'}"]), 0)
                self.assertIn(f"{left[0].name} left by a run that was stopped", err.getvalue())
                self.assertEqual(self.private_folders(out), left, name)
                self.assertTrue((out / "M" / "M-v1-c0ffee1.zip").is_file(), name)

    def test_a_signal_before_writing_leaves_nothing(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("kill-in-check", t)
            self.assertEqual(r.returncode, -signal.SIGTERM, r.stderr)
            self.assertFalse((t / "deep").exists())

    def test_an_interrupt_is_cleaned_up_and_passed_on_in_a_real_run(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        for mode in ("int-in-read-back", "int-just-after-open"):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                r = self.run_child(mode, t)
                self.assertNotEqual(r.returncode, 0, mode)
                self.assertIn("KeyboardInterrupt", r.stderr, mode)
                self.assertFalse((t / "deep").exists(), mode)

    def test_a_signal_after_the_last_release_keeps_it(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("kill-after-writing", t)
            self.assertEqual(r.returncode, -signal.SIGTERM, r.stderr)
            out = t / "deep" / "out"
            self.assertEqual(sorted(p.name for p in (out / "M").iterdir()),
                             ["HF_RELEASE.json", "M-v1-c0ffee1.zip", "README.md", "SHA256SUMS.txt"])
            self.assertEqual(self.private_folders(out), [])

    def test_signals_keep_their_inherited_action_throughout(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("report-handlers", t)
            self.assertEqual(r.returncode, 0, r.stderr)
            phases = [line for line in r.stdout.splitlines() if line.startswith(("check ", "write "))]
            self.assertEqual(phases, ["check inherited inherited"] * 2 + ["write inherited inherited"])

    def test_one_sigterm_ends_a_step_that_blocks(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        for mode in ("block-in-check", "block-in-write"):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                p = subprocess.Popen(self.child_args(mode, t), stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE, text=True)
                try:
                    self.assertEqual(p.stdout.readline().strip(), "ready", mode)
                    p.send_signal(signal.SIGTERM)
                    self.assertEqual(p.wait(timeout=20), -signal.SIGTERM, mode)
                finally:
                    if p.poll() is None:
                        p.kill()
                    p.communicate()
                self.assertFalse((t / "deep" / "out" / "M").exists(), mode)

    def test_a_file_put_in_the_destination_is_never_overwritten_or_removed(self):
        real = pack.read_back

        def someone_writes_into_the_destination(zpath, private, *rest):
            (t / "out" / "M").mkdir()
            (t / "out" / "M" / "README.md").write_bytes(b"not the packer's card")
            return real(zpath, private, *rest)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            pack.read_back = someone_writes_into_the_destination
            try:
                with self.assertRaisesRegex(pack.PackError, "changed after it was checked"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertEqual([p.name for p in (t / "out" / "M").iterdir()], ["README.md"])
            self.assertEqual((t / "out" / "M" / "README.md").read_bytes(), b"not the packer's card")
            self.assertEqual(self.private_folders(t / "out"), [])

    def test_a_new_destination_gets_the_mode_a_new_folder_gets(self):
        for umask in (0o022, 0o027, 0o077, 0o002, 0o000):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                (t / "out").mkdir()
                old = os.umask(umask)
                try:
                    usual = self.new_folder_mode(t / "out")
                    zpath, _, _ = pack.pack(t / "out", "M", "v1", t / "M")
                finally:
                    os.umask(old)
                self.assertTrue(zpath.is_file())
                self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, usual, oct(umask))
                self.assertEqual(self.private_folders(t / "out"), [])

    def test_cleanup_failures_are_reported(self):
        real_read_back, real_rmtree = pack.read_back, pack.shutil.rmtree

        def fail(*args):
            real_read_back(*args)
            raise OSError("disk gone")

        def rmtree(path, *args, **kwargs):
            raise OSError("read-only")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out").mkdir()  # so the run makes no folder: only the private folder counts
            err = io.StringIO()
            pack.read_back, pack.shutil.rmtree = fail, rmtree
            try:
                with contextlib.redirect_stderr(err):
                    result = pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"])
            finally:
                pack.read_back, pack.shutil.rmtree = real_read_back, real_rmtree
            self.assertEqual(result, 1)
            self.assertIn("could not remove", err.getvalue())
            self.assertIn("some files could not be removed", err.getvalue())
            self.assertEqual(len(self.private_folders(t / "out")), 1)
            self.assertFalse((t / "out" / "M").exists())

    def test_out_swapped_for_a_link_after_the_check_is_refused(self):
        real = pack.check

        def check_then_swap_out(out, *rest):
            result = real(out, *rest)
            (t / "out").rename(t / "out-moved")
            (t / "out").symlink_to(elsewhere)
            return result

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            elsewhere = t / "elsewhere"
            elsewhere.mkdir()
            (t / "out").mkdir()
            build(t / "M", {"README.md": b"# card\n"})
            pack.check = check_then_swap_out
            try:
                with self.assertRaisesRegex(pack.PackError, "changed after it was checked"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.check = real
            self.assertEqual(list(elsewhere.iterdir()), [])
            self.assertEqual(list((t / "out-moved").iterdir()), [])

    def test_an_interrupt_as_a_folder_is_made_is_cleaned_up(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        # The 1st and 2nd folders made are deep/ and deep/out/; the 3rd is the private folder.
        for n in (1, 2, 3):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                r = self.run_child(f"int-after-mkdir-{n}", t)
                self.assertIn("KeyboardInterrupt", r.stderr, n)
                self.assertFalse((t / "deep").exists(), n)

    def test_an_interrupt_in_the_zip_build_is_passed_on(self):
        real = zipfile.ZipFile.open

        def open_then_interrupt(self, name, mode="r", *args, **kwargs):
            handle = real(self, name, mode, *args, **kwargs)
            if mode == "w":
                raise KeyboardInterrupt  # the member stays open, as when Ctrl-C lands there
            return handle

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            zipfile.ZipFile.open = open_then_interrupt
            try:
                with self.assertRaises(KeyboardInterrupt):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                zipfile.ZipFile.open = real
            self.assertFalse((t / "out").exists())

    def test_a_cleanup_that_cannot_look_is_reported_not_a_traceback(self):
        real_read_back, real_exists = pack.read_back, Path.exists

        def exists(path, *args, **kwargs):
            if cleaning and (path.name.startswith(".M.partial-") if target == "private" else path.name == "out"):
                raise OSError(errno.EIO, "Input/output error", str(path))
            return real_exists(path, *args, **kwargs)

        for target in ("private", "made"):  # the first look of each of the cleanup's two loops
            cleaning = False
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                err = io.StringIO()

                def failing_read_back(*args):
                    nonlocal cleaning
                    real_read_back(*args)
                    cleaning = True
                    raise OSError("disk gone")

                pack.read_back, Path.exists = failing_read_back, exists
                try:
                    with contextlib.redirect_stderr(err):
                        result = pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"])
                finally:
                    pack.read_back, Path.exists = real_read_back, real_exists
                self.assertEqual(result, 1, target)
                self.assertIn("could not remove", err.getvalue(), target)
                self.assertIn("Input/output error", err.getvalue(), target)
                self.assertIn("some files could not be removed", err.getvalue(), target)

    def test_a_default_access_list_on_out_is_honoured_as_for_a_new_folder(self):
        if not sys.platform.startswith("linux") or not hasattr(os, "setxattr"):
            self.skipTest("Linux access lists only")
        import struct
        # system.posix_acl_default for u::rwx,g::rwx,o::r-x (version 2; tag, perm, id per entry)
        acl = struct.pack("<I", 2) + b"".join(struct.pack("<HHI", tag, perm, 0xFFFFFFFF)
                                              for tag, perm in ((0x01, 7), (0x04, 7), (0x20, 5)))
        for umask in (0o022, 0o077):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                (t / "out").mkdir()
                try:
                    os.setxattr(t / "out", "system.posix_acl_default", acl)
                except OSError:
                    self.skipTest("this file system keeps no access lists")
                old = os.umask(umask)
                try:
                    usual = self.new_folder_mode(t / "out")
                    pack.pack(t / "out", "M", "v1", t / "M")
                finally:
                    os.umask(old)
                self.assertEqual(usual & 0o070, 0o070, oct(umask))  # the access list, not the umask, set the group's access
                self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, usual, oct(umask))

    def test_an_empty_destinations_mode_is_set_only_if_it_differs_and_checked(self):
        real = pack.os.chmod
        calls = []

        def chmod_that_drops_setgid(path, mode, *args, **kwargs):
            calls.append(mode)
            return real(path, mode & ~0o2000, *args, **kwargs)  # as a system does for a non-member

        for odd in (False, True):  # False: the mode a new folder gets, so nothing to set
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                (t / "out").mkdir()
                usual = self.new_folder_mode(t / "out")
                (t / "out" / "M").mkdir()
                dest_mode = self.odd_mode(t / "out") if odd else None
                want = usual if dest_mode is None else dest_mode | 0o2000
                os.chmod(t / "out" / "M", want)
                if (t / "out" / "M").stat().st_mode & 0o7777 != want:
                    self.skipTest("this file system does not keep the setgid bit")
                calls.clear()
                err = io.StringIO()
                pack.os.chmod = chmod_that_drops_setgid
                try:
                    with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                        self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 0)
                finally:
                    pack.os.chmod = real
                if dest_mode is None:
                    self.assertEqual(calls, [])
                    self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, usual)
                    self.assertNotIn("can't be given to the release", err.getvalue())
                else:
                    self.assertEqual(calls, [want])
                    self.assertIn("can't be given to the release", err.getvalue())  # the dropped bit is noticed and said
                    self.assertIn(f"the system set {oct(dest_mode)}, not {oct(want)}", err.getvalue())
                    self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, dest_mode)

    def test_a_refused_mode_change_still_writes_the_release(self):
        real = pack.os.chmod

        def refuse(*args, **kwargs):
            raise PermissionError(errno.EPERM, "Operation not permitted")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out" / "M").mkdir(parents=True)
            usual = self.new_folder_mode(t / "out")
            os.chmod(t / "out" / "M", self.odd_mode(t / "out"))  # an empty destination: the only case with a mode to set
            err = io.StringIO()
            pack.os.chmod = refuse
            try:
                with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 0)
            finally:
                pack.os.chmod = real
            self.assertTrue((t / "out" / "M" / "M-v1-c0ffee1.zip").is_file())
            self.assertIn("can't be given to the release", err.getvalue())
            self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, usual)

    def test_the_release_keeps_the_mode_of_an_empty_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out" / "M").mkdir(parents=True)
            odd = self.odd_mode(t / "out")
            os.chmod(t / "out" / "M", odd)
            pack.pack(t / "out", "M", "v1", t / "M")
            self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, odd)

    def test_an_empty_destination_that_differs_only_in_a_special_bit_gives_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out" / "M").mkdir(parents=True)
            want = self.new_folder_mode(t / "out") | 0o1000  # the sticky bit alone
            os.chmod(t / "out" / "M", want)
            if (t / "out" / "M").stat().st_mode & 0o7777 != want:
                self.skipTest("this file system does not keep the sticky bit on a folder")
            with contextlib.redirect_stdout(io.StringIO()):
                pack.pack(t / "out", "M", "v1", t / "M")
            self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, want)

    def test_a_setgid_out_is_inherited_as_a_new_folder_would(self):
        if not sys.platform.startswith("linux"):
            self.skipTest("Linux setgid folders only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out").mkdir()
            os.chmod(t / "out", 0o2775)
            (t / "out" / "fresh").mkdir()
            usual = (t / "out" / "fresh").stat().st_mode & 0o7777
            (t / "out" / "fresh").rmdir()
            if not usual & 0o2000:
                self.skipTest("this file system does not pass on setgid")
            pack.pack(t / "out", "M", "v1", t / "M")
            self.assertEqual((t / "out" / "M").stat().st_mode & 0o7777, usual)

    def test_a_note_on_a_closed_stderr_does_not_stop_the_run(self):
        if os.name != "posix":
            self.skipTest("POSIX pipes only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out" / ".M.partial-left0000").mkdir(parents=True)  # so the run has a note to print
            r, w = os.pipe()
            os.close(r)
            try:
                p = subprocess.run([sys.executable, "-I", "-B", pack.__file__, str(t / "out"), f"M:v1:{t / 'M'}"],
                                   stdout=subprocess.DEVNULL, stderr=w, timeout=60)
            finally:
                os.close(w)
            self.assertEqual(p.returncode, 0)
            self.assertTrue((t / "out" / "M" / "M-v1-c0ffee1.zip").is_file())

    def test_an_interrupt_names_the_releases_kept(self):
        real = pack.read_back

        def interrupt_the_second(zpath, *rest):
            real(zpath, *rest)
            if zpath.name.startswith("N-"):
                raise KeyboardInterrupt

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            build(t / "N", {"README.md": b"# card\n"}, name="N")
            err = io.StringIO()
            pack.read_back = interrupt_the_second
            try:
                with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                    with self.assertRaises(KeyboardInterrupt):
                        pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}", f"N:v1:{t / 'N'}"])
            finally:
                pack.read_back = real
            self.assertIn("interrupted; kept: M", err.getvalue())
            self.assertNotIn("could not remove", err.getvalue())  # OUT holds M now: not this run's to remove
            self.assertTrue((t / "out" / "M" / "M-v1-c0ffee1.zip").is_file())
            self.assertFalse((t / "out" / "N").exists())
            self.assertEqual(sorted(p.name for p in (t / "out").iterdir()), ["M"])

    def test_a_folder_it_made_that_now_holds_another_file_is_left_quietly(self):
        real = pack.read_back

        def someone_adds_a_file_to_out_then_fail(zpath, *rest):
            (t / "out" / "notes.txt").write_text("not the packer's")
            raise pack.PackError("read-back failed")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            err = io.StringIO()
            pack.read_back = someone_adds_a_file_to_out_then_fail
            try:
                with contextlib.redirect_stderr(err):
                    self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 1)
            finally:
                pack.read_back = real
            self.assertEqual(sorted(p.name for p in (t / "out").iterdir()), ["notes.txt"])
            self.assertNotIn("could not remove", err.getvalue())

    def test_create_never_replaces_a_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x"
            path.write_bytes(b"someone's own")
            with self.assertRaises(FileExistsError):
                pack.create(path, b"the packer's")
            self.assertEqual(path.read_bytes(), b"someone's own")

    def test_a_fifo_manifest_is_refused_without_reading_it(self):
        if not hasattr(os, "mkfifo"):
            self.skipTest("no FIFOs here")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            (t / "M").mkdir()
            os.mkfifo(t / "M" / "HF_RELEASE.json")
            r = subprocess.run([sys.executable, "-I", "-B", pack.__file__, str(t / "out"), f"M:v1:{t / 'M'}"],
                               capture_output=True, text=True, timeout=20)
            self.assertEqual(r.returncode, 1)
            self.assertIn("HF_RELEASE.json is not a regular file", r.stderr)
            self.assertFalse((t / "out").exists())

    def test_cleanup_removes_no_folder_through_a_swapped_parent(self):
        real = pack.read_back

        def swap_a_parent_then_fail(zpath, dest, *rest):
            (t / "a").rename(t / "a-moved")
            (t / "a").symlink_to(t / "victim")
            raise pack.PackError("read-back failed")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "victim" / "b").mkdir(parents=True)  # empty: rmdir would remove it, through the link
            pack.read_back = swap_a_parent_then_fail
            try:
                with self.assertRaisesRegex(pack.PackError, "read-back failed"):
                    pack.pack(t / "a" / "b", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertTrue((t / "victim" / "b").is_dir())

    def test_cleanup_removes_no_file_through_a_swapped_folder(self):
        real = pack.read_back

        def swap_the_destination_then_fail(zpath, dest, *rest):
            dest.rename(t / "moved")
            dest.symlink_to(t / "victim")
            raise pack.PackError("read-back failed")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "victim").mkdir()
            (t / "victim" / "README.md").write_bytes(b"someone's own card")
            pack.read_back = swap_the_destination_then_fail
            try:
                with self.assertRaisesRegex(pack.PackError, "read-back failed"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertEqual((t / "victim" / "README.md").read_bytes(), b"someone's own card")
            self.assertEqual(sorted(p.name for p in (t / "victim").iterdir()), ["README.md"])

    def test_names_that_differ_only_in_case_are_refused_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            build(t / "m", {"README.md": b"# card\n"}, name="m")
            self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}", f"m:v1:{t / 'm'}"]), 1)
            self.assertFalse((t / "out").exists())

    def test_an_ignored_hangup_stays_ignored(self):
        if not hasattr(signal, "SIGHUP"):
            self.skipTest("no SIGHUP here")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("hup-ignored", t)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((t / "deep" / "out" / "M" / "M-v1-c0ffee1.zip").is_file())

    def test_a_closed_output_does_not_change_the_exit_code(self):
        if os.name != "posix":
            self.skipTest("POSIX pipes only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "bad").mkdir()
            for args, code in (([str(t / "out"), f"M:v1:{t / 'M'}"], 0),
                               ([str(t / "out"), f"B:v1:{t / 'bad'}"], 1), ([], 2)):
                r, w = os.pipe()
                os.close(r)  # nobody reads, so every write fails
                try:
                    p = subprocess.run([sys.executable, "-I", "-B", pack.__file__, *args],
                                       stdout=w, stderr=w, timeout=60)
                finally:
                    os.close(w)
                self.assertEqual(p.returncode, code, args)
            self.assertTrue((t / "out" / "M" / "M-v1-c0ffee1.zip").is_file())
            # With stderr closed (2>&-), messages are dropped, not sent to stdout.
            for args, code in (([str(t / "out2"), f"B:v1:{t / 'bad'}"], 1), ([], 2)):
                p = subprocess.run([sys.executable, "-I", "-B", pack.__file__, *args], stdout=subprocess.PIPE,
                                   text=True, timeout=60, preexec_fn=lambda: os.close(2))
                self.assertEqual((p.returncode, p.stdout), (code, ""), args)

    def test_one_sigterm_ends_a_read_stuck_in_the_system(self):
        # A FUSE folder whose daemon never answers stands in for a stalled
        # network folder: the read waits inside the system, where only a signal
        # left at its default action can end it. Needs root and /dev/fuse.
        if not sys.platform.startswith("linux") or os.geteuid() != 0 or not os.path.exists("/dev/fuse"):
            self.skipTest("needs Linux, root and /dev/fuse")
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            mnt = t / "mnt"
            mnt.mkdir()
            fd = os.open("/dev/fuse", os.O_RDWR)
            opts = f"fd={fd},rootmode=40000,user_id=0,group_id=0".encode()
            if libc.mount(b"stalled", str(mnt).encode(), b"fuse", 0, opts) != 0:
                os.close(fd)
                self.skipTest("FUSE mount refused: " + os.strerror(ctypes.get_errno()))
            p = None
            try:
                p = subprocess.Popen([sys.executable, "-I", "-B", pack.__file__, str(t / "out"), f"M:v1:{mnt / 'M'}"],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                time.sleep(1.5)
                self.assertIsNone(p.poll())
                state = Path(f"/proc/{p.pid}/stat").read_text().rsplit(")", 1)[1].split()[0]
                self.assertEqual(state, "D", "the packer should be waiting inside the system")
                p.send_signal(signal.SIGTERM)
                self.assertEqual(p.wait(timeout=10), -signal.SIGTERM)
            finally:
                if p is not None and p.poll() is None:
                    p.kill()
                os.close(fd)  # aborts the connection, so nothing stays blocked
                libc.umount2(str(mnt).encode(), 2)  # MNT_DETACH
                if p is not None:
                    try:
                        p.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        pass
            self.assertFalse((t / "out").exists())

    def test_main_leaves_the_signal_handlers_alone(self):
        signals = [getattr(signal, n) for n in ("SIGINT", "SIGTERM", "SIGHUP") if hasattr(signal, n)]
        real = signal.signal
        calls = []

        def spy(*args):
            calls.append(args)
            return real(*args)

        before = {s: signal.getsignal(s) for s in signals}
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            signal.signal = spy
            try:
                self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 0)
            finally:
                signal.signal = real
        self.assertEqual(calls, [])
        self.assertEqual({s: signal.getsignal(s) for s in signals}, before)

    def test_infinite_numbers_and_folded_folders_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            good = (t / "M" / "HF_RELEASE.json").read_text()
            for number in ("1e400", "-1e999"):
                (t / "M" / "HF_RELEASE.json").write_text(good[:-1] + ', "extra": {"x": [%s]}}' % number)
                with self.assertRaisesRegex(pack.PackError, "no readable HF_RELEASE.json", msg=number):
                    pack.pack(t / "out", "M", "v1", t / "M")
        for files in ({"\u015b.py": b"1\n", "\u017f\u0301.py": b"2\n"},
                      {"a": b"1\n", "A/b.py": b"2\n"},
                      {"x/1.py": b"1\n", "X/2.py": b"2\n"}):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n", **files})
                with self.assertRaisesRegex(pack.PackError, "differ only in letter case or Unicode form"):
                    pack.pack(t / "out", "M", "v1", t / "M")
                self.assertFalse((t / "out").exists())

    def test_cleanup_removes_nothing_through_an_out_swapped_for_a_link(self):
        real = pack.read_back

        def swap_out_then_fail(zpath, tmp, *rest):
            (t / "out").rename(t / "out-moved")
            (t / "victim" / tmp.name).mkdir(parents=True)  # what rmtree would reach through the link
            (t / "victim" / tmp.name / "README.md").write_bytes(b"someone's own card")
            (t / "out").symlink_to(t / "victim")
            raise pack.PackError("read-back failed")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out").mkdir()
            err = io.StringIO()
            pack.read_back = swap_out_then_fail
            try:
                with contextlib.redirect_stderr(err), self.assertRaisesRegex(pack.PackError, "read-back failed"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            left = [p for p in (t / "victim").iterdir()]
            self.assertEqual(len(left), 1)
            self.assertEqual((left[0] / "README.md").read_bytes(), b"someone's own card")
            self.assertIn("is no longer the folder this run made", err.getvalue())

    def test_an_interrupt_during_the_cleanup_of_a_failure_is_held_until_it_is_done(self):
        real_read_back, real_rmtree = pack.read_back, pack.shutil.rmtree
        calls = []

        def interrupted_once(path, *args, **kwargs):
            calls.append(path)
            if len(calls) == 1:
                raise KeyboardInterrupt  # as a Ctrl-C landing in a slow rmtree
            return real_rmtree(path, *args, **kwargs)

        for failure, said in ((pack.PackError("read-back failed"), "read-back failed"),
                              (OSError(errno.EIO, "Input/output error"), "OSError: [Errno 5] Input/output error")):
            def fail(*args):
                real_read_back(*args)
                raise failure

            calls.clear()
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                err = io.StringIO()
                pack.read_back, pack.shutil.rmtree = fail, interrupted_once
                try:
                    with contextlib.redirect_stderr(err), self.assertRaises(KeyboardInterrupt):
                        pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"])
                finally:
                    pack.read_back, pack.shutil.rmtree = real_read_back, real_rmtree
                self.assertEqual(len(calls), 2, said)  # the step it stopped was tried again
                self.assertFalse((t / "deep").exists(), said)
                self.assertIn(said, err.getvalue())  # the failure is still said
                self.assertIn("interrupted", err.getvalue())

    def test_a_second_interrupt_during_the_cleanup_stops_it(self):
        real_read_back, real_rmtree = pack.read_back, pack.shutil.rmtree

        def fail(*args):
            real_read_back(*args)
            raise pack.PackError("read-back failed")

        def always_interrupted(path, *args, **kwargs):
            raise KeyboardInterrupt

        real_remove_made, later_steps = pack.remove_made, []

        def remove_made(path):
            later_steps.append(path)
            return real_remove_made(path)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            pack.read_back, pack.shutil.rmtree, pack.remove_made = fail, always_interrupted, remove_made
            try:
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(KeyboardInterrupt):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back, pack.shutil.rmtree, pack.remove_made = real_read_back, real_rmtree, real_remove_made
            self.assertEqual(later_steps, [])  # the cleanup stopped at the second interrupt
            self.assertEqual(len(self.private_folders(t / "out")), 1)  # left, as after a SIGTERM
            self.assertFalse((t / "out" / "M").exists())

    def test_an_interrupt_as_rmtree_closes_a_folder_is_held_not_lost(self):
        real_read_back, real_rmtree, real_close = pack.read_back, pack.shutil.rmtree, os.close
        sent = []

        def fail(*args):
            real_read_back(*args)
            raise pack.PackError("read-back failed")

        def close_then_interrupted(fd):
            real_close(fd)
            if not sent:
                sent.append(fd)
                raise KeyboardInterrupt  # as Python takes a Ctrl-C when close returns; 3.11 and 3.12's rmtree then fail with EBADF

        def rmtree(path, *args, **kwargs):
            os.close = close_then_interrupted
            try:
                return real_rmtree(path, *args, **kwargs)
            finally:
                os.close = real_close

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            err = io.StringIO()
            pack.read_back, pack.shutil.rmtree = fail, rmtree
            try:
                with contextlib.redirect_stderr(err), self.assertRaises(KeyboardInterrupt):
                    pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"])
            finally:
                pack.read_back, pack.shutil.rmtree, os.close = real_read_back, real_rmtree, real_close
            self.assertTrue(sent)
            self.assertFalse((t / "deep").exists())
            self.assertNotIn("Bad file descriptor", err.getvalue())
            self.assertIn("read-back failed", err.getvalue())

    def test_a_cleanup_failure_after_a_ctrl_c_is_said_not_taken_for_another(self):
        # After a Ctrl-C, every error in the cleanup has that Ctrl-C as its context.
        real_read_back, real_rmtree, real_remove_private = pack.read_back, pack.shutil.rmtree, pack.remove_private
        calls = []

        def rmtree_refused(path, *args, **kwargs):
            calls.append(path)
            raise OSError(errno.EIO, "Input/output error")

        def remove_private(path):
            calls.append(path)
            return real_remove_private(path)  # the real guard

        for case in ("rmtree refused", "guard refuses a link"):
            calls.clear()
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                elsewhere = t / "elsewhere"

                def interrupted(*args):
                    real_read_back(*args)
                    if case == "guard refuses a link":
                        private = self.private_folders(t / "out")[0]
                        private.rename(elsewhere)
                        private.symlink_to(elsewhere, target_is_directory=True)  # no longer the folder this run made
                    raise KeyboardInterrupt  # the run's own Ctrl-C, during the write

                err = io.StringIO()
                pack.read_back = interrupted
                if case == "rmtree refused":
                    pack.shutil.rmtree = rmtree_refused
                else:
                    pack.remove_private = remove_private
                try:
                    with contextlib.redirect_stderr(err), self.assertRaises(KeyboardInterrupt):
                        pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"])
                finally:
                    pack.read_back, pack.shutil.rmtree, pack.remove_private = real_read_back, real_rmtree, real_remove_private
                said = "Input/output error" if case == "rmtree refused" else "is no longer the folder this run made"
                self.assertEqual(len(calls), 1, case)  # not tried again as if a second Ctrl-C had landed
                self.assertEqual(err.getvalue().count("could not remove"), 1, case)
                self.assertIn(said, err.getvalue())
                self.assertIn("interrupted", err.getvalue())
                self.assertFalse((t / "out" / "M").exists())
                if case == "guard refuses a link":
                    self.assertTrue((elsewhere / "SHA256SUMS.txt").is_file())  # nothing removed through the link

    def test_a_held_ctrl_c_whose_retry_fails_is_passed_on_after_the_cleanup(self):
        real_read_back, real_rmtree, real_remove_made = pack.read_back, pack.shutil.rmtree, pack.remove_made
        calls, later_steps = [], []

        def rmtree(path, *args, **kwargs):
            calls.append(path)
            if len(calls) == 1:
                raise KeyboardInterrupt  # lands in the removal: held
            real_rmtree(path, *args, **kwargs)
            raise OSError(errno.EIO, "Input/output error")  # the retry removes it, then reports a failure

        def remove_made(path):
            later_steps.append(path)
            return real_remove_made(path)

        for first in (pack.PackError("read-back failed"), KeyboardInterrupt()):
            calls.clear(), later_steps.clear()

            def fail(*args):
                real_read_back(*args)
                raise first

            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                err = io.StringIO()
                pack.read_back, pack.shutil.rmtree, pack.remove_made = fail, rmtree, remove_made
                try:
                    with contextlib.redirect_stderr(err), self.assertRaises(KeyboardInterrupt):
                        pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"])
                finally:
                    pack.read_back, pack.shutil.rmtree, pack.remove_made = real_read_back, real_rmtree, real_remove_made
                name = type(first).__name__
                self.assertEqual(len(calls), 2, name)
                self.assertEqual(err.getvalue().count("could not remove"), 1, name)  # the failed retry is said
                self.assertEqual(len(later_steps), 2, name)  # the cleanup went on
                self.assertFalse((t / "deep").exists(), name)
                self.assertIn("interrupted", err.getvalue())  # and the held Ctrl-C is passed on, not lost

    def test_a_second_interrupt_in_the_cleanup_after_the_runs_own_ctrl_c_stops_it_quietly(self):
        real_read_back, real_rmtree, real_remove_made = pack.read_back, pack.shutil.rmtree, pack.remove_made
        later_steps = []

        def interrupted(*args):
            real_read_back(*args)
            raise KeyboardInterrupt  # the run's own Ctrl-C

        def always_interrupted(path, *args, **kwargs):
            raise KeyboardInterrupt  # the first in the cleanup is held; the second stops it

        def remove_made(path):
            later_steps.append(path)
            return real_remove_made(path)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            err = io.StringIO()
            pack.read_back, pack.shutil.rmtree, pack.remove_made = interrupted, always_interrupted, remove_made
            try:
                with contextlib.redirect_stderr(err), self.assertRaises(KeyboardInterrupt):
                    pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"])
            finally:
                pack.read_back, pack.shutil.rmtree, pack.remove_made = real_read_back, real_rmtree, real_remove_made
            self.assertEqual(later_steps, [])  # the cleanup stopped before the folders made for OUT
            left = self.private_folders(t / "deep" / "out")
            self.assertEqual(len(left), 1)  # left, as after a SIGTERM
            self.assertRegex(left[0].name, r"^\.M\.partial-[0-9a-f]{16}$")
            self.assertNotIn("KeyboardInterrupt", err.getvalue())  # an interrupt is not said as a failure
            self.assertIn("interrupted", err.getvalue())

    def test_a_ctrl_c_that_rmtree_turns_into_ebadf_is_held_after_a_ctrl_c(self):
        real_read_back, real_rmtree = pack.read_back, pack.shutil.rmtree
        calls = []

        def interrupted(*args):
            real_read_back(*args)
            raise KeyboardInterrupt  # the run's own Ctrl-C

        def rmtree_ebadf_once(path, *args, **kwargs):
            calls.append(path)
            if len(calls) == 1:
                try:
                    raise KeyboardInterrupt  # a new Ctrl-C, during the cleanup
                except KeyboardInterrupt:
                    raise OSError(errno.EBADF, "Bad file descriptor")
            return real_rmtree(path, *args, **kwargs)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            err = io.StringIO()
            pack.read_back, pack.shutil.rmtree = interrupted, rmtree_ebadf_once
            try:
                with contextlib.redirect_stderr(err), self.assertRaises(KeyboardInterrupt):
                    pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"])
            finally:
                pack.read_back, pack.shutil.rmtree = real_read_back, real_rmtree
            self.assertEqual(len(calls), 2)  # held once: the step was tried again
            self.assertFalse((t / "deep").exists())
            self.assertNotIn("could not remove", err.getvalue())

    def test_a_second_interrupt_that_rmtree_turns_into_ebadf_stops_the_cleanup(self):
        real_read_back, real_rmtree, real_remove_made = pack.read_back, pack.shutil.rmtree, pack.remove_made
        calls, later_steps = [], []

        def fail(*args):
            real_read_back(*args)
            raise pack.PackError("read-back failed")

        def rmtree(path, *args, **kwargs):
            calls.append(path)
            if len(calls) == 1:
                raise KeyboardInterrupt  # the first Ctrl-C in the cleanup: held
            try:
                raise KeyboardInterrupt  # a second one, which rmtree turns into EBADF
            except KeyboardInterrupt:
                raise OSError(errno.EBADF, "Bad file descriptor")

        def remove_made(path):
            later_steps.append(path)
            return real_remove_made(path)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            err = io.StringIO()
            pack.read_back, pack.shutil.rmtree, pack.remove_made = fail, rmtree, remove_made
            try:
                with contextlib.redirect_stderr(err), self.assertRaises(KeyboardInterrupt) as raised:
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back, pack.shutil.rmtree, pack.remove_made = real_read_back, real_rmtree, real_remove_made
            self.assertIs(type(raised.exception), KeyboardInterrupt)  # the interrupt, not rmtree's OSError
            self.assertEqual(len(calls), 2)
            self.assertEqual(later_steps, [])  # the cleanup stopped at the second interrupt
            self.assertEqual(len(self.private_folders(t / "out")), 1)  # left, as after a SIGTERM
            self.assertNotIn("Bad file descriptor", err.getvalue())

    def test_a_second_interrupt_in_a_later_step_stops_the_cleanup(self):
        real_read_back, real_rmtree, real_remove_made = pack.read_back, pack.shutil.rmtree, pack.remove_made
        interrupts = []

        def fail(*args):
            real_read_back(*args)
            raise pack.PackError("read-back failed")

        def rmtree_interrupted_once(path, *args, **kwargs):
            if not interrupts:
                interrupts.append("rmtree")
                raise KeyboardInterrupt
            return real_rmtree(path, *args, **kwargs)

        def remove_made_interrupted_once(path):
            if len(interrupts) == 1:
                interrupts.append("remove_made")
                raise KeyboardInterrupt  # a second Ctrl-C, in another step
            return real_remove_made(path)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            pack.read_back, pack.shutil.rmtree, pack.remove_made = fail, rmtree_interrupted_once, remove_made_interrupted_once
            try:
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(KeyboardInterrupt):
                    pack.pack(t / "deep" / "out", "M", "v1", t / "M")
            finally:
                pack.read_back, pack.shutil.rmtree, pack.remove_made = real_read_back, real_rmtree, real_remove_made
            self.assertEqual(interrupts, ["rmtree", "remove_made"])
            self.assertEqual(self.private_folders(t / "deep" / "out"), [])  # the first was held: its step finished
            self.assertTrue((t / "deep" / "out").is_dir())  # the second stopped the cleanup

    def test_an_empty_destination_of_another_user_is_refused(self):
        if not hasattr(os, "geteuid") or os.geteuid() != 0:
            self.skipTest("needs root, to give a folder to another user")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out" / "M").mkdir(parents=True)
            os.chown(t / "out" / "M", 65534, 65534)
            with self.assertRaisesRegex(pack.PackError, "belongs to another user; pack into"):  # refused in the checks
                pack.pack(t / "out", "M", "v1", t / "M")
            self.assertEqual((t / "out" / "M").stat().st_uid, 65534)
            self.assertEqual(list((t / "out" / "M").iterdir()), [])
            self.assertEqual(self.private_folders(t / "out"), [])

    def test_an_empty_destination_given_to_another_user_during_the_write_is_left(self):
        if not hasattr(os, "geteuid") or os.geteuid() != 0:
            self.skipTest("needs root, to give a folder to another user")
        real = pack.read_back

        def give_the_destination_away(*args):
            os.chown(t / "out" / "M", 65534, 65534)
            return real(*args)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            (t / "out" / "M").mkdir(parents=True)
            pack.read_back = give_the_destination_away
            try:
                with self.assertRaisesRegex(pack.PackError, "belongs to another user now"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertEqual((t / "out" / "M").stat().st_uid, 65534)
            self.assertEqual(list((t / "out" / "M").iterdir()), [])
            self.assertEqual(self.private_folders(t / "out"), [])

    def test_a_folder_someone_else_made_first_is_not_removed(self):
        real_read_back, real_mkdir = pack.read_back, Path.mkdir

        def fail(*args):
            real_read_back(*args)
            raise pack.PackError("read-back failed")

        def made_by_someone_else_first(path, *args, **kwargs):
            if path == t / "a":
                real_mkdir(path)  # another process makes it just before this run does
                raise FileExistsError(errno.EEXIST, "File exists", str(path))
            return real_mkdir(path, *args, **kwargs)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp).resolve()
            build(t / "M", {"README.md": b"# card\n"})
            pack.read_back, Path.mkdir = fail, made_by_someone_else_first
            try:
                with self.assertRaisesRegex(pack.PackError, "read-back failed"):
                    pack.pack(t / "a", "M", "v1", t / "M")
            finally:
                pack.read_back, Path.mkdir = real_read_back, real_mkdir
            self.assertTrue((t / "a").is_dir())  # empty, but not this run's to remove
            self.assertEqual(list((t / "a").iterdir()), [])

    def test_a_failed_rename_says_why(self):
        real = pack.os.rename
        cases = [(errno.ENOTEMPTY, "changed after it was checked"), (errno.EEXIST, "changed after it was checked"),
                 (errno.EACCES, "can't be written"), (errno.EXDEV, "can't be written")]
        for code, said in cases:
            def refuse(*args, **kwargs):
                raise OSError(code, os.strerror(code))

            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                pack.os.rename = refuse
                try:
                    with self.assertRaisesRegex(pack.PackError, said):
                        pack.pack(t / "out", "M", "v1", t / "M")
                finally:
                    pack.os.rename = real
                self.assertFalse((t / "out").exists(), code)

    def test_on_windows_an_empty_destination_is_made_again_if_the_rename_fails(self):
        real_name, real_rename, real_rmdir = pack.os.name, pack.os.rename, Path.rmdir

        def refuse(*args, **kwargs):
            raise PermissionError(errno.EACCES, "Access is denied")  # as when a scanner holds a file

        def interrupted(*args, **kwargs):
            raise KeyboardInterrupt

        def rmdir_then_interrupted(path):
            real_rmdir(path)
            raise KeyboardInterrupt  # a Ctrl-C taken as rmdir returns

        cases = [(refuse, real_rmdir, pack.PackError), (interrupted, real_rmdir, KeyboardInterrupt),
                 (real_rename, rmdir_then_interrupted, KeyboardInterrupt)]
        for rename, rmdir, raised in cases:
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                tmp_folder, dest = t / "out" / ".M.partial-0123456789abcdef", t / "out" / "M"
                tmp_folder.mkdir(parents=True)
                (tmp_folder / "README.md").write_bytes(b"# card\n")
                dest.mkdir()
                odd = self.odd_mode(t / "out")
                os.chmod(dest, odd)
                pack.os.rename, Path.rmdir = rename, rmdir
                pack.os.name = "nt"  # only publish() reads it; the paths stay POSIX ones
                try:
                    with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(raised):
                        pack.publish(tmp_folder, dest)
                finally:
                    pack.os.name, pack.os.rename, Path.rmdir = real_name, real_rename, real_rmdir
                self.assertTrue(dest.is_dir(), raised)
                self.assertEqual(list(dest.iterdir()), [], raised)
                self.assertEqual(dest.stat().st_mode & 0o7777, odd, raised)
                self.assertTrue((tmp_folder / "README.md").is_file(), raised)

    def test_on_windows_a_ctrl_c_raised_as_a_failed_rename_is_handled_still_makes_the_folder_again(self):
        # On Windows the rename is not interrupted: it fails, and Python raises the
        # Ctrl-C only as that failure is handled, on entry to make_again or inside it.
        real_name, real_rename, real_make_again, real_mkdir = pack.os.name, pack.os.rename, pack.make_again, pack.os.mkdir

        def refuse(*args, **kwargs):
            raise PermissionError(errno.EACCES, "Access is denied")

        for where in ("on entry", "after the mkdir"):
            calls = []

            def make_again(*args, **kwargs):
                calls.append(kwargs.get("again", False))
                if where == "on entry" and len(calls) == 1:
                    raise KeyboardInterrupt
                return real_make_again(*args, **kwargs)

            def mkdir_then_interrupted(path, *args, **kwargs):
                real_mkdir(path, *args, **kwargs)
                if len(calls) == 1:
                    raise KeyboardInterrupt  # before the mode is set

            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                tmp_folder, dest = t / "out" / ".M.partial-0123456789abcdef", t / "out" / "M"
                tmp_folder.mkdir(parents=True)
                (tmp_folder / "README.md").write_bytes(b"# card\n")
                dest.mkdir()
                odd = self.odd_mode(t / "out")
                os.chmod(dest, odd)
                pack.os.name, pack.os.rename, pack.make_again = "nt", refuse, make_again
                if where == "after the mkdir":
                    pack.os.mkdir = mkdir_then_interrupted
                try:
                    with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(KeyboardInterrupt):
                        pack.publish(tmp_folder, dest)
                finally:
                    pack.os.name, pack.os.rename, pack.make_again, pack.os.mkdir = real_name, real_rename, real_make_again, real_mkdir
                self.assertEqual(calls, [False, True], where)  # made again after the Ctrl-C
                self.assertTrue(dest.is_dir(), where)
                self.assertEqual(list(dest.iterdir()), [], where)
                self.assertEqual(dest.stat().st_mode & 0o7777, odd, where)  # with its mode
                self.assertTrue((tmp_folder / "README.md").is_file(), where)

    def test_on_windows_the_remake_after_a_ctrl_c_leaves_other_things_alone(self):
        # The retry after a Ctrl-C gives the mode only to an empty folder that lacks it.
        real = (pack.os.name, pack.os.rename, pack.make_again, pack.os.chmod, Path.rmdir, Path.iterdir)

        def refuse(*args, **kwargs):
            raise PermissionError(errno.EACCES, "Access is denied")

        for case in ("rmdir refused", "can't be listed", "a file there", "a folder with a file there"):
            calls, chmods = [], []

            def make_again(*args, **kwargs):
                calls.append(kwargs.get("again", False))
                if len(calls) == 1:
                    raise KeyboardInterrupt  # raised as the failure is handled
                return real[2](*args, **kwargs)

            def chmod(path, *args, **kwargs):
                chmods.append(Path(path).name)
                return real[3](path, *args, **kwargs)

            def iterdir(path):
                if path.name == "M":
                    raise OSError(errno.EIO, "Input/output error")
                return real[5](path)

            def rmdir_then_file(path):
                real[4](path)
                path.write_bytes(b"someone's file\n")  # not this run's

            def rmdir_then_folder(path):
                real[4](path)
                path.mkdir()
                (path / "theirs.txt").write_bytes(b"someone's file\n")  # a folder that isn't empty, not this run's
                real[3](path, 0o700 if usual & 0o777 != 0o700 else 0o750)  # a mode the remake would give it

            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                tmp_folder, dest = t / "out" / ".M.partial-0123456789abcdef", t / "out" / "M"
                tmp_folder.mkdir(parents=True)
                dest.mkdir()
                usual = dest.stat().st_mode & 0o7777
                pack.os.name, pack.os.rename, pack.make_again, pack.os.chmod = "nt", refuse, make_again, chmod
                if case == "rmdir refused":
                    Path.rmdir = refuse  # the original OUT/M stays, as when it is open in another program
                elif case == "can't be listed":
                    Path.rmdir, Path.iterdir = refuse, iterdir
                elif case == "a file there":
                    Path.rmdir = rmdir_then_file
                else:
                    Path.rmdir = rmdir_then_folder
                try:
                    with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(KeyboardInterrupt):
                        pack.publish(tmp_folder, dest)  # the Ctrl-C is passed on, not an OSError
                finally:
                    pack.os.name, pack.os.rename, pack.make_again, pack.os.chmod, Path.rmdir, Path.iterdir = real
                self.assertEqual(calls, [False, True], case)
                self.assertNotIn("M", chmods, case)  # nothing there is changed
                if case == "a file there":
                    self.assertEqual(dest.read_bytes(), b"someone's file\n")
                elif case == "a folder with a file there":
                    self.assertEqual((dest / "theirs.txt").read_bytes(), b"someone's file\n")
                    self.assertNotEqual(dest.stat().st_mode & 0o7777, usual)  # its mode left as it is
                else:
                    self.assertTrue(dest.is_dir(), case)
                    self.assertEqual(dest.stat().st_mode & 0o7777, usual, case)

    def test_on_windows_a_destination_that_cannot_be_made_again_is_said(self):
        real_name, real_rename, real_mkdir, real_chmod = pack.os.name, pack.os.rename, pack.os.mkdir, pack.os.chmod

        def refuse(*args, **kwargs):
            raise PermissionError(errno.EACCES, "Access is denied")

        for broken, said in (("mkdir", "could not be made again"), ("chmod", "made again, but its mode can't be set")):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                tmp_folder, dest = t / "out" / ".M.partial-0123456789abcdef", t / "out" / "M"
                tmp_folder.mkdir(parents=True)
                dest.mkdir()
                if broken == "chmod":
                    os.chmod(dest, self.odd_mode(t / "out"))  # a mode the remade folder must be given
                err = io.StringIO()
                pack.os.name, pack.os.rename = "nt", refuse
                try:
                    if broken == "mkdir":
                        pack.os.mkdir = refuse
                    else:
                        pack.os.chmod = refuse
                    with contextlib.redirect_stderr(err), self.assertRaises(pack.PackError):
                        pack.publish(tmp_folder, dest)
                finally:
                    pack.os.name, pack.os.rename, pack.os.mkdir, pack.os.chmod = real_name, real_rename, real_mkdir, real_chmod
                self.assertIn(said, err.getvalue())
                self.assertEqual(dest.is_dir(), broken == "chmod", broken)
                self.assertTrue(tmp_folder.is_dir(), broken)

    def test_on_windows_a_missing_destination_is_simply_renamed_to(self):
        real_name = pack.os.name
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            tmp_folder, dest = t / "out" / ".M.partial-0123456789abcdef", t / "out" / "M"
            tmp_folder.mkdir(parents=True)
            (tmp_folder / "README.md").write_bytes(b"# card\n")
            pack.os.name = "nt"  # only publish() reads it
            try:
                pack.publish(tmp_folder, dest)
            finally:
                pack.os.name = real_name
            self.assertEqual((dest / "README.md").read_bytes(), b"# card\n")
            self.assertFalse(tmp_folder.exists())

    def test_a_destination_swapped_while_the_zip_is_built_is_refused(self):
        real = pack.matches
        calls = []

        def swap_on_the_fifth_read(folder, path, entry):
            calls.append(path)
            if len(calls) == 5:  # main()'s check and pack()'s check read two files each; this is the write's first read
                (t / "out" / "M").symlink_to(elsewhere)
            return real(folder, path, entry)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            elsewhere = t / "elsewhere"
            elsewhere.mkdir()
            build(t / "M", {"README.md": b"# card\n", "a.py": b"x\n"})
            pack.matches = swap_on_the_fifth_read
            err = io.StringIO()
            try:
                with contextlib.redirect_stderr(err):
                    self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 1)
            finally:
                pack.matches = real
            self.assertIn("changed after it was checked", err.getvalue())
            self.assertEqual(len(calls), 6)
            self.assertEqual(list(elsewhere.iterdir()), [])
            self.assertTrue((t / "out" / "M").is_symlink())
            self.assertEqual(sorted(p.name for p in (t / "out").iterdir()), ["M"])

    def test_the_full_output_path_is_printed(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed):
                self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 0)
            self.assertIn(str((t / "out" / "M" / "M-v1-c0ffee1.zip").resolve()), printed.getvalue())


if __name__ == "__main__":
    main()
