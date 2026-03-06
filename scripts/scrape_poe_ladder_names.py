#!/usr/bin/env python3
import argparse
import json
import time
import urllib.parse
import urllib.request
from collections import defaultdict

POE_LADDER_BASE = "https://api.pathofexile.com/ladders"


def fetch_ladder(league, offset, limit):
    params = urllib.parse.urlencode(
        {
            "offset": offset,
            "limit": limit,
            "ladder": 1,
        }
    )
    url = f"{POE_LADDER_BASE}/{urllib.parse.quote(league)}?{params}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "poe-namer/ladder-scraper",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def clean_name(name):
    if not name:
        return None
    cleaned = "".join(ch for ch in name if ch.isalpha() or ch == "_")
    if len(cleaned) < 3 or len(cleaned) > 23:
        return None
    return cleaned


def analyze_patterns(names):
    prefixes = defaultdict(int)
    suffixes = defaultdict(int)
    parts = defaultdict(int)
    length_buckets = defaultdict(int)
    underscores = 0
    camelcase = 0

    for raw_name in names:
        cleaned = clean_name(raw_name)
        if not cleaned:
            continue
        if "_" in cleaned:
            underscores += 1
        length = len(cleaned)
        length_buckets[(length // 3) * 3] += 1

        letters_only = cleaned.replace("_", "")
        if len(letters_only) >= 6:
            for i in range(3, min(6, len(letters_only)) + 1):
                prefixes[letters_only[:i].lower()] += 1
                suffixes[letters_only[-i:].lower()] += 1

        camel_parts = []
        for segment in cleaned.split("_"):
            camel_parts.extend([p for p in _camel_parts(segment) if len(p) >= 3])
        if camel_parts:
            camelcase += 1
        for part in camel_parts:
            parts[part.lower()] += 1

    def top_keys(counter, limit):
        return [
            key
            for key, _ in sorted(counter.items(), key=lambda x: x[1], reverse=True)[:limit]
        ]

    return {
        "total_cleaned": len(names),
        "underscore_names": underscores,
        "camelcase_names": camelcase,
        "length_distribution": dict(sorted(length_buckets.items())),
        "prefixes": top_keys(prefixes, 50),
        "suffixes": top_keys(suffixes, 50),
        "parts": top_keys(parts, 50),
    }


def _camel_parts(segment):
    parts = []
    current = ""
    for ch in segment:
        if ch.isupper() and current:
            parts.append(current)
            current = ch
        else:
            current += ch
    if current:
        parts.append(current)
    return parts


def scrape_ladder(league, target, limit, sleep_s):
    names = []
    names_by_class = defaultdict(list)
    offset = 0
    total_available = None

    while len(names) < target:
        data = fetch_ladder(league, offset, limit)
        entries = data.get("entries", [])
        if total_available is None:
            total_available = data.get("total")
        if not entries:
            break
        for entry in entries:
            character = entry.get("character", {})
            name = character.get("name")
            char_class = character.get("class")
            if not name or not char_class:
                continue
            names.append(name)
            names_by_class[char_class].append(name)
            if len(names) >= target:
                break
        offset += limit
        if total_available is not None and offset >= total_available:
            break
        time.sleep(sleep_s)

    return names, names_by_class, offset, total_available


def build_output(league, names, names_by_class, fetched, total_available):
    patterns = analyze_patterns(names)
    class_patterns = {
        char_class: analyze_patterns(class_names)
        for char_class, class_names in names_by_class.items()
    }
    return {
        "league": league,
        "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "requested_names": len(names),
        "fetched_entries": fetched,
        "total_available": total_available,
        "names": names,
        "patterns": patterns,
        "class_patterns": class_patterns,
    }


def main():
    parser = argparse.ArgumentParser(description="Scrape PoE ladder names for pattern analysis.")
    parser.add_argument("--league", required=True, help="League name (exact ladder league)")
    parser.add_argument("--target", type=int, default=10000, help="Target number of names")
    parser.add_argument("--limit", type=int, default=200, help="Ladder page size")
    parser.add_argument("--sleep", type=float, default=1.0, help="Sleep between requests (seconds)")
    parser.add_argument("--out", default="site/data/poe_ladder_names.json", help="Output JSON path")
    args = parser.parse_args()

    names, names_by_class, fetched, total_available = scrape_ladder(
        args.league, args.target, args.limit, args.sleep
    )
    output = build_output(args.league, names, names_by_class, fetched, total_available)

    with open(args.out, "w") as f:
        json.dump(output, f, indent=2)

    print(f"Saved ladder analysis to {args.out}")
    print(f"Collected {len(names)} names from {args.league} (fetched {fetched} entries)")


if __name__ == "__main__":
    main()
