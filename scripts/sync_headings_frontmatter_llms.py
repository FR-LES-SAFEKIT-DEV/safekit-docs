"""Synchronize Markdown H2 headings with the topics and hashpart front matter,
and the H1, H2 and schemaMentions of English pages with static/llms.txt.

Usage (from the repository root):
    python scripts/sync_headings_frontmatter_llms.py                  # apply (default)
    python scripts/sync_headings_frontmatter_llms.py --dry-run        # simulate, write nothing
    python scripts/sync_headings_frontmatter_llms.py --dry-run --diff # simulate, show old/new lines
    python scripts/sync_headings_frontmatter_llms.py content/fr/solutions   # files or folders only
    python scripts/sync_headings_frontmatter_llms.py --llms-only      # llms.txt only
    python scripts/sync_headings_frontmatter_llms.py --no-llms        # front matter only

H2 headings from Markdown expanded by expand_all_shortcodes.py become
topics (always separated by ", ", in every language) and matching hashpart
anchor IDs immediately below topics. The expander's shortcode exclusions apply.
Commas in H2 titles are replaced by spaces. No other field is read or written:
title is never touched. Files are written unless --dry-run is given.

static/llms.txt, for each link "- [text](https://safekit.eviden.com/<page>/)" to an
English page (matched by its canonical URL, else by its path under content/):
  * the text between [ and ] becomes the first H1 of the page;
  * only for solution pages (category "solutions") whose H2 are all written in the
    page itself, with no H2 coming from shortcodes (e.g. the rebuilt database
    pages): the "  Topics:" line below the link becomes those H2, without generic
    headings (Related pages…, see LLMS_SKIPPED_TOPICS). A missing Topics line is
    added. The Topics and Compared with lines of all other pages are curated by
    hand and kept;
  * an existing "  Compared with:" line becomes the names of schemaMentions, without
    the names also listed in schemaApplications. If the page has no such name, the
    line is kept. A missing Compared with line is never added (schemaMentions can
    also list customers).
URLs, text after the link and other lines are never modified. Links to PDFs,
GitHub or pages without an English H1 are left unchanged. When files or folders
are given, only the entries of those English pages are updated.
"""
import argparse
import html
import json
import re
import tempfile
from pathlib import Path

from expand_all_shortcodes import expand_file

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SHORTCODES = ROOT / "layouts" / "shortcodes"
FRONT_MATTER_FIELD = re.compile(r"^(topics|haspart|hashpart)\s*:")
HEADING = re.compile(r"^[ \t]{0,3}(#{1,6})(?:[ \t]+|$)(.*?)\s*$")
FENCE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})")
EXPLICIT_ID = re.compile(r"\s*\{#([^\s}]+)[^}]*\}\s*$")
UNEXPANDED_SHORTCODE = re.compile(r"\{\{[%<]\s*[\w-]+")
LLMS = ROOT / "static" / "llms.txt"
SITE = "https://safekit.eviden.com"
LLMS_LINK = re.compile(r"^(- \[)(.*?)(\]\(" + re.escape(SITE) + r")(/[^)\s]*)(\).*)$")
CANONICAL = re.compile(r"^canonical\s*:\s*[\"']?(.*?)[\"']?\s*$")
# Generic H2 (shortcodes, page templates) never listed in llms.txt Topics
LLMS_SKIPPED_ANCHORS = {"related-pages", "hub"}
LLMS_SKIPPED_TOPICS = {
    "explore safekit", "related pages", "table of contents", "table of content",
    "watch the video", "overview", "what you will learn", "video chapters", "download the material",
    "safekit high availability: key benefits", "safekit high availability limitations",
    "comparison: safekit vs. other clustering solutions", "video guide: configuring a safekit mirror cluster",
}
SCHEMA_FIELD = re.compile(r"^(schemaMentions|schemaApplications|topics|hashpart|category)\s*:\s*(.*?)\s*$")
TRANSLATIONS = ("ar", "de", "es", "fr", "it", "ja", "ko", "nl", "pt-br", "pt-pt", "zh-hans")


def yaml_string(value):
    return json.dumps(value, ensure_ascii=False)


def clean_heading(value):
    value = re.sub(r"\s*\{#[^}]+\}\s*$", "", value)
    value = re.sub(r"\s+#+\s*$", "", value)
    value = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
    value = re.sub(r"`+([^`]+)`+", r"\1", value)
    value = re.sub(r"(?<!\\)(?:\*\*|__|~~|\*|_)", "", value)
    value = re.sub(r"<[^>]*>", "", value)
    return html.unescape(value).strip()


EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]")


def clean_topic(value):
    value = EMOJI.sub("", value)
    return re.sub(r"\s+", " ", value.replace(",", " ")).strip()


def auto_hashpart(value):
    slug = []
    for char in value.lower():
        if char.isspace():
            slug.append("-")
        elif char.isalnum() or char in "-_":
            slug.append(char)
    return "".join(slug).strip("-")


def extract_headings(lines):
    headings = {2: []}
    fence_char = None
    fence_size = 0

    for line in lines:
        fence = FENCE.match(line)
        if fence:
            marker = fence.group(1)
            if fence_char is None:
                fence_char, fence_size = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_size:
                fence_char, fence_size = None, 0
            continue
        if fence_char is not None:
            continue

        match = HEADING.match(line)
        if match and len(match.group(1)) in headings:
            raw_heading = match.group(2)
            text = clean_heading(raw_heading)
            if text:
                explicit_id = EXPLICIT_ID.search(raw_heading)
                hashpart = explicit_id.group(1) if explicit_id else auto_hashpart(text)
                headings[2].append((text, hashpart))

    return headings


def update_file(path, write, expanded_path):
    raw = path.read_bytes().decode("utf-8")
    has_bom = raw.startswith("\ufeff")
    text = raw[1:] if has_bom else raw
    newline = "\r\n" if "\r\n" in text else "\n"
    lines = text.splitlines(keepends=True)

    def line_text(line):
        return line.rstrip("\r\n")

    if not lines or line_text(lines[0]).strip() != "---":
        return "no front matter", False, []

    end = next(
        (i for i in range(1, len(lines)) if line_text(lines[i]).strip() == "---"),
        None,
    )
    if end is None:
        return "unclosed front matter", False, []

    expand_file(path, expanded_path, SHORTCODES)
    expanded_lines = expanded_path.read_text(encoding="utf-8").splitlines()
    expanded_end = next(
        (i for i in range(1, len(expanded_lines)) if expanded_lines[i].strip() == "---"),
        None,
    )
    if not expanded_lines or expanded_lines[0].strip() != "---" or expanded_end is None:
        raise ValueError(f"{path}: expanded Markdown has no valid front matter")
    expanded_body = expanded_lines[expanded_end + 1 :]
    if any(UNEXPANDED_SHORTCODE.search(line) for line in expanded_body):
        raise ValueError(f"{path}: unexpanded shortcode in generated Markdown")
    headings = extract_headings(expanded_body)[2]
    if any("{{" in text or "}}" in text for text, _ in headings):
        raise ValueError(f"{path}: unresolved template expression in heading")
    if any(not anchor or "," in anchor for _, anchor in headings):
        raise ValueError(f"{path}: empty or invalid H2 anchor")
    topics = ", ".join(clean_topic(topic) for topic, _ in headings)
    hashparts = ", ".join(hashpart for _, hashpart in headings)

    fields = {}
    for i in range(1, end):
        match = FRONT_MATTER_FIELD.match(line_text(lines[i]))
        if match:
            field = match.group(1)
            field = "hashpart" if field in {"haspart", "hashpart"} else field
            if field not in fields:
                fields[field] = i

    replacements = {}
    if headings:
        replacements["topics"] = f"topics: {yaml_string(topics)}"
        replacements["hashpart"] = f"hashpart: {yaml_string(hashparts)}"

    changed = False
    diffs = []
    updated = list(lines)
    insertions = []
    for field, value in replacements.items():
        if field in fields:
            index = fields[field]
            ending = "\r\n" if updated[index].endswith("\r\n") else (
                "\n" if updated[index].endswith("\n") else ""
            )
            if line_text(updated[index]) != value:
                diffs.append((line_text(updated[index]), value))
                updated[index] = value + ending
                changed = True
        else:
            diffs.append((None, value))
            insertions.append(value)
            changed = True

    if insertions:
        insert_at = fields.get("topics", end - 1) + 1
        updated[insert_at:insert_at] = [value + newline for value in insertions]

    updated_end = next(
        (i for i in range(1, len(updated)) if line_text(updated[i]).strip() == "---"),
        None,
    )
    updated_fields = {}
    if updated_end is not None:
        for i in range(1, updated_end):
            match = FRONT_MATTER_FIELD.match(line_text(updated[i]))
            if match:
                field = match.group(1)
                field = "hashpart" if field in {"haspart", "hashpart"} else field
                updated_fields.setdefault(field, i)

    if "topics" in updated_fields and "hashpart" in updated_fields:
        topics_index = updated_fields["topics"]
        hashpart_index = updated_fields["hashpart"]
        if hashpart_index != topics_index + 1:
            hashpart_line = updated.pop(hashpart_index)
            if hashpart_index < topics_index:
                topics_index -= 1
            updated.insert(topics_index + 1, hashpart_line)
            diffs.append(("hashpart: (moved under topics)", line_text(hashpart_line)))
            changed = True

    if changed and write:
        output = "".join(updated)
        if has_bom:
            output = "\ufeff" + output
        path.write_bytes(output.encode("utf-8"))

    return ("updated" if changed else "unchanged"), not headings, diffs


def first_h1(lines):
    fence_char = None
    fence_size = 0
    for line in lines:
        fence = FENCE.match(line)
        if fence:
            marker = fence.group(1)
            if fence_char is None:
                fence_char, fence_size = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_size:
                fence_char, fence_size = None, 0
            continue
        if fence_char is not None:
            continue
        match = HEADING.match(line)
        if match and len(match.group(1)) == 1:
            raw_heading = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", match.group(2))  # drop images and their alt text
            raw_heading = re.sub(r"<img\b[^>]*>", "", raw_heading, flags=re.IGNORECASE)
            text = re.sub(r"\s+", " ", clean_heading(raw_heading)).strip()
            if text:
                return text
    return None


def normalize_url_path(value):
    value = value.strip()
    if value.startswith(SITE):
        value = value[len(SITE):]
    value = value.split("#")[0].split("?")[0]
    if not value.startswith("/"):
        value = "/" + value
    return value if value.endswith("/") else value + "/"


def english_page_h1(path):
    """Return (url path, first H1, own H2 topics, compared names) of an English page, or None."""
    try:
        rel = path.relative_to(CONTENT)
    except ValueError:
        return None
    if rel.parts and rel.parts[0] in TRANSLATIONS:
        return None
    lines = path.read_bytes().decode("utf-8").lstrip("\ufeff").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None
    url = None
    schema = {}
    for line in lines[1:end]:
        match = CANONICAL.match(line)
        if match and match.group(1) and url is None:
            url = normalize_url_path(match.group(1))
        match = SCHEMA_FIELD.match(line)
        if match:
            try:
                schema[match.group(1)] = json.loads(match.group(2))
            except ValueError:
                schema[match.group(1)] = []
    if url is None:
        parts = list(rel.with_suffix("").parts)
        if parts and parts[-1] in {"_index", "index"}:
            parts = parts[:-1]
        url = "/" + "/".join(parts) + ("/" if parts else "")
    h1 = first_h1(lines[end + 1 :])
    if not h1:
        return None
    names = [x.strip() for x in str(schema.get("topics") or "").split(", ")]
    anchors = [x.strip() for x in str(schema.get("hashpart") or "").split(", ")]
    if len(anchors) != len(names):
        anchors = [""] * len(names)
    topics = [name for name, anchor in zip(names, anchors)
              if name and anchor not in LLMS_SKIPPED_ANCHORS and name.lower() not in LLMS_SKIPPED_TOPICS]
    own = [clean_topic(text) for text, anchor in extract_headings(lines[end + 1 :])[2]
           if anchor not in LLMS_SKIPPED_ANCHORS and clean_topic(text).lower() not in LLMS_SKIPPED_TOPICS]
    # Only solution pages whose H2 are all written in the page itself (no H2 from
    # shortcodes) are synchronized; curated llms.txt entries of other pages are kept.
    if schema.get("category") != "solutions" or not own or own != topics:
        return url, h1, None, None
    apps = {str(name).strip().lower() for name in schema.get("schemaApplications", []) or []}
    compared = []
    for item in schema.get("schemaMentions", []) or []:
        name = str(item.get("name", "") if isinstance(item, dict) else item).strip()
        if name and name.lower() not in apps and name not in compared:
            compared.append(name.replace(",", " "))
    return url, h1, topics, compared


def sync_llms(files, write, show_diff):
    if not LLMS.exists():
        print("llms.txt: static/llms.txt not found (skipped)")
        return
    pages = {}
    for path in files:
        found = english_page_h1(path)
        if found:
            pages.setdefault(found[0], found[1:])

    raw = LLMS.read_bytes().decode("utf-8")
    has_bom = raw.startswith("\ufeff")
    text = raw[1:] if has_bom else raw
    lines = text.splitlines(keepends=True)
    newline = "\r\n" if "\r\n" in text else "\n"
    stats = {"updated": 0, "unchanged": 0, "no matching page": 0}
    block_stats = {"Topics updated": 0, "Topics added": 0, "Compared with updated": 0,
                   "Compared with added": 0, "kept (no specific topic)": 0,
                   "kept (curated entry)": 0}
    skipped = []
    blocks = []
    for i, line in enumerate(lines):
        body = line.rstrip("\r\n")
        match = LLMS_LINK.match(body)
        if not match:
            continue
        url = normalize_url_path(match.group(4))
        page = pages.get(url)
        h1 = page[0] if page else None
        if h1 is None:
            stats["no matching page"] += 1
            if show_diff:
                print(f"## static/llms.txt:{i + 1} {url} (no English page with an H1, kept)")
            continue
        blocks.append((i, url, page))
        if "[" in h1 or "]" in h1:
            skipped.append(f"H1 contains [ or ], link kept: {url}")
            continue
        if match.group(2) == h1:
            stats["unchanged"] += 1
            continue
        lines[i] = match.group(1) + h1 + match.group(3) + match.group(4) + match.group(5) + line[len(body):]
        stats["updated"] += 1
        if show_diff:
            print(f"## static/llms.txt:{i + 1} {url}")
            print(f"- {match.group(2)[:160]}")
            print(f"+ {h1[:160]}")

    # Topics / Compared with lines, from the last link upwards so that insertions keep indexes valid
    for i, url, (h1, topics, compared) in reversed(blocks):
        if topics is None:
            block_stats["kept (curated entry)"] += 1
            continue
        j = i + 1
        found = {}
        while j < len(lines) and lines[j].startswith("  ") and not lines[j].startswith("  - "):
            body = lines[j].rstrip("\r\n")
            for key in ("Topics", "Compared with"):
                if body.startswith(f"  {key}:"):
                    found.setdefault(key, j)
            j += 1
        wanted = {}
        if topics:
            wanted["Topics"] = "  Topics: " + ", ".join(topics)
        else:
            block_stats["kept (no specific topic)"] += 1
        if compared and "Compared with" in found:
            wanted["Compared with"] = "  Compared with: " + ", ".join(compared)
        inserts = []
        for key in ("Topics", "Compared with"):
            if key not in wanted:
                continue
            if key in found:
                k = found[key]
                old = lines[k].rstrip("\r\n")
                if old != wanted[key]:
                    lines[k] = wanted[key] + lines[k][len(old):]
                    block_stats[f"{key} updated"] += 1
                    if show_diff:
                        print(f"## static/llms.txt:{k + 1} {url}")
                        print(f"- {old[:200]}")
                        print(f"+ {wanted[key][:200]}")
            else:
                inserts.append(key)
        for key in inserts:
            if key == "Topics":
                at = i + 1
            else:
                at = (found["Topics"] + 1) if "Topics" in found else i + 1 + (1 if "Topics" in inserts else 0)
            lines.insert(at, wanted[key] + newline)
            if key == "Topics":
                found = {k2: v + 1 for k2, v in found.items()}
                found["Topics"] = at
            block_stats[f"{key} added"] += 1
            if show_diff:
                print(f"## static/llms.txt:{at + 1} {url}")
                print(f"+ {wanted[key][:200]}")

    if (stats["updated"] or any(block_stats[k] for k in block_stats if "kept" not in k)) and write:
        output = "".join(lines)
        if has_bom:
            output = "\ufeff" + output
        LLMS.write_bytes(output.encode("utf-8"))

    print(("llms.txt APPLIED" if write else "llms.txt DRY RUN") + ":")
    for status, count in stats.items():
        print(f"  {status}: {count}")
    for status, count in block_stats.items():
        print(f"  {status}: {count}")
    for message in skipped:
        print(f"  {message}")


def collect_files(targets):
    if not targets:
        return sorted(CONTENT.rglob("*.md"))
    files = set()
    for target in targets:
        path = Path(target)
        if not path.is_absolute():
            path = Path.cwd() / path
        path = path.resolve()
        if path.is_dir():
            files.update(path.rglob("*.md"))
        elif path.is_file():
            files.add(path)
        else:
            raise SystemExit(f"Not found: {target}")
    return sorted(files)


def display_path(path):
    try:
        return path.relative_to(ROOT)
    except ValueError:
        return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", help="Markdown files or folders (default: content/)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="show changes without writing")
    mode.add_argument("--write", action="store_true", help="apply changes (default, kept for compatibility)")
    parser.add_argument("--diff", action="store_true", help="show old and new lines of each modified file")
    llms = parser.add_mutually_exclusive_group()
    llms.add_argument("--no-llms", action="store_true", help="do not update static/llms.txt")
    llms.add_argument("--llms-only", action="store_true",
                      help="only update static/llms.txt, leave the front matter untouched")
    args = parser.parse_args()
    write = not args.dry_run

    stats = {}
    missing_h2 = []
    errors = []

    files = collect_files(args.paths)
    with tempfile.TemporaryDirectory(prefix="safekit-headings-") as temp_dir:
        expanded_path = Path(temp_dir) / "expanded.md"
        for path in ([] if args.llms_only else files):
            status, no_h2, diffs = update_file(path, write, expanded_path)
            stats[status] = stats.get(status, 0) + 1
            if no_h2:
                missing_h2.append(display_path(path))
            if status in {"no front matter", "unclosed front matter"}:
                errors.append((display_path(path), status))
            if args.diff and diffs:
                print(f"## {display_path(path)}")
                for old, new in diffs:
                    if old is not None:
                        print(f"- {old[:160]}")
                    print(f"+ {new[:160]}")

    if not args.llms_only:
        print(("APPLIED" if write else "DRY RUN") + f": {sum(stats.values())} files")
        for status, count in sorted(stats.items()):
            print(f"  {status}: {count}")
        print(f"  pages without H2 (topics kept): {len(missing_h2)}")
        for path, error in errors:
            print(f"  {error}: {path}")
    if not args.no_llms:
        sync_llms(files, write, args.diff)
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
