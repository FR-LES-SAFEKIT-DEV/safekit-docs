import re
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


ROOT = Path(__file__).resolve().parent.parent
SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
IMAGE = "{http://www.google.com/schemas/sitemap-image/1.1}"


def local_path(public, base, url):
    base_url = urlsplit(base)
    parsed = urlsplit(url)
    if (parsed.scheme, parsed.netloc) != (base_url.scheme, base_url.netloc):
        return None
    if not parsed.path.startswith(base_url.path):
        raise ValueError(f"URL outside site base path: {url}")
    relative = unquote(parsed.path[len(base_url.path):])
    path = (public / relative).resolve()
    if not path.is_relative_to(public.resolve()):
        raise ValueError(f"URL outside public directory: {url}")
    return path


def check(public, base, home_image):
    index = ET.parse(public / "sitemap.xml").getroot()
    if index.tag != SITEMAP + "sitemapindex":
        raise ValueError("Invalid sitemap index")
    image_sitemap_url = urljoin(base, "sitemap-images.xml")
    locations = [item.findtext(SITEMAP + "loc") for item in index.findall(SITEMAP + "sitemap")]
    if locations.count(image_sitemap_url) != 1:
        raise ValueError("Image sitemap must be referenced once in sitemap.xml")

    sitemap = ET.parse(public / "sitemap-images.xml").getroot()
    if sitemap.tag != SITEMAP + "urlset":
        raise ValueError("Invalid image sitemap")
    entries = sitemap.findall(SITEMAP + "url")
    if not 0 < len(entries) <= 50000:
        raise ValueError(f"Invalid image sitemap entry count: {len(entries)}")

    pages = {}
    for entry in entries:
        page = entry.findtext(SITEMAP + "loc")
        images = entry.findall(IMAGE + "image")
        if not page or len(images) != 1:
            raise ValueError("Each page must have one primary image")
        image = images[0].findtext(IMAGE + "loc")
        if not image or urlsplit(image).scheme not in ("http", "https") or not urlsplit(image).path.lower().endswith(".jpg"):
            raise ValueError(f"Invalid JPG URL: {image}")
        if page in pages:
            raise ValueError(f"Duplicate page URL: {page}")
        page_path = local_path(public, base, page)
        if page_path is None:
            raise ValueError(f"Page URL outside site: {page}")
        if page_path.is_dir():
            page_path /= "index.html"
        if not page_path.is_file():
            raise ValueError(f"Missing page: {page}")
        image_path = local_path(public, base, image)
        if image_path is not None and not image_path.is_file():
            raise ValueError(f"Missing image: {image}")
        pages[page] = image

    if pages.get(base) != urljoin(base, home_image):
        raise ValueError("Home page primary image is missing or incorrect")
    return len(pages)


def main():
    config = tomllib.loads((ROOT / "config.toml").read_text(encoding="utf-8"))
    base = config["params"].get("sitemapBaseURL", config["baseURL"])
    frontmatter = (ROOT / "content" / "_index.md").read_text(encoding="utf-8").split("---", 2)[1]
    match = re.search(r'^image: "([^"]+\.jpg)"$', frontmatter, re.MULTILINE)
    if not match or not re.search(r"^primary_image: true$", frontmatter, re.MULTILINE):
        raise ValueError("Home page primary JPG is not configured")
    public = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "public"
    print(f"Verified {check(public, base, match.group(1))} image sitemap entries.")


if __name__ == "__main__":
    main()
