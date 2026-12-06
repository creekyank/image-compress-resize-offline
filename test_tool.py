import unittest
from pathlib import Path


class TestImageCompressor(unittest.TestCase):
    def test_zero_external_deps_and_features(self):
        html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")
        lower = html.lower()
        self.assertNotIn("<script src=", lower)
        self.assertNotIn('rel="stylesheet"', lower)
        for token in ("compressOne", "toBlob", "image/webp", "downloadAll", "https://ko-fi.com/creekyank"):
            self.assertIn(token, html)


if __name__ == "__main__":
    unittest.main()
