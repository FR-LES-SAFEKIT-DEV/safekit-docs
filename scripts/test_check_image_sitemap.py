import tempfile
import unittest
from pathlib import Path

from check_image_sitemap import check


class ImageSitemapTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.public = Path(self.directory.name)
        self.base = "https://example.org/"
        (self.public / "images").mkdir()
        (self.public / "images" / "home.jpg").write_bytes(b"image")
        (self.public / "index.html").write_text("home", encoding="utf-8")
        (self.public / "sitemap.xml").write_text(
            '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            "<sitemap><loc>https://example.org/sitemap-images.xml</loc></sitemap>"
            "</sitemapindex>",
            encoding="utf-8",
        )
        self.entry = (
            "<url><loc>https://example.org/</loc>"
            "<image:image><image:loc>https://example.org/images/home.jpg</image:loc>"
            "</image:image></url>"
        )

    def write_sitemap(self, entries):
        (self.public / "sitemap-images.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'
            f"{entries}</urlset>",
            encoding="utf-8",
        )

    def test_valid_sitemap(self):
        self.write_sitemap(self.entry)
        self.assertEqual(check(self.public, self.base, "/images/home.jpg"), 1)

    def test_duplicate_page_is_rejected(self):
        self.write_sitemap(self.entry * 2)
        with self.assertRaisesRegex(ValueError, "Duplicate page URL"):
            check(self.public, self.base, "/images/home.jpg")

    def test_missing_image_is_rejected(self):
        self.write_sitemap(self.entry.replace("home.jpg", "missing.jpg"))
        with self.assertRaisesRegex(ValueError, "Missing image"):
            check(self.public, self.base, "/images/home.jpg")


if __name__ == "__main__":
    unittest.main()
