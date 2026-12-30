#!/usr/bin/env python3
"""Refresh static/llms.txt from the English front matter.

For each llms.txt entry that links to a page of the site:
  * a "Compared with:" line is added or refreshed from `schemaMentions`
    (product names only, use-case customer pages excluded).
  * with --refresh-topics, the "Topics:" line is also rebuilt from the
    front matter `topics` (= the H2 titles of the page, checked by
    check_sources.py): generic sections and topics shared by
    BOILERPLATE_MIN_PAGES pages or more (shared blocks) are removed, at most
    MAX_TOPICS are kept; /training/ and /resources/ entries keep their
    hand-written Topics.
Everything else in llms.txt (sections, order, titles, external links) is kept.
Usage: python scripts/gen_llms.py [--refresh-topics] [--check]
"""
import glob, json, re, sys

SITE = "https://safekit.eviden.com"
LLMS = "static/llms.txt"
MAX_TOPICS = 6
BOILERPLATE_MIN_PAGES = 4   # a topic found on this many pages or more is a shared block
KEEP_TOPICS = ("/training/", "/resources/")   # hand-written Topics kept as is
TRANSL = ("ar", "de", "es", "fr", "it", "ja", "ko", "nl", "pt-br", "pt-pt", "zh-hans")
GENERIC = re.compile(r"^(table of contents|faq\b.*|sources|quick answer\b.*|.*navigation hub|"
                     r"safekit ha free trial & technical documentation)$", re.I)
NO_COMPARE = ("/use-cases/",)

def unq(s):
    s = s.strip()
    return s[1:-1] if len(s) > 1 and s[0] == s[-1] == '"' else s

def front_matter(path):
    text = open(path, encoding="utf-8").read().replace("\r", "")
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    fm = {}
    for line in (m.group(1).split("\n") if m else []):
        mm = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if mm:
            fm[mm.group(1)] = mm.group(2)
    return fm

def pages():
    out = {}
    for f in glob.glob("content/**/*.md", recursive=True):
        rel = f.replace("\\", "/")
        if rel.split("/")[1] in TRANSL:
            continue
        fm = front_matter(f)
        url = unq(fm.get("canonical", ""))
        if url:
            out[url] = fm
    return out

def raw_topics(fm):
    raw = unq(fm.get("topics", ""))
    return [t.strip() for t in raw.split(", ") if t.strip() and not GENERIC.match(t.strip())]

def boilerplate(P):
    from collections import Counter
    c = Counter()
    for fm in P.values():
        c.update(set(raw_topics(fm)))
    return {t for t, k in c.items() if k >= BOILERPLATE_MIN_PAGES}

def topics(fm, common=frozenset()):
    return [t for t in raw_topics(fm) if t not in common][:MAX_TOPICS]

def mentions(url, fm):
    if any(p in url for p in NO_COMPARE) or "schemaMentions" not in fm:
        return []
    names = []
    for x in json.loads(fm["schemaMentions"]):
        n = x["name"] if isinstance(x, dict) else str(x)
        if n not in names:
            names.append(n)
    return names

def main():
    raw = open(LLMS, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    lines = raw.replace("\r\n", "\n").split("\n")
    P = pages()
    common = boilerplate(P)
    out, i, changed = [], 0, 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        m = re.match(r"^- \[.*?\]\((.*?)\)", line)
        i += 1
        if not m:
            continue
        old = []
        while i < len(lines) and lines[i].startswith("  ") and re.match(r"^  (Topics|Compared with):", lines[i]):
            old.append(lines[i]); i += 1
        fm = P.get(m.group(1))
        if fm is None:
            out.extend(old); continue
        new = []
        refresh = "--refresh-topics" in sys.argv and not any(k in m.group(1) for k in KEEP_TOPICS)
        t = topics(fm, common) if refresh else []
        if t:
            new.append("  Topics: " + ", ".join(t))
        elif any(o.startswith("  Topics:") for o in old):
            new.append(next(o for o in old if o.startswith("  Topics:")))
        c = mentions(m.group(1), fm)
        if c:
            new.append("  Compared with: " + ", ".join(c))
        changed += new != old
        out.extend(new)
    result = nl.join(out)
    print(f"entries changed: {changed}, bytes: {len(raw.encode())} -> {len(result.encode())}")
    if "--check" in sys.argv:
        sys.exit(1 if result != raw else 0)
    open(LLMS, "w", encoding="utf-8", newline="").write(result)

if __name__ == "__main__":
    main()
