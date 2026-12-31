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

        def swap_manifest_then_check(zpath, folder, manifest, files):
            with zipfile.ZipFile(zpath) as z:
                members = {n: z.read(n) for n in z.namelist()}
            members["HF_RELEASE.json"] = members["HF_RELEASE.json"].replace(b'"M"', b'"X"')
            with zipfile.ZipFile(zpath, "w") as z:
                for n, d in sorted(members.items()):
                    z.writestr(n, d)
            return real(zpath, folder, manifest, files)

        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n" * 40, "a.py": b"x = 1\n" * 40})
            for broken in (damage_at(40), damage_at(60), damage_at(200), swap_manifest_then_check):
                pack.read_back = broken
                try:
                    self.assertEqual(pack.main(["pack", str(t / "deep" / "out"), f"M:v1:{t / 'M'}"]), 1)
                finally:
                    pack.read_back = real
                self.assertFalse((t / "deep").exists(), broken.__name__)

    def test_failed_read_back_removes_what_was_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            t = Path(tmp)
            build(t / "M", {"README.md": b"# card\n", "a.py": b"x\n"})
            real = pack.sha
            calls = []

            def wrong_after_writing(data):
                calls.append(1)
                return "0" * 64 if len(calls) > 4 else real(data)

            pack.sha = wrong_after_writing
            try:
                with self.assertRaisesRegex(pack.PackError, "differs from the manifest"):
                    pack.pack(t / "out", "M", "v1", t / "M")
            finally:
                pack.sha = real
            self.assertFalse((t / "out" / "M").exists())
            (t / "keep" / "M").mkdir(parents=True)
            pack.sha = wrong_after_writing
            calls.clear()
            try:
                with self.assertRaises(pack.PackError):
                    pack.pack(t / "keep", "M", "v1", t / "M")
            finally:
                pack.sha = real
            self.assertEqual(list((t / "keep" / "M").iterdir()), [])


if __name__ == "__main__":
    main()
