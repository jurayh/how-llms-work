#!/usr/bin/env python3
"""Link inventory gate for the guide.

Checks every HTML page: unique ids, every heading carries an id, every
section/article/details is directly linkable (own id or a descendant
heading id), the deep-links block is present exactly once, and every
internal anchor link (markup hrefs plus href/link strings in inline
search and quiz data) resolves to an existing id.
"""
import glob
import os
import re
import sys
import urllib.parse
from collections import Counter
from html.parser import HTMLParser

os.chdir(os.path.expanduser("~/workspace/how-llms-work"))
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.headings = []       # (tag, id, text)
        self.blocks = []         # section/article/details elements
        self.hrefs = []
        self.stack = []
        self.current_heading = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        el = {"tag": tag, "id": d.get("id"), "children": []}
        if self.stack:
            self.stack[-1]["children"].append(el)
        if d.get("id"):
            self.ids.append(d["id"])
        if tag in ("h1", "h2", "h3", "h4"):
            self.current_heading = [tag, d.get("id"), ""]
        if tag in ("section", "article", "details"):
            self.blocks.append(el)
        if tag == "a" and d.get("href"):
            self.hrefs.append(d["href"])
        if tag not in VOID:
            self.stack.append(el)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and self.stack[-1]["tag"] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        if self.current_heading and tag == self.current_heading[0]:
            self.headings.append(tuple(self.current_heading))
            self.current_heading = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if self.current_heading:
            self.current_heading[2] += data


def block_linkable(el):
    if el["id"]:
        return True
    return any(c["tag"] in ("h1", "h2", "h3", "h4") and c["id"]
               or block_linkable(c) for c in el["children"])


def main():
    files = sorted(glob.glob("**/*.html", recursive=True))
    pages = {}
    errors = []
    total_ids = total_headings = total_links = 0
    for f in files:
        source = open(f).read()
        page = Page()
        page.feed(source)
        pages[f] = page
        total_ids += len(page.ids)
        total_headings += len(page.headings)
        dup = [i for i, c in Counter(page.ids).items() if c > 1]
        if dup:
            errors.append(f"{f}: duplicate ids {dup}")
        for tag, hid, text in page.headings:
            if not hid:
                errors.append(f"{f}: {tag} without id: {text.strip()[:60]!r}")
        for el in page.blocks:
            if not block_linkable(el):
                errors.append(f"{f}: <{el['tag']}> not directly linkable")
        if source.count('id="deep-links-script"') != 1:
            errors.append(f"{f}: deep-links block missing or duplicated")
        # Inline data links: search index, timescale, quiz pointers.
        for m in re.finditer(r'''(?:href|link)\s*:\s*"([^"]+)"''', source):
            page.hrefs.append(m.group(1))
        for m in re.finditer(r'''\["[^"]*","[^"]*","([^"]+)"''', source):
            page.hrefs.append(m.group(1))

    for f, page in pages.items():
        for href in page.hrefs:
            if href.startswith(("http://", "https://", "mailto:",
                                "javascript:", "data:")):
                continue
            if "'" in href or "+" in href or "{" in href:
                continue  # JS template fragment, not a literal link
            url = urllib.parse.urlsplit(href)
            if not url.fragment:
                continue
            total_links += 1
            if url.path:
                target = os.path.normpath(
                    os.path.join(os.path.dirname(f),
                                 urllib.parse.unquote(url.path)))
                if os.path.isdir(target) or target == ".":
                    target = os.path.normpath(os.path.join(target, "index.html"))
            else:
                target = f
            target_page = pages.get(target)
            frag = urllib.parse.unquote(url.fragment)
            if target_page is None:
                errors.append(f"{f}: link {href!r} -> missing page {target}")
            elif frag not in target_page.ids:
                errors.append(f"{f}: link {href!r} -> no id #{frag} in {target}")

    print(f"pages {len(files)}  ids {total_ids}  headings {total_headings}  "
          f"internal anchor links checked {total_links}")
    if errors:
        print(f"FAIL {len(errors)} problems")
        for e in errors[:80]:
            print(" ", e)
        return 1
    print("OK link inventory clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
