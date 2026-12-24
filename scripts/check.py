#!/usr/bin/env python3
"""Checks a built site: every internal link, anchor, picture, script and style must exist, and every page needs the basics.
usage: scripts/check.py public https://groat.docs.jaypr.io/"""
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

root, base = Path(sys.argv[1]).resolve(), sys.argv[2]
host, prefix = urlparse(base).netloc, urlparse(base).path


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.refs, self.h1, self.title, self.description, self.problems = set(), [], 0, False, False, []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.problems.append(f"id {a['id']} is used twice")
            self.ids.add(a["id"])
        self.h1 += tag == "h1"
        self.title |= tag == "title"
        self.description |= tag == "meta" and a.get("name") == "description" and bool(a.get("content"))
        if tag == "img" and not a.get("alt"):
            self.problems.append(f"picture without a description: {a.get('src')}")
        if tag == "link" and a.get("rel") == "canonical":
            return
        self.refs += [a[k] for k in ("href", "src", "data-index") if a.get(k)]
        self.refs += [x.split()[0] for x in a.get("srcset", "").split(",") if x.strip()]


pages = {f: Page(f.read_text()) for f in root.rglob("*.html")}
bad, links = [], 0
for file, page in pages.items():
    name = file.relative_to(root)
    here = urljoin(base, str(name).removesuffix("index.html"))
    bad += [f"{name}: {p}" for p in page.problems]
    if page.h1 != 1 or not page.title or not page.description:
        bad.append(f"{name}: needs one h1, a title and a description")
    for ref in page.refs:
        url = urlparse(urljoin(here, ref))
        if url.netloc != host or not url.path.startswith(prefix):
            if url.netloc == host:
                bad.append(f"{name}: {ref} leaves the site's folder")
            continue
        links += 1
        target = root / unquote(url.path[len(prefix):])
        target = target / "index.html" if target.is_dir() else target
        if not target.is_file():
            bad.append(f"{name}: {ref} does not exist")
        elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            bad.append(f"{name}: {ref} has no such section")

# The sitemap must list every page, and the feed only real ones. The feed always uses the main address.
where = {urljoin(base, str(f.relative_to(root)).removesuffix("index.html")) for f in pages if f.name == "index.html"}
listed = {u.text: u for u in ET.parse(root / "sitemap.xml").iter() if u.tag.endswith("}loc")}
bad += [f"sitemap.xml: {u} is missing" for u in where - set(listed)] + [f"sitemap.xml: {u} does not exist" for u in set(listed) - where]
items = ET.parse(root / "feed.xml").findall("channel/item")
main = ET.parse(root / "feed.xml").findtext("channel/link")
bad += [f"feed.xml: {i.findtext('link')} does not exist" for i in items if urljoin(base, i.findtext("link").removeprefix(main)) not in where]
bad += [f"feed.xml: {i.findtext('title')} has no date" for i in items if not i.findtext("pubDate")] + ([] if items else ["feed.xml: is empty"])
print("\n".join(bad) or f"{len(pages)} pages and {links} links are fine, {len(listed)} pages in the sitemap, {len(items)} in the feed")
sys.exit(bool(bad) or len(pages) < 10)
