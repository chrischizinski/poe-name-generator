#!/usr/bin/env python3
import argparse
import json
import os

MAX_PREFIXES = 40
MAX_SUFFIXES = 40
MIN_WORD_LENGTH = 4
STOP_WORDS = {"the", "and", "from", "with", "of"}
DICT_PATHS = ["/usr/share/dict/words", "/usr/dict/words"]
BLOCKLIST_PATH = "site/data/blocked-terms.txt"


def load_json(path):
    with open(path, "r") as file:
        return json.load(file)


def save_json(path, data):
    with open(path, "w") as file:
        json.dump(data, file, indent=2)


def load_dictionary():
    for path in DICT_PATHS:
        if os.path.exists(path):
            with open(path, "r") as file:
                words = {
                    line.strip().lower()
                    for line in file
                    if line.strip().isalpha() and len(line.strip()) >= MIN_WORD_LENGTH
                }
            return words
    return None


def load_blocklist():
    if not os.path.exists(BLOCKLIST_PATH):
        return set()
    with open(BLOCKLIST_PATH, "r") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip() and not line.startswith("#")
        }


def filter_english_words(words, dictionary, blocked):
    if not dictionary:
        return []
    filtered = []
    for word in words:
        clean = "".join(ch for ch in word.lower() if ch.isalpha())
        if len(clean) < MIN_WORD_LENGTH:
            continue
        if clean in STOP_WORDS:
            continue
        if clean in blocked:
            continue
        if clean in dictionary:
            filtered.append(clean)
    return filtered


def apply_class_patterns(target, class_patterns, ascendancy_map=None):
    if not class_patterns:
        return

    merged = {}
    for class_key, patterns in class_patterns.items():
        base_class = ascendancy_map.get(class_key, class_key) if ascendancy_map else class_key
        merged.setdefault(base_class, {"prefixes": [], "suffixes": []})
        merged[base_class]["prefixes"].extend(patterns.get("prefixes", []))
        merged[base_class]["suffixes"].extend(patterns.get("suffixes", []))
        if patterns.get("parts"):
            merged[base_class].setdefault("parts", [])
            merged[base_class]["parts"].extend(patterns.get("parts", []))

    dictionary = load_dictionary()
    blocked = load_blocklist()
    for class_name, class_data in target.items():
        patterns = merged.get(class_name)
        if not patterns:
            continue
        parts = patterns.get("parts", [])
        if parts:
            filtered_parts = filter_english_words(parts, dictionary, blocked)
            filtered_parts = list(dict.fromkeys(filtered_parts))
            if filtered_parts:
                class_data["prefixes"] = filtered_parts[:MAX_PREFIXES]
                class_data["suffixes"] = filtered_parts[:MAX_SUFFIXES]
                continue

        prefixes = list(dict.fromkeys(patterns.get("prefixes", [])))
        suffixes = list(dict.fromkeys(patterns.get("suffixes", [])))
        filtered_prefixes = filter_english_words(prefixes, dictionary, blocked) or prefixes
        filtered_suffixes = filter_english_words(suffixes, dictionary, blocked) or suffixes
        if filtered_prefixes:
            class_data["prefixes"] = filtered_prefixes[:MAX_PREFIXES]
        if filtered_suffixes:
            class_data["suffixes"] = filtered_suffixes[:MAX_SUFFIXES]


def merge_poe2_patterns(poe2_payload):
    poe2_entry = poe2_payload.get("leagues", {}).get("poe2")
    extra_entries = poe2_payload.get("leagues", {}).get("poe2_extra", [])
    combined = {}

    def merge_entry(entry):
        if not entry:
            return
        for class_name, patterns in entry.get("class_patterns", {}).items():
            combined.setdefault(class_name, {"prefixes": [], "suffixes": []})
            combined[class_name]["prefixes"].extend(patterns.get("prefixes", []))
            combined[class_name]["suffixes"].extend(patterns.get("suffixes", []))

    merge_entry(poe2_entry)
    for entry in extra_entries:
        merge_entry(entry)

    deduped = {}
    for class_name, data in combined.items():
        prefixes = list(dict.fromkeys(data["prefixes"]))[:MAX_PREFIXES]
        suffixes = list(dict.fromkeys(data["suffixes"]))[:MAX_SUFFIXES]
        deduped[class_name] = {"prefixes": prefixes, "suffixes": suffixes}
    return deduped


def main():
    parser = argparse.ArgumentParser(description="Update name-components.json from scraped league patterns.")
    parser.add_argument("--name-components", default="site/data/name-components.json")
    parser.add_argument("--poe1", default="site/data/poe1_ladder_names.json")
    parser.add_argument("--poe2", default="site/data/poe2_poeninja_build_names.json")
    args = parser.parse_args()

    name_components = load_json(args.name_components)
    poe1_payload = load_json(args.poe1)
    poe2_payload = load_json(args.poe2)

    poe1_class_patterns = poe1_payload.get("class_patterns", {})
    ascendancy_map = {}
    for class_name, class_data in name_components.get("poe1", {}).items():
        for ascendancy in (class_data.get("ascendancies") or {}).keys():
            ascendancy_map[ascendancy] = class_name
    apply_class_patterns(name_components.get("poe1", {}), poe1_class_patterns, ascendancy_map)

    poe2_class_patterns = merge_poe2_patterns(poe2_payload)
    apply_class_patterns(name_components.get("poe2", {}), poe2_class_patterns)

    save_json(args.name_components, name_components)
    print(f"Updated {args.name_components}")


if __name__ == "__main__":
    main()
