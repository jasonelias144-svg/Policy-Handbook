"""The Drive packer must refuse a folder that differs from its manifest."""
import contextlib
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
CHILD = r"""
import builtins, json, os, signal, sys, zipfile
sys.path.insert(0, sys.argv[1])
import pack_hf_release as pack

mode, out, folder = sys.argv[2:5]
me = os.getpid()
stats = {}
if mode.startswith("int-"):
    signal.signal(signal.SIGINT, signal.default_int_handler)  # live, even if the test runner ignores it
real_read_back, real_pack, real_matches = pack.read_back, pack.pack, pack.matches
reads = []

def read_back_then(*signals):
    def hook(*args):
        real_read_back(*args)
        for s in signals:
            os.kill(me, s)
    return hook

def open_then(s):
    def hook(*args, **kwargs):
        f = builtins.open(*args, **kwargs)
        os.kill(me, s)
        return f
    return hook

if mode == "term-in-read-back":
    pack.read_back = read_back_then(signal.SIGTERM)
elif mode == "term-twice-at-once":  # as GNU timeout sends it: to the packer, then its group
    pack.read_back = read_back_then(signal.SIGTERM, signal.SIGTERM)
elif mode == "two-signals-together":
    def hook(*args):
        real_read_back(*args)
        signal.pthread_sigmask(signal.SIG_BLOCK, [signal.SIGTERM, signal.SIGHUP])
        os.kill(me, signal.SIGTERM)
        os.kill(me, signal.SIGHUP)
        signal.pthread_sigmask(signal.SIG_UNBLOCK, [signal.SIGTERM, signal.SIGHUP])
    pack.read_back = hook
elif mode == "term-just-after-open":
    pack.open = open_then(signal.SIGTERM)
elif mode == "int-just-after-open":
    pack.open = open_then(signal.SIGINT)
elif mode == "term-during-zip":
    class Info(zipfile.ZipInfo):
        made = 0
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            Info.made += 1
            if Info.made == 2:
                os.kill(me, signal.SIGTERM)
    pack.zipfile.ZipInfo = Info
elif mode == "term-in-check":
    def hook(*args):
        reads.append(1)
        if len(reads) == 1:
            os.kill(me, signal.SIGTERM)
        return real_matches(*args)
    pack.matches = hook
elif mode == "hup-ignored":
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    pack.read_back = read_back_then(signal.SIGHUP)
elif mode == "term-mid-member":
    pack.CHUNK = 1000  # big.bin is written to the zip in twenty pieces
    stats["pieces"] = 0
    real_write = zipfile._ZipWriteFile.write
    def write_piece(self, data):
        n = real_write(self, data)
        if self._zinfo.filename == "big.bin":
            stats["pieces"] += 1
            if stats["pieces"] == 10:
                os.kill(me, signal.SIGTERM)
        return n
    zipfile._ZipWriteFile.write = write_piece
elif mode == "term-mid-read-back":
    pack.CHUNK = 1000  # big.bin is read back in twenty pieces
    stats["pieces"] = 0
    real_read = zipfile.ZipExtFile.read
    def read_piece(self, n=-1):
        piece = real_read(self, n)
        if self.name == "big.bin":
            stats["pieces"] += 1
            if stats["pieces"] == 5:
                os.kill(me, signal.SIGTERM)
        return piece
    zipfile.ZipExtFile.read = read_piece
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
            return "recorded" if h is pack.note else "inherited" if h == signal.SIG_DFL else repr(h)
        return " ".join(kind(s) for s in (signal.SIGTERM, signal.SIGHUP))
    def check_hook(*args):
        print("check", kinds(), flush=True)
        return real_check(*args)
    def write_hook(*args):
        print("write", kinds(), flush=True)
        return real_write(*args)
    pack.check, pack.write = check_hook, write_hook
elif mode == "term-after-writing":
    def hook(*args, **kwargs):
        result = real_pack(*args, **kwargs)
        os.kill(me, signal.SIGTERM)
        return result
    pack.pack = hook
code = pack.main(["pack", out, "M:v1:" + folder])
print("stats", json.dumps(stats), flush=True)
sys.exit(code)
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

    def test_cleanup_keeps_files_it_did_not_write(self):
        real = pack.read_back

        def someone_adds_a_file_then_fail(zpath, dest, *rest):
            (dest / "notes.txt").write_text("not the packer's")
            raise pack.PackError("read-back failed")

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            pack.read_back = someone_adds_a_file_then_fail
            try:
                with self.assertRaises(pack.PackError):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertEqual([p.name for p in (t / "out" / "M").iterdir()], ["notes.txt"])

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

    def test_a_file_that_appears_first_is_never_overwritten_or_removed(self):
        real = pack.write

        def someone_writes_the_card_then_pack(dest, *rest):
            (dest / "README.md").write_bytes(b"not the packer's card")
            return real(dest, *rest)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            pack.write = someone_writes_the_card_then_pack
            try:
                with self.assertRaisesRegex(pack.PackError, "FileExistsError"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.write = real
            self.assertEqual([p.name for p in (t / "out" / "M").iterdir()], ["README.md"])
            self.assertEqual((t / "out" / "M" / "README.md").read_bytes(), b"not the packer's card")

    def child_args(self, mode, t, files=None):
        child = t / "child.py"
        child.write_text(CHILD)
        build(t / "M", files or {"README.md": b"# card\n", "a.py": b"x = 1\n"})
        return [sys.executable, "-I", "-B", str(child), str(Path(pack.__file__).parent),
                mode, str(t / "deep" / "out"), str(t / "M")]

    def run_child(self, mode, t, files=None):
        """Run the packer's main() in a child Python, with one hook set by mode,
        so that a signal the packer fails to catch can't end the test run."""
        return subprocess.run(self.child_args(mode, t, files), capture_output=True, text=True, timeout=60)

    @staticmethod
    def stats(r):
        lines = [line for line in r.stdout.splitlines() if line.startswith("stats ")]
        return json.loads(lines[-1][len("stats "):])

    def test_a_signal_between_pieces_of_a_large_file_is_acted_on(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        for mode in ("term-mid-member", "term-mid-read-back"):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                r = self.run_child(mode, t, {"README.md": b"# card\n", "big.bin": os.urandom(20000)})
                self.assertEqual(r.returncode, 128 + signal.SIGTERM, (mode, r.stderr))
                self.assertFalse((t / "deep").exists(), mode)
                self.assertNotIn("Traceback", r.stderr, mode)
                # The signal came after piece 10 (writing) or 5 (reading back) of
                # twenty, and no later piece was written or read: it was acted on
                # between pieces, not at the next file.
                self.assertEqual(self.stats(r)["pieces"], 10 if mode == "term-mid-member" else 5, mode)

    def test_before_the_first_folder_a_signal_acts_as_without_the_packer(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("report-handlers", t)
            self.assertEqual(r.returncode, 0, r.stderr)
            phases = [line for line in r.stdout.splitlines() if line.startswith(("check ", "write "))]
            # main()'s check and pack()'s check run with the inherited actions;
            # writing runs with the signals recorded.
            self.assertEqual(phases, ["check inherited inherited", "check inherited inherited",
                                      "write recorded recorded"])
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("term-in-check", t)
            self.assertEqual(r.returncode, -signal.SIGTERM, r.stderr)
            self.assertNotIn("stopped by signal", r.stderr)
            self.assertFalse((t / "deep").exists())
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            p = subprocess.Popen(self.child_args("block-in-check", t), stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, text=True)
            try:
                self.assertEqual(p.stdout.readline().strip(), "ready")
                p.send_signal(signal.SIGTERM)  # one is enough while nothing is written
                self.assertEqual(p.wait(timeout=20), -signal.SIGTERM)
            finally:
                if p.poll() is None:
                    p.kill()
                p.communicate()
            self.assertFalse((t / "deep").exists())

    def test_the_same_signal_twice_ends_a_step_that_blocks(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            p = subprocess.Popen(self.child_args("block-in-write", t), stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, text=True)
            try:
                self.assertEqual(p.stdout.readline().strip(), "ready")
                p.send_signal(signal.SIGTERM)
                time.sleep(pack.REPEAT + 0.5)
                self.assertIsNone(p.poll(), "one SIGTERM is only recorded while writing")
                p.send_signal(signal.SIGTERM)
                self.assertEqual(p.wait(timeout=20), -signal.SIGTERM)
            finally:
                if p.poll() is None:
                    p.kill()
                p.communicate()
            # Ended at once, as the system would, without cleaning up: the files
            # written so far stay, and the zip never got its name.
            dest = t / "deep" / "out" / "M"
            self.assertTrue((dest / "M-v1-c0ffee1.zip.partial").is_file())
            self.assertFalse((dest / "M-v1-c0ffee1.zip").exists())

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
            (t / "victim" / "b" / "M").mkdir(parents=True)
            pack.read_back = swap_a_parent_then_fail
            try:
                with self.assertRaisesRegex(pack.PackError, "read-back failed"):
                    pack.pack(t / "a" / "b", "M", "v1", t / "M")
            finally:
                pack.read_back = real
            self.assertTrue((t / "victim" / "b" / "M").is_dir())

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

    def test_pieces_give_the_same_zip_as_writestr(self):
        real = pack.CHUNK
        big = os.urandom(10000) + b"0123456789" * 1000
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n", "big.bin": big, "empty.txt": b""})
            pack.CHUNK = 777
            try:
                zpath, _, _ = pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.CHUNK = real
            buffer = io.BytesIO()
            with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
                for rel in sorted(["HF_RELEASE.json", "README.md", "big.bin", "empty.txt"]):
                    info = zipfile.ZipInfo(rel, date_time=pack.DATE)
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o644 << 16
                    z.writestr(info, (t / "M" / rel).read_bytes())
            self.assertEqual(zpath.read_bytes(), buffer.getvalue())

    def test_names_that_differ_only_in_case_are_refused_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            build(t / "m", {"README.md": b"# card\n"}, name="m")
            self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}", f"m:v1:{t / 'm'}"]), 1)
            self.assertFalse((t / "out").exists())

    def test_signals_are_cleaned_up_and_exit_with_their_code(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        for mode in ("term-in-read-back", "two-signals-together", "term-just-after-open",
                     "term-during-zip", "term-twice-at-once"):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                r = self.run_child(mode, t)
                # With two pending, the system may deliver either first; one is acted on.
                codes = {signal.SIGTERM, signal.SIGHUP} if mode == "two-signals-together" else {signal.SIGTERM}
                self.assertIn(r.returncode - 128, codes, (mode, r.stderr))
                self.assertFalse((t / "deep").exists(), mode)
                self.assertNotIn("Traceback", r.stderr, mode)
                self.assertNotIn("ValueError", r.stderr, mode)
                self.assertEqual(r.stderr.count("stopped by signal"), 1, mode)

    def test_an_interrupt_just_after_open_is_cleaned_up_and_passed_on(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("int-just-after-open", t)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("KeyboardInterrupt", r.stderr)
            self.assertFalse((t / "deep").exists())

    def test_an_ignored_hangup_stays_ignored(self):
        if not hasattr(signal, "SIGHUP"):
            self.skipTest("no SIGHUP here")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("hup-ignored", t)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue((t / "deep" / "out" / "M" / "M-v1-c0ffee1.zip").is_file())

    def test_a_signal_after_the_last_release_keeps_it(self):
        if os.name != "posix":
            self.skipTest("POSIX signals only")
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            r = self.run_child("term-after-writing", t)
            self.assertEqual(r.returncode, 128 + signal.SIGTERM, r.stderr)
            self.assertIn("while no release was being written; kept: M", r.stderr)
            self.assertTrue((t / "deep" / "out" / "M" / "M-v1-c0ffee1.zip").is_file())

    def test_a_stop_reports_what_it_could_not_remove_and_forgets_the_signal(self):
        real_read_back, real_unlink = pack.read_back, Path.unlink

        def stop_after_read_back(*args):
            real_read_back(*args)
            pack.note(signal.SIGTERM, None)  # as if SIGTERM arrived here

        def fail_after_read_back(*args):
            real_read_back(*args)
            raise OSError("disk gone")

        def unlink(path, missing_ok=False):
            if path.name == "README.md" and path.parent.name == "M" and path.parent.parent.name == "out":
                raise OSError("read-only")
            return real_unlink(path, missing_ok=missing_ok)

        for hook, code, said in ((stop_after_read_back, 128 + signal.SIGTERM, "some of its files could not be removed"),
                                 (fail_after_read_back, 1, "some files could not be removed")):
            with tempfile.TemporaryDirectory() as tmp:
                t = Path(tmp)
                build(t / "M", {"README.md": b"# card\n"})
                # OUT/M/ is there already, so the run makes no folder: only the
                # file that can't be removed counts.
                (t / "out" / "M").mkdir(parents=True)
                err = io.StringIO()
                pack.read_back, Path.unlink = hook, unlink
                try:
                    with contextlib.redirect_stderr(err):
                        result = pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"])
                finally:
                    pack.read_back, Path.unlink = real_read_back, real_unlink
                self.assertEqual(result, code, err.getvalue())
                self.assertIn(said, err.getvalue())
                self.assertIn("could not remove", err.getvalue())
                self.assertEqual(sorted(p.name for p in (t / "out" / "M").iterdir()), ["README.md"])
                self.assertEqual(pack.received, [])

    def test_handlers_are_restored_with_sigint_last(self):
        real = signal.signal
        calls = []

        def spy(signum, handler):
            calls.append((signum, handler))
            return real(signum, handler)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            signal.signal = spy
            try:
                self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 0)
            finally:
                signal.signal = real
        caught = [s for s, h in calls if h is pack.note]
        restored = [s for s, h in calls if h is not pack.note]
        self.assertTrue(caught)
        self.assertEqual(sorted(restored), sorted(caught))
        if hasattr(signal, "SIGINT") and signal.SIGINT in caught:
            self.assertEqual(restored[-1], signal.SIGINT)

    def test_each_member_is_sized_before_it_is_written(self):
        # writestr() sets the size first, and the size decides whether a member
        # needs zip64; the pieces must give the same zip at any size.
        real = zipfile.ZipFile.open
        sizes = {}

        def spy(self, name, mode="r", *args, **kwargs):
            if mode == "w" and isinstance(name, zipfile.ZipInfo):
                sizes[name.filename] = name.file_size
            return real(self, name, mode, *args, **kwargs)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            files = {"README.md": b"# card\n", "big.bin": os.urandom(5000)}
            build(t / "M", files)
            zipfile.ZipFile.open = spy
            try:
                pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                zipfile.ZipFile.open = real
            for rel in ["HF_RELEASE.json", *files]:
                self.assertEqual(sizes[rel], (t / "M" / rel).stat().st_size, rel)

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

    def test_one_sigterm_ends_a_read_stuck_in_the_system_before_the_first_folder(self):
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

    def test_main_restores_the_signal_handlers(self):
        before = {s: signal.getsignal(s) for s in pack.CAUGHT}
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 0)
        self.assertEqual({s: signal.getsignal(s) for s in pack.CAUGHT}, before)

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

    def test_a_destination_swapped_while_the_zip_is_built_is_refused(self):
        real = pack.matches
        calls = []

        def swap_on_the_second_read(folder, path, entry):
            calls.append(path)
            if len(calls) == 3:  # the check reads two files; this is the write's first read
                dest = t / "out" / "M"
                dest.rmdir()
                dest.symlink_to(elsewhere)
            return real(folder, path, entry)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            elsewhere = t / "elsewhere"
            elsewhere.mkdir()
            build(t / "M", {"README.md": b"# card\n", "a.py": b"x\n"})
            pack.matches = swap_on_the_second_read
            try:
                with self.assertRaisesRegex(pack.PackError, "changed while the zip was built"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.matches = real
            self.assertEqual(list(elsewhere.iterdir()), [])

    def test_the_full_output_path_is_printed(self):
        import contextlib
        import io as stdio
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n"})
            printed = stdio.StringIO()
            with contextlib.redirect_stdout(printed):
                self.assertEqual(pack.main(["pack", str(t / "out"), f"M:v1:{t / 'M'}"]), 0)
            self.assertIn(str((t / "out" / "M" / "M-v1-c0ffee1.zip").resolve()), printed.getvalue())


if __name__ == "__main__":
    main()
