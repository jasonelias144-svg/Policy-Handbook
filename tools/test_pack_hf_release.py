"""The Drive packer must refuse a folder that differs from its manifest."""
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path
from unittest import TestCase, main

import pack_hf_release as pack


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


if __name__ == "__main__":
    main()
