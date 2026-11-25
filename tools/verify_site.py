#!/usr/bin/env python3
"""Verify HTML files: parse validity and check internal links."""
import html.parser
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_FILES = []
for dirpath, _dirs, files in os.walk(os.path.join(ROOT, "site")):
    for f in files:
        if f.endswith(".html"):
            HTML_FILES.append(os.path.join(dirpath, f))

VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class HTMLChecker(html.parser.HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.errors = []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f"unexpected closing tag </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errors.append(
                f"closing </{tag}> does not match open <{self.stack[-1]}>"
            )

    def check(self):
        if self.stack:
            self.errors.append(f"unclosed tags: {', '.join(self.stack)}")
        return self.errors


def strip_code_blocks(text):
    return re.sub(r"<(?:pre|code)[^>]*>.*?</(?:pre|code)>", "", text, flags=re.S)


def find_internal_links(path):
    links = []
    with open(path, encoding="utf-8") as fh:
        text = strip_code_blocks(fh.read())
    for m in re.finditer(r'(?:href|src)=["\']([^"\']+)["\']', text):
        links.append(m.group(1))
    return links


def main():
    failures = 0
    for path in sorted(HTML_FILES):
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        checker = HTMLChecker(path)
        checker.feed(text)
        for e in checker.check():
            print(f"{rel}: HTML error: {e}")
            failures += 1

    for path in sorted(HTML_FILES):
        rel = os.path.relpath(path, ROOT)
        for link in find_internal_links(path):
            if link.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = link.split("#")[0].split("?")[0]
            if not target:
                continue
            target_path = os.path.normpath(
                os.path.join(os.path.dirname(path), target)
            )
            if not os.path.exists(target_path):
                print(f"{rel}: broken link -> {link}")
                failures += 1

    if failures:
        print(f"\n{failures} verification issue(s) found")
        sys.exit(1)
    print(
        f"OK: {len(HTML_FILES)} HTML files parsed; all internal links valid"
    )


if __name__ == "__main__":
    main()
