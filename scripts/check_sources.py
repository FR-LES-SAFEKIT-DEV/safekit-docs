#!/usr/bin/env python3
"""Source checks without a Hugo build.

Usage:
  python scripts/check_sources.py            # .md changed since origin/main (content/)
  python scripts/check_sources.py --all      # every page of content/
  python scripts/check_sources.py --files a.md b.md

Checks (per file): readable YAML front matter, topics/hashpart vs H2 headings, title/description
limits, schemaFaq, translation vs EN (shortcodes, images, internal links, keep-list brands),
malformed CJK bold. Exit code 1 if there is at least one error.
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import translate_md as tm  # noqa: E402  (bold_html_fallback, anchorize)

LANGS = {"ar", "de", "es", "fr", "it", "ja", "ko", "nl", "pt-br", "pt-pt", "zh-hans"}
CJK = {"ja", "ko", "zh-hans"}
TOPIC_SEP = {"ja": "、", "zh-hans": "、", "ar": "،"}   # same as themes/safekit/layouts/_default/baseof.html
SHORTCODE = re.compile(r"\{\{[<%]\s*(/?)\s*([\w-]+)")
IMAGE = re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)")
HTML_IMG = re.compile(r"<img\b[^>]*?\bsrc=[\"']([^\"']+)")
LINK = re.compile(r"(?<!!)\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)")
H2 = re.compile(r"^##\s+(.*?)\s*$")
ANCHOR = re.compile(r"\s*\{#([^}\s]+)\}\s*$")


def lang_of(rel):
    first = rel.parts[0] if rel.parts else ""
    return first if first in LANGS else "en"


def split_front_matter(text):
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() not in ("---", "+++"):
        return None, lines, text.replace("\r\n", "\n")
    for j in range(1, len(lines)):
        if lines[j].strip() == lines[0].strip():
            return (lines[0].strip(), lines[1:j]), lines[j + 1:], "\n".join(lines[j + 1:])
    return None, lines, text


def parse_fm(fm):
    delim, flines = fm
    raw = "\n".join(flines)
    if delim == "+++":
        import tomllib
        return tomllib.loads(raw)
    return yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}


def body_blocks(body_lines):
    """(line number in body, line) outside fenced code blocks."""
    fence = False
    for n, line in enumerate(body_lines):
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if not fence:
            yield n, line


def h2_anchors(body_lines):
    out = []
    for _, line in body_blocks(body_lines):
        m = H2.match(line)
        if m:
            title = m.group(1)
            a = ANCHOR.search(title)
            out.append(a.group(1) if a else tm.anchorize(ANCHOR.sub("", title)))
    return out


_SC_TEXT = []


def shortcode_text():
    """All shortcode sources, concatenated (anchors they declare or compute)."""
    if not _SC_TEXT:
        _SC_TEXT.append("\n".join(f.read_text(encoding="utf-8", errors="replace")
                                  for f in (ROOT / "layouts" / "shortcodes").glob("*.html")))
    return _SC_TEXT[0]


def plain(s):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[*_`]|<[^>]+>", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def split_topics(topics, hashparts, lang):
    items = topics.split(", ")
    if len(items) == 1 and len(hashparts) > 1 and lang in TOPIC_SEP:
        items = [x.strip() for x in topics.split(TOPIC_SEP[lang])]
    return items


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, f, msg):
        self.errors.append((f, msg))

    def warn(self, f, msg):
        self.warnings.append((f, msg))


def load_keep():
    g = json.loads((ROOT / "scripts" / "glossary.json").read_text(encoding="utf-8"))
    # all-lowercase entries are ordinary words (mirror, farm): not brands
    return [k for k in g.get("keep", []) if k != k.lower()]


_TERM_RE = {}


def count_term(text, term):
    rx = _TERM_RE.get(term)
    if rx is None:
        rx = _TERM_RE[term] = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(term) + r"(?![A-Za-z0-9_])")
    return len(rx.findall(text)) if term in text else 0


def check_file(path, rel, rep, keep, cache):
    name = rel.as_posix()
    lang = lang_of(rel)
    text = path.read_text(encoding="utf-8")
    fm, body_lines, body = split_front_matter(text)
    if fm is None:
        rep.err(name, "front matter missing or not closed")
        return
    try:
        data = parse_fm(fm)
    except Exception as e:  # noqa: BLE001
        rep.err(name, f"front matter unreadable: {str(e).splitlines()[0] if str(e) else e}")
        return
    if not isinstance(data, dict):
        rep.err(name, "front matter is not a mapping")
        return

    # indented title/description that is not a legitimate nested field
    for line in fm[1]:
        m = re.match(r"^[ \t]+(title|description)\s*[:=]", line)
        if m and m.group(1) not in data:
            rep.err(name, f"indented {m.group(1)} line while the top-level field is missing: {line.strip()[:60]}")

    # title / description limits
    tmax, dmax = (45, 120) if lang in CJK else (70, 170)
    for key, mx in (("title", tmax), ("description", dmax)):
        v = data.get(key)
        if isinstance(v, str) and len(v) > mx:
            rep.err(name, f"{key} too long: {len(v)} > {mx}")

    # topics / hashpart vs H2
    hp = data.get("hashpart")
    if hp:
        hashparts = [x.strip() for x in str(hp).split(", ")]
        topics = split_topics(str(data.get("topics", "")), hashparts, lang)
        anchors = h2_anchors(body_lines)
        if len(topics) != len(hashparts):
            rep.err(name, f"topics/hashpart count mismatch: {len(topics)} topics, {len(hashparts)} anchors")
        # an anchor can also be produced by a shortcode (layouts/shortcodes): accepted if it is declared there
        missing = [h for h in hashparts if h not in anchors and h not in shortcode_text()
                   and not re.search(r"(?:\bid|\bname)\s*=\s*[\"']?%s(?![\w-])|\{#%s\}" % (re.escape(h), re.escape(h)), body)]
        if missing and anchors:
            rep.err(name, f"hashpart is neither an H2 anchor nor produced by a shortcode: {', '.join(missing[:5])}")
        elif missing:
            rep.warn(name, f"hashpart anchors not found in the source (page without H2): {', '.join(missing[:5])}")
        if anchors and len(anchors) != len(hashparts):
            rep.warn(name, f"{len(hashparts)} hashpart entries for {len(anchors)} H2 headings of the page")

    # schemaFaq
    faq = data.get("schemaFaq")
    if faq is not None:
        if isinstance(faq, str):
            try:
                faq = json.loads(faq)
            except Exception as e:  # noqa: BLE001
                rep.err(name, f"schemaFaq is not valid JSON: {e}")
                faq = None
        if isinstance(faq, list):
            qs = [q.get("question", "") for q in faq if isinstance(q, dict)]
            if len(qs) != len(faq) or not all(qs):
                rep.err(name, "schemaFaq: entry without question")
            ptext = plain(body)
            for q in qs:
                if plain(q) not in ptext:
                    rep.err(name, f"schemaFaq question not in the page body: {q[:70]}")
            if lang != "en":
                en_data = cache.get("en_data")
                if en_data:
                    en_qs = {q.get("question", "") for q in (en_data.get("schemaFaq") or []) if isinstance(q, dict)}
                    same = [q for q in qs if q in en_qs]
                    if same:
                        rep.err(name, f"schemaFaq: {len(same)} question(s) identical to the EN: {same[0][:60]}")
        elif faq is not None:
            rep.err(name, "schemaFaq is not a list")

    # translation vs EN
    if lang != "en":
        en_text = cache.get("en_text")
        if en_text is None:
            rep.warn(name, "no EN page: translation checks skipped")
        else:
            _, _, en_body = split_front_matter(en_text)
            sc = lambda b: [m.group(1) + m.group(2) for m in SHORTCODE.finditer(b)]  # noqa: E731
            strip_lang = lambda s: re.sub(r"-(?:en|%s)$" % "|".join(sorted(LANGS)), "", s)  # noqa: E731
            a, b = [strip_lang(x) for x in sc(en_body)], [strip_lang(x) for x in sc(body)]
            if a != b:
                rep.err(name, f"shortcodes differ from the EN ({len(a)} vs {len(b)})")
            norm = lambda L: sorted(re.sub(r"^(/images/)(?:%s)/" % "|".join(sorted(LANGS)), r"\1en/", u) for u in L)  # noqa: E731
            ia = norm(IMAGE.findall(en_body) + HTML_IMG.findall(en_body))
            ib = norm(IMAGE.findall(body) + HTML_IMG.findall(body))
            if ia != ib:
                rep.err(name, f"images differ from the EN ({len(ia)} vs {len(ib)})")
            internal = lambda b_: [u for u in LINK.findall(b_) if not re.match(r"(?:[a-z][a-z0-9+.-]*:|#|//)", u, re.I)]  # noqa: E731
            la, lb = len(internal(en_body)), len(internal(body))
            if la != lb:
                rep.err(name, f"internal links differ from the EN ({la} vs {lb})")
            en_all, all_ = en_text, text
            diffs = [f"{t} {count_term(en_all, t)}→{count_term(all_, t)}" for t in keep
                     if count_term(en_all, t) != count_term(all_, t)]
            if diffs:
                rep.warn(name, "keep-list terms differ from the EN: " + ", ".join(diffs[:6]))

    # malformed ** in CJK
    if lang in CJK:
        bad = []
        for n, line in body_blocks(body_lines):
            if "**" in line and tm.bold_html_fallback(line) != line:
                bad.append(n)
        if bad:
            rep.err(name, f"malformed ** (CJK bold): {len(bad)} line(s), body lines {[b + 1 for b in bad[:5]]}")


def targets(args):
    if args.files:
        return [Path(f).resolve() for f in args.files]
    if args.all:
        return sorted(CONTENT.rglob("*.md"))
    out = subprocess.run(["git", "diff", "--name-only", "origin/main", "--", "content"], cwd=ROOT,
                         capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        sys.exit("git diff origin/main failed: " + out.stderr.strip())
    return [ROOT / l for l in out.stdout.splitlines() if l.endswith(".md") and (ROOT / l).exists()]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--all", action="store_true", help="all pages")
    ap.add_argument("--files", nargs="+", help="list of files")
    args = ap.parse_args()
    t0 = time.time()
    keep = load_keep()
    rep = Report()
    files = targets(args)
    for p in files:
        try:
            rel = p.relative_to(CONTENT)
        except ValueError:
            rep.warn(p.as_posix(), "outside content/: skipped")
            continue
        cache = {}
        if lang_of(rel) != "en":
            en = CONTENT.joinpath(*rel.parts[1:])
            if en.exists():
                cache["en_text"] = en.read_text(encoding="utf-8")
                try:
                    cache["en_data"] = parse_fm(split_front_matter(cache["en_text"])[0])
                except Exception:  # noqa: BLE001
                    cache["en_data"] = None
        check_file(p, rel, rep, keep, cache)
    for f, m in rep.errors:
        print(f"ERROR   {f}: {m}")
    for f, m in rep.warnings:
        print(f"WARNING {f}: {m}")
    bad = len({f for f, _ in rep.errors})
    print(f"\nSUMMARY: {len(files)} file(s), {len(rep.errors)} error(s) in {bad} file(s), "
          f"{len(rep.warnings)} warning(s), {time.time() - t0:.1f} s")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
