#!/usr/bin/env python3
"""Validate Morrow HTML pages and local links before deployment."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import posixpath
import sys

ROOT = Path(__file__).resolve().parents[2]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.title_parts = []
        self.description = ""
        self.h1_count = 0
        self.in_title = False
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("a", "link") and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag in ("script", "img") and attrs.get("src"):
            self.links.append(attrs["src"])
        if tag == "meta" and attrs.get("name", "").lower() == "description":
            self.description = (attrs.get("content") or "").strip()
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.h1_count += 1
    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
    @property
    def title(self):
        return " ".join(" ".join(self.title_parts).split())

def main():
    pages = sorted(ROOT.rglob("*.html"))
    errors, titles, descriptions = [], set(), set()
    if not pages:
        print("FAIL: no HTML pages found")
        return 1
    for page in pages:
        rel = page.relative_to(ROOT).as_posix()
        parser = PageParser()
        parser.feed(page.read_text(encoding="utf-8"))
        if not parser.title:
            errors.append(f"{rel}: missing title")
        elif parser.title in titles:
            errors.append(f"{rel}: duplicate title")
        titles.add(parser.title)
        if not parser.description:
            errors.append(f"{rel}: missing meta description")
        elif parser.description in descriptions:
            errors.append(f"{rel}: duplicate meta description")
        descriptions.add(parser.description)
        if parser.h1_count != 1:
            errors.append(f"{rel}: expected one H1, found {parser.h1_count}")
        for href in parser.links:
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc or href.startswith("#"):
                continue
            path = unquote(parsed.path)
            if not path:
                continue
            candidate = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path))
            if path.endswith("/") or not posixpath.splitext(candidate)[1]:
                candidate = posixpath.join(candidate, "index.html")
            if not (ROOT / candidate).is_file():
                errors.append(f"{rel}: broken local path {href} -> {candidate}")
    if not (ROOT / "index.html").is_file():
        errors.append("missing root index.html")
    if errors:
        print("MORROW VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Morrow validation passed: {len(pages)} pages; unique titles and descriptions; exactly one H1 per page; all local links and assets resolve.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
