#!/usr/bin/env python3
"""Check links in the built site.

Usage:
    bundle exec jekyll build
    python3 scripts/check_links.py              # internal links and assets only (fast, offline)
    python3 scripts/check_links.py --external   # also check external http(s) links

Exits with status 1 if anything is broken. Standard library only.
"""
import argparse
import concurrent.futures
import html.parser
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request

SKIP_SCHEMES = ("mailto:", "tel:", "javascript:", "data:")
# Sites that block automated requests; listed links are reported as "skipped", not broken.
SKIP_HOSTS = ("www.researchgate.net", "researchgate.net", "scholar.google.com",
              "www.linkedin.com", "rneaudio.rtve.es")


class LinkParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if a.get(key) and not (tag == "link" and a.get("rel") in ("preconnect", "dns-prefetch")):
                self.links.append(a[key])


def resolve(site, page, url):
    """Return the file an internal URL points to (or None if it is a bare anchor)."""
    path = urllib.parse.urlparse(url).path
    if not path:
        return None
    target = (site / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
    target = pathlib.Path(urllib.parse.unquote(str(target)))
    if target.is_dir() or str(path).endswith("/"):
        target = target / "index.html"
    return target


def check_external(url):
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "link-checker"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return url, r.status
    except urllib.error.HTTPError as e:
        if e.code in (403, 405, 429):  # HEAD refused or rate-limited: retry with GET
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "link-checker"})
                with urllib.request.urlopen(req, timeout=20) as r:
                    return url, r.status
            except urllib.error.HTTPError as e2:
                return url, e2.code
            except Exception as e2:
                return url, f"error: {e2.__class__.__name__}"
        return url, e.code
    except Exception as e:
        return url, f"error: {e.__class__.__name__}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("site", nargs="?", default="_site")
    ap.add_argument("--external", action="store_true")
    ap.add_argument("--base", default="https://miquelmn.github.io",
                    help="the site's own address; absolute links to it are checked as internal")
    args = ap.parse_args()
    site = pathlib.Path(args.site)
    if not site.is_dir():
        sys.exit(f"{site} not found — run `bundle exec jekyll build` first.")

    broken, external = [], {}
    pages = sorted(site.rglob("*.html"))
    for page in pages:
        p = LinkParser()
        p.feed(page.read_text(errors="ignore"))
        for url in p.links:
            if url.startswith(SKIP_SCHEMES):
                continue
            if args.base and url.startswith(args.base):
                url = url[len(args.base):] or "/"
            if url.startswith(("http://", "https://", "//")):
                external.setdefault(url if not url.startswith("//") else "https:" + url, set()).add(page)
                continue
            target = resolve(site, page, url)
            if target and not target.exists():
                broken.append((page, url))

    print(f"{len(pages)} pages, {len(external)} distinct external links")
    for page, url in broken:
        print(f"  BROKEN  {url}   (in {page.relative_to(site)})")

    if args.external:
        todo = [u for u in external if urllib.parse.urlparse(u).hostname not in SKIP_HOSTS]
        skipped = len(external) - len(todo)
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            for url, status in ex.map(check_external, todo):
                if status == 403:  # usually bot protection, not a dead link
                    print(f"  WARNING  403  {url}   (blocks automated checks — open it by hand)")
                    continue
                if not (isinstance(status, int) and status < 400):
                    pages_with = ", ".join(sorted(str(p.relative_to(site)) for p in external[url])[:3])
                    print(f"  EXTERNAL {status}  {url}   (in {pages_with})")
                    broken.append((None, url))
        print(f"  ({skipped} external links skipped: hosts that block automated checks)")

    print("OK — no broken links." if not broken else f"{len(broken)} problem(s) found.")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
