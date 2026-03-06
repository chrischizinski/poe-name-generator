#!/usr/bin/env python3
import argparse
import csv
import json
import re
from pathlib import Path
from typing import Iterable, Set

BLOCKLIST_PATH = Path("site/data/blocked-terms.txt")
NAME_COMPONENTS_PATH = Path("site/data/name-components.json")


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


def normalize_name(value: str) -> str | None:
    cleaned = re.sub(r"[^A-Za-z]", "", value)
    if not cleaned:
        return None
    return cleaned.lower()


def read_csv_names(path: Path) -> Iterable[str]:
    with path.open(newline='', errors='ignore') as f:
        reader = csv.reader(f)
        for row in reader:
            for cell in row:
                if not cell:
                    continue
                cell = cell.strip()
                if not cell:
                    continue
                # Skip header-like cells
                if len(cell) <= 2 and cell.isalpha():
                    continue
                if cell.lower() in {"male", "female", "unisex", "surname", "surnames", "house names", "city names"}:
                    continue
                yield cell


def apply_to_components(names: Set[str]) -> None:
    data = json.loads(NAME_COMPONENTS_PATH.read_text())
    for game in ("poe1", "poe2"):
        for class_name, class_data in data.get(game, {}).items():
            if not isinstance(class_data, dict):
                continue
            prefixes = set(class_data.get("prefixes", []))
            suffixes = set(class_data.get("suffixes", []))
            prefixes.update(names)
            suffixes.update(names)
            class_data["prefixes"] = sorted(prefixes)
            class_data["suffixes"] = sorted(suffixes)
    NAME_COMPONENTS_PATH.write_text(json.dumps(data, indent=2) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Parse Kismet Fantasy Name Compendium CSVs.")
    parser.add_argument("--inputs", nargs='+', required=True, help="CSV files to parse")
    parser.add_argument("--out", required=True, help="Output JSON path")
    parser.add_argument("--apply", action="store_true", help="Apply names to name-components.json")
    parser.add_argument("--min-length", type=int, default=3)
    parser.add_argument("--max-length", type=int, default=12)
    args = parser.parse_args()

    blocked_terms = load_blocklist()
    normalized = []
    raw_count = 0

    for input_path in args.inputs:
        path = Path(input_path)
        if not path.exists():
            raise SystemExit(f"Missing input: {path}")
        for value in read_csv_names(path):
            raw_count += 1
            cleaned = normalize_name(value)
            if not cleaned:
                continue
            if len(cleaned) < args.min_length or len(cleaned) > args.max_length:
                continue
            if any(block in cleaned for block in blocked_terms):
                continue
            normalized.append(cleaned)

    name_set = set(normalized)
    payload = {
        "source": "Kismet's Fantasy Name Compendium",
        "source_files": [str(Path(p).name) for p in args.inputs],
        "raw_count": raw_count,
        "normalized_count": len(name_set),
        "normalized": sorted(name_set)
    }

    out_path = Path(args.out)
    out_path.write_text(json.dumps(payload, indent=2) + "\n")

    if args.apply:
        apply_to_components(name_set)


if __name__ == "__main__":
    main()
