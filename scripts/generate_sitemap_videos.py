"""Generate static/sitemap-videos.xml from the built site (public/).

For every indexable page embedding or linking a YouTube video, one <url> entry
is written with the Google video sitemap extension. Video metadata (title,
description, duration, upload date) is read from the YouTube watch page.

Usage: hugo && python scripts/generate_sitemap_videos.py
"""
import html
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
OUT = ROOT / "static" / "sitemap-videos.xml"

VIDEO_RE = re.compile(
    r"(?:youtu\.be/|youtube(?:-nocookie)?\.com/(?:watch\?v=|embed/))([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])"
)
CANONICAL_RE = re.compile(r'<link rel="?canonical"? href="?([^"\s>]+)', re.I)


def fetch(video_id):
    out = subprocess.run(
        ["curl.exe" if sys.platform == "win32" else "curl", "-sL", "-A", "Mozilla/5.0",
         "-H", "Accept-Language: en-US", f"https://www.youtube.com/watch?v={video_id}"],
        capture_output=True, check=True,
    ).stdout.decode("utf-8", "replace")

    def grab(pattern):
        m = re.search(pattern, out)
        return html.unescape(m.group(1)) if m else ""

    return {
        "title": grab(r'<meta itemprop="name" content="([^"]*)"'),
        "description": grab(r'<meta itemprop="description" content="([^"]*)"'),
        "duration": grab(r'"lengthSeconds":"(\d+)"'),
        "date": grab(r'"uploadDate"\s*:\s*"([^"]{10})'),
    }


def esc(s):
    return html.escape(s, quote=False)


def main():
    pages = {}
    for f in PUBLIC.rglob("index.html"):
        text = f.read_text(encoding="utf-8", errors="replace")
        if 'http-equiv="refresh"' in text or "noindex" in text:
            continue
        m = CANONICAL_RE.search(text)
        if not m:
            continue
        ids = list(dict.fromkeys(VIDEO_RE.findall(text)))
        if ids:
            pages[m.group(1)] = ids

    meta = {}
    for ids in pages.values():
        for vid in ids:
            if vid not in meta:
                meta[vid] = fetch(vid)

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
        '        xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">',
    ]
    entries = 0
    for loc in sorted(pages):
        vids = [v for v in pages[loc] if meta[v]["title"] and meta[v]["date"]]
        if not vids:
            continue
        lines.append("  <url>")
        lines.append(f"    <loc>{esc(loc)}</loc>")
        for vid in vids:
            d = meta[vid]
            desc = d["description"] or d["title"]
            lines += [
                "    <video:video>",
                f"      <video:thumbnail_loc>https://i.ytimg.com/vi/{vid}/hqdefault.jpg</video:thumbnail_loc>",
                f"      <video:title>{esc(d['title'])}</video:title>",
                f"      <video:description>{esc(desc[:2000])}</video:description>",
                f"      <video:player_loc>https://www.youtube.com/embed/{vid}</video:player_loc>",
            ]
            if d["duration"]:
                lines.append(f"      <video:duration>{d['duration']}</video:duration>")
            lines += [
                f"      <video:publication_date>{d['date']}</video:publication_date>",
                "    </video:video>",
            ]
            entries += 1
        lines.append("  </url>")
    lines.append("</urlset>")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{OUT}: {len(pages)} pages, {entries} video entries, {len(meta)} distinct videos")


if __name__ == "__main__":
    main()
