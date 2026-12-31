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

    def test_bad_spec(self):
        self.assertEqual(pack.main(["pack", "out", "M:v1"]), 1)
        self.assertEqual(pack.main(["pack", "out"]), 2)


if __name__ == "__main__":
    main()
