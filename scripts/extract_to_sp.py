"""Build a zip of the English Markdown pages (from public/) for a SharePoint site.

Layout is kept as on the site. Links to English pages, .safe modules, scripts and
documents are rewritten as relative links so they can be followed in SharePoint.
The four SafeKit 8.2 PDFs hosted on GitHub releases are downloaded and relinked.
Run after `hugo` and `scripts/expand_all_shortcodes.py`.

Usage: python scripts/extract_to_sp.py [output.zip]
"""
import collections
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / "public"
STATIC = ROOT / "static"
DEFAULT_ZIP = ROOT.parent / "safekit-docs-en-md.zip"
NON_EN_DIRS = {"ar", "de", "es", "fr", "it", "ja", "ko", "nl", "pt-br", "pt-pt", "zh-hans", "images", "wp-content"}
GH = "https://github.com/FR-LES-SAFEKIT-DEV/safekit-packages/releases/download/v8.2/"
GH_PDFS = (
    "SafeKit_8.2_Knowledge_Base.pdf",
    "SafeKit_8.2_Release_Notes.pdf",
    "SafeKit_8.2_Software_Release_Bulletin.pdf",
    "SafeKit_8.2_User_Guide.pdf",
)
URL = re.compile(r"https://safekit\.eviden\.com/([^\s)>\"'\]#]*)(#[^\s)>\"']*)?")
ROOT_REL = re.compile(r"(href=\"|\]\(<?)/([^\s)>\"'\]#]*)(#[^\s)>\"']*)?")


def collect_pages():
    pages = {}  # site path ("a/b/") -> path of the md file relative to public/
    for path in PUB.rglob("*.md"):
        rel = path.relative_to(PUB)
        if len(rel.parts) > 1 and rel.parts[0] in NON_EN_DIRS:
            continue
        r = rel.as_posix()
        pages["" if r == "index.md" else posixpath.dirname(r) + "/"] = r
    return pages


def copy_static(rel, stage, files):
    src = STATIC / rel
    if not src.is_file():
        return False
    dst = stage / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    files[rel] = rel
    return True


def main():
    out_zip = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_ZIP
    stage = Path(tempfile.mkdtemp(prefix="sp-export-"))
    try:
        pages = collect_pages()
        texts = {r: (PUB / r).read_text(encoding="utf-8") for r in pages.values()}
        print(f"EN markdown pages: {len(pages)}")

        files = {}
        modules = STATIC / "wp-content" / "uploads" / "downloads_safekit" / "version-82"
        for path in modules.rglob("*"):
            if path.suffix in (".safe", ".sh"):
                copy_static(path.relative_to(STATIC).as_posix(), stage, files)

        # Only the two English HTML documents, without their scripts and images
        for rel in (
            "wp-content/uploads/downloads_safekit/version-82/safekituserguidehtml-github/userguide/safekituserguideen.htm",
            "wp-content/uploads/downloads_safekit/version-82/safekitreleasenoteshtml-github/releasenotes/safekitreleasenotes.htm",
        ):
            copy_static(rel, stage, files)

        referenced = re.findall(
            r"https://safekit\.eviden\.com/(wp-content/uploads/documents/[^\s)>\"'\]#]+\.(?:pdf|docx))",
            "\n".join(texts.values()),
        )
        for rel in sorted(set(referenced)):
            if not copy_static(rel, stage, files):
                print(f"[WARN] Document not found in static/: {rel}")

        gh_map = {}
        for name in GH_PDFS:
            rel = f"downloads/safekit-8.2/{name}"
            dst = stage / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["curl", "-sL", "--fail", "-o", str(dst), GH + name], check=True)
            if dst.read_bytes()[:4] != b"%PDF":
                raise ValueError(f"Not a PDF: {GH + name}")
            gh_map[GH + name] = rel

        stats = collections.Counter()
        unresolved = collections.Counter()
        gh_pattern = re.compile("|".join(re.escape(k) for k in gh_map))

        def rewrite(text, here):
            base = posixpath.dirname(here) or "."

            def sub(m):
                p, frag = m.group(1), m.group(2) or ""
                target = pages.get(p) or files.get(p)
                if target:
                    stats["page" if p in pages else "file"] += 1
                    return posixpath.relpath(target, base) + frag
                if not p.startswith(("images/", "css/", "js/")):
                    unresolved["/" + p] += 1
                return m.group(0)

            def sub_gh(m):
                stats["github pdf"] += 1
                return posixpath.relpath(gh_map[m.group(0)], base)

            def sub_root(m):
                prefix, p, frag = m.group(1), m.group(2), m.group(3) or ""
                target = pages.get(p) or files.get(p)
                if target:
                    stats["root-relative"] += 1
                    return prefix + posixpath.relpath(target, base) + frag
                if not p.startswith(("images/", "css/", "js/")):
                    unresolved["/" + p] += 1
                return m.group(0)

            return ROOT_REL.sub(sub_root, URL.sub(sub, gh_pattern.sub(sub_gh, text)))

        for r, text in texts.items():
            if text.startswith("---"):
                _, front, body = text.split("---", 2)
                text = "---" + front + "---" + rewrite(body, r)
            else:
                text = rewrite(text, r)
            dst = stage / r
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8", newline="\n")

        llms = (PUB / "llms.txt").read_text(encoding="utf-8")
        (stage / "llms.txt").write_text(rewrite(llms, "llms.txt"), encoding="utf-8", newline="\n")
        shutil.copy2(PUB / "sitemap-md-en.xml", stage)

        print("Rewritten links:", dict(stats))
        print(f"Site links left absolute (no local target): {sum(unresolved.values())}")
        for p, n in unresolved.most_common(10):
            print(f"  {n} {p}")

        out_zip.parent.mkdir(parents=True, exist_ok=True)
        if out_zip.exists():
            out_zip.unlink()
        with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
            for path in sorted(stage.rglob("*")):
                if path.is_file():
                    z.write(path, path.relative_to(stage).as_posix())
        print(f"Created {out_zip} ({out_zip.stat().st_size / 1048576:.1f} MB)")
    finally:
        shutil.rmtree(stage, ignore_errors=True)


if __name__ == "__main__":
    main()
