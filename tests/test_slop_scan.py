import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCANNER = Path(__file__).resolve().parent.parent / "scripts" / "slop_scan.py"


class TestSlopScan(unittest.TestCase):
    def _run(self, content: str, ext: str = ".html", extra_args: list[str] | None = None):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / f"sample{ext}"
            p.write_text(content, encoding="utf-8")
            cmd = [sys.executable, str(SCANNER), *(extra_args or []), str(p)]
            return subprocess.run(cmd, capture_output=True, text=True)

    def test_clean_file_passes(self):
        res = self._run("<main><h1>Studio Launcher</h1><p>Release: TBA</p></main>")
        self.assertEqual(res.returncode, 0)

    def test_dead_href_fails(self):
        res = self._run('<a href="#">Download</a>')
        self.assertEqual(res.returncode, 1)
        self.assertIn("dead-href-hash", res.stdout)

    def test_leaked_config_warns(self):
        res = self._run("<p>Loaded from GAMES_CONFIG</p>", extra_args=["--strict"])
        self.assertEqual(res.returncode, 1)
        self.assertIn("leaked-internal-identifier", res.stdout)

    def test_empty_placeholder_warns(self):
        res = self._run('<div class="media-frame placeholder"></div>', extra_args=["--strict"])
        self.assertEqual(res.returncode, 1)
        self.assertIn("empty-media-placeholder", res.stdout)

    def test_emoji_icon_warns(self):
        res = self._run('<span>🚀</span>', extra_args=["--strict"])
        self.assertEqual(res.returncode, 1)
        self.assertIn("emoji-ui-icon", res.stdout)

    def test_wireframe_only_3d_warns(self):
        res = self._run("const mat = { wireframe: true };", ext=".js", extra_args=["--strict"])
        self.assertEqual(res.returncode, 1)
        self.assertIn("wireframe-only-3d", res.stdout)

    def test_slop_ignore_suppresses(self):
        res = self._run('<a href="#">Link</a> <!-- slop-ignore -->')
        self.assertEqual(res.returncode, 0)


if __name__ == "__main__":
    unittest.main()
