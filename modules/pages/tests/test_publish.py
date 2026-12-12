from pathlib import Path
import tempfile
import unittest

from cad_model_pages.publish import _replace_site


class PagesPublishTests(unittest.TestCase):
    def test_replace_site_removes_stale_files_and_adds_nojekyll(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "generated"
            target = root / "target"
            (source / "models/simple-box").mkdir(parents=True)
            (source / "index.html").write_text("home", encoding="utf-8")
            (source / "models/simple-box/index.html").write_text(
                "model",
                encoding="utf-8",
            )
            target.mkdir()
            (target / "stale.txt").write_text("stale", encoding="utf-8")

            _replace_site(source, target)

            self.assertFalse((target / "stale.txt").exists())
            self.assertEqual(
                (target / "models/simple-box/index.html").read_text(
                    encoding="utf-8"
                ),
                "model",
            )
            self.assertTrue((target / ".nojekyll").is_file())

    def test_historical_navigation_is_updated_only_in_published_homepages(self):
        old = "https://brainboxemb.github.io/lib.py.solidcraft.forge/"
        new = "https://brainboxemb.github.io/lib.py.cad.scpf/"
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, target = root / "generated", root / "target"
            target.mkdir()
            for scope in ("", "dev", "exp", "test"):
                directory = source / scope
                directory.mkdir(parents=True, exist_ok=True)
                (directory / "index.html").write_text(
                    f'<a href="{old}">SCPF</a><a href={old}>SCPF</a>'
                    f'<a href=\'{old}\'>SCPF</a><code>{old}</code>'
                    f'<a href={old}guide/>Guide</a><span data-href="{old}">Data</span>',
                    encoding="utf-8",
                )
                (directory / "evidence.json").write_text(old, encoding="utf-8")
            _replace_site(source, target)
            for scope in ("exp", "test"):
                html = (target / scope / "index.html").read_text(encoding="utf-8")
                self.assertEqual(html.count(new), 3)
                self.assertEqual(html.count(old), 3)
                self.assertEqual(
                    (target / scope / "evidence.json").read_text(encoding="utf-8"), old
                )
                self.assertNotIn(new, (source / scope / "index.html").read_text(encoding="utf-8"))
            for scope in ("", "dev"):
                self.assertNotIn(new, (target / scope / "index.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
