#!/usr/bin/env python3
"""Side menu: rebuilds the page sections (SECTIONS in assets/site.js) from the pages themselves.

Run it after adding, renaming or moving a heading on any page of the menu
(tools/gallery.py runs it by itself).
Usage (from the site repo root):  python3 tools/menu.py

What it reads:
  - every page listed in TREE and MORE in assets/site.js, except the dashboards (lock:1) and the guide (guide:1);
  - a page with a contents list (<ul class="toc">, chapters in <p class="toc-title">): the list gives
    the order and the names; <h3> headings go under their <h2>. Links to other pages are left out:
    those pages have their own line in the menu;
  - any other page: its <h2> and <h3> headings.
A heading without an id gets one, written into the page.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_JS = ROOT / "assets" / "site.js"
SKIP = {"Steps"}  # headings that mean nothing outside their page

HEADING = re.compile(r"<h([23])\b([^>]*)>(.*?)</h\1>", re.S)
ID = re.compile(r'\bid="([^"]+)"')


def text(fragment):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def slug(title):
    title = re.sub(r"^[\d.]+\s+", "", title).replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def add_ids(page):
    """Gives every <h2>/<h3> an id, unless it opens a <section> that has one."""
    used, parent = set(ID.findall(page)), ""

    def fix(m):
        nonlocal parent
        level, attrs, title = m.group(1), m.group(2), text(m.group(3))
        if ID.search(attrs) or title in SKIP or section_id(page, m.start()):
            new = m.group(0)
            own = ID.search(attrs)
            name = own.group(1) if own else ""
        else:
            name = slug(title)
            if name in used and level == "3" and parent:
                name = f"{parent}-{name}"
            base, n = name, 2
            while name in used:
                name, n = f"{base}-{n}", n + 1
            used.add(name)
            new = f'<h{level} id="{name}"{attrs}>{m.group(3)}</h{level}>'
        if level == "2":
            parent = name
        return new

    return HEADING.sub(fix, page)


def section_id(page, at):
    m = re.search(r'<section\b[^>]*\bid="([^"]+)"[^>]*>\s*$', page[:at])
    return m.group(1) if m else None


def headings(page):
    """[(level, id, title)] in page order."""
    out = []
    for m in HEADING.finditer(page):
        own = ID.search(m.group(2))
        name = own.group(1) if own else section_id(page, m.start())
        if name and text(m.group(3)) not in SKIP:
            out.append((int(m.group(1)), name, text(m.group(3))))
    return out


def contents(page):
    """The page's own contents list as nodes [title, id, children], or [] when it has none."""
    roots, chapter = [], None
    for m in re.finditer(r'<p class="toc-title[^"]*">(.*?)</p>|<ul class="toc">(.*?)</ul>', page, re.S):
        if m.group(1):
            link = re.search(r'href="#([^"]+)"', m.group(1))
            chapter = [text(m.group(1)), link.group(1) if link else "", []]
            roots.append(chapter)
            continue
        for li in re.findall(r"<li>(.*?)</li>", m.group(2), re.S):
            links = [[text(t), a, []] for a, t in re.findall(r'<a href="#([^"]+)">(.*?)</a>', li, re.S)]
            if links:
                links[0][2] = [[t[:1].upper() + t[1:], a, c] for t, a, c in links[1:]]
                (chapter[2] if chapter else roots).append(links[0])
    return roots


def walk(nodes):
    for n in nodes:
        yield n
        yield from walk(n[2])


def sections(url, page):
    nodes = contents(page)
    known = {n[1]: n for n in walk(nodes)}
    has_contents, parent, before = bool(nodes), None, None
    for level, name, title in headings(page):
        node = known.get(name)
        if level == 2:
            if not node and has_contents:
                print(f"  {url}: “{title}” is not in the page's contents list, left out", file=sys.stderr)
            elif not node:
                node = known[name] = [title, name, []]
                nodes.append(node)
            parent, before = node, None
            continue
        if not node and parent:
            node = known[name] = [title, name, []]
            siblings = parent[2]
            siblings.insert(siblings.index(before) + 1 if before in siblings else len(siblings), node)
        before = node
    ids = set(ID.findall(page))
    for title, name, _ in walk(nodes):
        if name and name not in ids:
            sys.exit(f"{url}: “{title}” links to #{name}, which is not on the page")
    return nodes


def compact(node):
    title, name, children = node
    return [title, name, [compact(c) for c in children]] if children else [title, name]


def main():
    js = SITE_JS.read_text(encoding="utf-8")
    menu = js[js.index("const TREE"):js.index("const LOCK")]
    lines = []
    for url, rest in re.findall(r'\{t:"[^"]*",u:"([^"#]+)"([^}]*)\}', menu):
        if "lock:1" in rest or "guide:1" in rest:  # the guide has contents of its own (tools/book.py)
            continue
        file = ROOT / url.strip("/") / "index.html"
        old = file.read_text(encoding="utf-8")
        page = add_ids(old)
        if page != old:
            file.write_text(page, encoding="utf-8")
            print(f"{url}: ids added")
        nodes = sections(url, page)
        if nodes:
            rows = ",\n".join("    " + json.dumps(compact(n), ensure_ascii=False, separators=(",", ":")) for n in nodes)
            lines.append(f"  {json.dumps(url)}:[\n{rows}\n  ]")
        print(f"{url}: {sum(1 for _ in walk(nodes))} links")
    block = "/* SECTIONS:begin */\nconst SECTIONS = {\n" + ",\n".join(lines) + "\n};\n/* SECTIONS:end */"
    js, n = re.subn(r"/\* SECTIONS:begin \*/.*?/\* SECTIONS:end \*/", lambda _: block, js, flags=re.S)
    if n != 1:
        sys.exit("assets/site.js: the SECTIONS block was not found")
    SITE_JS.write_text(js, encoding="utf-8")


if __name__ == "__main__":
    main()
