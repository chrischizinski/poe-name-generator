#!/usr/bin/env python3
import argparse
import csv
import json
import re
import time
from pathlib import Path
from typing import Dict, Iterable, Set

from urllib.parse import urlencode
from urllib.request import Request, urlopen


WDQS_URL = "https://query.wikidata.org/sparql"
DEFAULT_QUERY_PATH = Path("scripts/wikidata_characters.sparql")
DEFAULT_OUT = Path("site/data/literary-names.json")
DEFAULT_MAPPING = Path("site/data/literary-mapping.json")
NAME_COMPONENTS_PATH = Path("site/data/name-components.json")
ICON_CONFIG_PATH = Path("site/data/icon-config.json")
BLOCKLIST_PATH = Path("site/data/blocked-terms.txt")

GENRE_BUCKETS = {
    "fantasy": "fantasy",
    "horror": "horror",
    "science fiction": "scifi"
}

GENERIC_STOPWORDS = {
    "man", "woman", "boy", "girl", "child", "soldier", "guard", "cop",
    "officer", "doctor", "dr", "mr", "mrs", "miss", "sir", "lady",
    "king", "queen", "prince", "princess", "captain", "sergeant"
}


def load_blocklist() -> Set[str]:
    if not BLOCKLIST_PATH.exists():
        return set()
    blocked = set()
    for line in BLOCKLIST_PATH.read_text().splitlines():
        line = line.strip().lower()
        if not line or line.startswith("#"):
            continue
        blocked.add(line)
    return blocked


def sanitize_name(name: str, blocked_terms: Set[str]) -> str | None:
    if not name:
        return None
    if any(char.isdigit() for char in name) or "#" in name:
        return None
    cleaned = re.sub(r"[^A-Za-z]", "", name)
    if not cleaned:
        return None
    cleaned = cleaned.strip()
    if not cleaned.isascii():
        return None
    lowered = cleaned.lower()
    if lowered in GENERIC_STOPWORDS:
        return None
    if len(lowered) < 3 or len(lowered) > 12:
        return None
    if any(block in lowered for block in blocked_terms):
        return None
    return lowered


def fetch_wikidata_csv(query: str, timeout: int = 60) -> str:
    params = urlencode({"query": query, "format": "csv"})
    headers = {
        "Accept": "text/csv",
        "User-Agent": "poe-namer/1.0 (local script)"
    }
    request = Request(f"{WDQS_URL}?{params}", headers=headers)
    with urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8")


def build_buckets(csv_text: str, blocked_terms: Set[str]) -> Dict[str, Set[str]]:
    buckets: Dict[str, Set[str]] = {"fantasy": set(), "horror": set(), "scifi": set()}
    reader = csv.DictReader(csv_text.splitlines())
    for row in reader:
        genre = (row.get("genreLabel") or "").strip().lower()
        character = (row.get("characterLabel") or "").strip()
        bucket_key = None
        for genre_key, bucket in GENRE_BUCKETS.items():
            if genre_key in genre:
                bucket_key = bucket
                break
        if not bucket_key:
            continue
        cleaned = sanitize_name(character, blocked_terms)
        if not cleaned:
            continue
        buckets[bucket_key].add(cleaned)
    return buckets


def add_names(target: Dict, names: Iterable[str]) -> None:
    if not names:
        return
    existing = set(target.get("prefixes", []))
    merged = sorted(existing.union(names))
    target["prefixes"] = merged


def load_json(path: Path) -> Dict:
    return json.loads(path.read_text())


def write_json(path: Path, data: Dict) -> None:
    path.write_text(json.dumps(data, indent=2) + "\n")


def apply_to_name_components(buckets: Dict[str, Set[str]], mapping: Dict, icon_config: Dict) -> None:
    name_data = load_json(NAME_COMPONENTS_PATH)
    name_data.setdefault("bloodlines", {})

    shared_mapping = mapping.get("shared")
    for game, game_mapping in mapping.items():
        if game == "shared":
            continue
        if game not in name_data:
            continue
        class_map = game_mapping.get("classes", {})
        ascendancy_map = game_mapping.get("ascendancies", {})
        bloodline_bucket = game_mapping.get("bloodlines_bucket")
        game_data = name_data[game]

        for class_name, bucket_name in class_map.items():
            class_data = game_data.get(class_name)
            if not class_data:
                continue
            add_names(class_data, buckets.get(bucket_name, set()))

        for ascendancy_name, bucket_name in ascendancy_map.items():
            target = find_ascendancy(game_data, ascendancy_name)
            if not target:
                continue
            add_names(target, buckets.get(bucket_name, set()))

        if bloodline_bucket:
            bloodline_names = icon_config.get("bloodlines", {}).get(game, {}).keys()
            if bloodline_names:
                name_data["bloodlines"].setdefault(game, {})
            for bloodline_name in bloodline_names:
                entry = name_data["bloodlines"][game].setdefault(
                    bloodline_name,
                    {"themes": [bloodline_name.lower()], "prefixes": [], "suffixes": []}
                )
                add_names(entry, buckets.get(bloodline_bucket, set()))

    if shared_mapping:
        for game, game_data in name_data.items():
            if game not in ("poe1", "poe2"):
                continue
            class_map = shared_mapping.get("classes", {})
            ascendancy_map = shared_mapping.get("ascendancies", {})
            bloodline_bucket = shared_mapping.get("bloodlines_bucket")

            for class_name, bucket_name in class_map.items():
                class_data = game_data.get(class_name)
                if not class_data:
                    continue
                add_names(class_data, buckets.get(bucket_name, set()))

            for ascendancy_name, bucket_name in ascendancy_map.items():
                target = find_ascendancy(game_data, ascendancy_name)
                if not target:
                    continue
                add_names(target, buckets.get(bucket_name, set()))

            if bloodline_bucket:
                bloodline_names = icon_config.get("bloodlines", {}).get(game, {}).keys()
                if bloodline_names:
                    name_data["bloodlines"].setdefault(game, {})
                for bloodline_name in bloodline_names:
                    entry = name_data["bloodlines"][game].setdefault(
                        bloodline_name,
                        {"themes": [bloodline_name.lower()], "prefixes": [], "suffixes": []}
                    )
                    add_names(entry, buckets.get(bloodline_bucket, set()))

    write_json(NAME_COMPONENTS_PATH, name_data)


def find_ascendancy(game_data: Dict, ascendancy_name: str) -> Dict | None:
    for class_data in game_data.values():
        if not isinstance(class_data, dict):
            continue
        ascendancies = class_data.get("ascendancies", {})
        if ascendancy_name in ascendancies:
            return ascendancies[ascendancy_name]
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch Wikidata character names and apply them to name components.")
    parser.add_argument("--query", default=str(DEFAULT_QUERY_PATH), help="Path to SPARQL query file")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="Where to write the bucketed names JSON")
    parser.add_argument("--mapping", default=str(DEFAULT_MAPPING), help="Mapping file for buckets to classes/ascendancies")
    parser.add_argument("--apply", action="store_true", help="Apply bucketed names to name-components.json")
    parser.add_argument("--sleep", type=float, default=0.0, help="Seconds to sleep before querying Wikidata")
    args = parser.parse_args()

    query_path = Path(args.query)
    out_path = Path(args.out)
    mapping_path = Path(args.mapping)

    if not query_path.exists():
        raise SystemExit(f"Query file not found: {query_path}")
    if not mapping_path.exists():
        raise SystemExit(f"Mapping file not found: {mapping_path}")

    blocked_terms = load_blocklist()
    if args.sleep:
        time.sleep(args.sleep)

    query = query_path.read_text()
    csv_text = fetch_wikidata_csv(query)
    buckets = build_buckets(csv_text, blocked_terms)

    payload = {
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "source": "Wikidata (P674 character list)",
        "buckets": {bucket: sorted(names) for bucket, names in buckets.items()}
    }
    write_json(out_path, payload)

    if args.apply:
        mapping = load_json(mapping_path)
        icon_config = load_json(ICON_CONFIG_PATH) if ICON_CONFIG_PATH.exists() else {}
        apply_to_name_components(buckets, mapping, icon_config)


if __name__ == "__main__":
    main()
