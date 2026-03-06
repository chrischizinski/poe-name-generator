#!/usr/bin/env python3
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen

BLOCKLIST_PATH = Path("site/data/blocked-terms.txt")


def load_blocklist() -> set[str]:
    if not BLOCKLIST_PATH.exists():
        return set()
    blocked = set()
    for line in BLOCKLIST_PATH.read_text().splitlines():
        line = line.strip().lower()
        if not line or line.startswith("#"):
            continue
        blocked.add(line)
    return blocked


def extract_names(html: str) -> list[str]:
    patterns = [
        r'<a href="/name/[^\"]+"[^>]*>([^<]+)</a>',
        r'<a href="https://www\.behindthename\.com/name/[^\"]+"[^>]*>([^<]+)</a>'
    ]
    for pat in patterns:
        items = re.findall(pat, html)
        if items:
            return items
    return []


def normalize_name(name: str) -> str:
    return re.sub(r"[^A-Za-z]", "", name).lower()


def extract_pagination_links(base_url: str, html: str) -> list[str]:
    links = []
    for block in re.findall(r'<nav class="pagination".*?</nav>', html, re.S):
        for href in re.findall(r'href="([^"]+)"', block):
            absolute = urljoin(base_url, href)
            if absolute not in links:
                links.append(absolute)
    return links


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse Behind the Name HTML and extract names.")
    parser.add_argument("--input", help="Path to saved HTML file")
    parser.add_argument("--url", help="URL to fetch (e.g., https://www.behindthename.com/names/usage/mythology)")
    parser.add_argument("--out", required=True, help="Path to write JSON output")
    parser.add_argument("--crawl", action="store_true", help="Follow pagination links (URL mode only)")
    parser.add_argument("--min-length", type=int, default=3)
    parser.add_argument("--max-length", type=int, default=12)
    args = parser.parse_args()

    if not args.input and not args.url:
        raise SystemExit("Provide --input or --url")
    if args.input and args.url:
        raise SystemExit("Use only one of --input or --url")

    if args.url:
        args.url = "".join(args.url.split())

    out_path = Path(args.out)

    source_label = None
    if args.input:
        html_path = Path(args.input)
        if not html_path.exists():
            raise SystemExit(f"Input file not found: {html_path}")
        html = html_path.read_text(errors="ignore")
        source_label = html_path.name
        pages = [html]
    else:
        headers = {
            "User-Agent": "poe-namer/1.0 (local script)",
            "Accept": "text/html"
        }
        visited = set()
        to_visit = [args.url]
        pages = []
        while to_visit:
            url = to_visit.pop(0)
            if url in visited:
                continue
            visited.add(url)
            request = Request(url, headers=headers)
            with urlopen(request, timeout=30) as response:
                html = response.read().decode("utf-8", errors="ignore")
            pages.append(html)
            if args.crawl:
                for link in extract_pagination_links(args.url, html):
                    if link not in visited and link not in to_visit:
                        to_visit.append(link)
        source_label = args.url

    blocked_terms = load_blocklist()
    normalized = []
    raw_count = 0
    for html in pages:
        names = extract_names(html)
        raw_count += len(names)
        for name in names:
            cleaned = normalize_name(name)
            if not cleaned:
                continue
            if len(cleaned) < args.min_length or len(cleaned) > args.max_length:
                continue
            if any(block in cleaned for block in blocked_terms):
                continue
            normalized.append(cleaned)

    payload = {
        "source": "behindthename.com",
        "source_file": source_label,
        "raw_count": raw_count,
        "normalized_count": len(set(normalized)),
        "normalized": sorted(set(normalized))
    }

    out_path.write_text(json.dumps(payload, indent=2) + "\n")


if __name__ == "__main__":
    main()
