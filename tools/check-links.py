#!/usr/bin/env python3
"""Check every internal link of the built site: the page exists, and so does the #anchor.

    hugo --minify && python3 tools/check-links.py public

Links are read from href and src attributes in every HTML file. External links (other hosts,
mailto:, tel:) are not checked. Links to the site's own address (baseURL in hugo.toml) are checked
as internal. Exits with 1 and lists the broken links when there are any. Standard library only.
"""
import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if value is None:
                continue
            if name == "id" or (name == "name" and tag == "a"):
                self.ids.add(value)
            if name in ("href", "src"):
                self.links.append(value)


def base_url(root):
    config = Path(root).resolve().parent / "hugo.toml"
    if config.exists():
        match = re.search(r'^baseURL\s*=\s*"([^"]+)"', config.read_text(encoding="utf-8"), re.M)
        if match:
            return match.group(1)
    return "/"


def target_file(public, path):
    candidate = public / unquote(path).lstrip("/")
    if candidate.is_dir():
        candidate = candidate / "index.html"
    return candidate


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("public", help="the built site (Hugo's public/ folder)")
    args = parser.parse_args()
    public = Path(args.public).resolve()
    base = urlsplit(base_url(args.public))
    base_path = base.path or "/"

    pages, parsed = sorted(public.rglob("*.html")), {}

    def parse(path):
        if path not in parsed:
            page = Page()
            page.feed(path.read_text(encoding="utf-8", errors="replace"))
            parsed[path] = page
        return parsed[path]

    broken = []
    for html in pages:
        url = "/" + html.relative_to(public).as_posix()
        for link in parse(html).links:
            parts = urlsplit(urljoin(url, link))
            if parts.scheme in ("mailto", "tel", "javascript", "data"):
                continue
            if parts.netloc and parts.netloc != base.netloc:
                continue
            path = parts.path
            if parts.netloc or path.startswith(base_path):
                path = "/" + path[len(base_path):] if path.startswith(base_path) else path
            target = target_file(public, path)
            if not target.exists():
                broken.append((html.relative_to(public), link, "no such page or file"))
                continue
            fragment = unquote(parts.fragment)
            if fragment and target.suffix == ".html" and fragment not in parse(target).ids:
                broken.append((html.relative_to(public), link, f"no #{fragment} on that page"))

    for page, link, why in broken:
        print(f"{page}: {link} ({why})")
    print(f"{len(pages)} pages checked, {len(broken)} broken link(s)", file=sys.stderr)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
