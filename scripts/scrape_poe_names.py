#!/usr/bin/env python3
"""
Script to scrape character names from multiple sources:
1. Path of Exile Ladder API
2. poe.ninja builds API

References:
- PoE API: https://www.pathofexile.com/developer/docs
- poe.ninja API: https://github.com/ayberkgezer/poe.ninja-API-Document
"""

import requests
import json
import time
import re
from collections import defaultdict

# PoE API endpoint
POE_BASE_URL = "https://api.pathofexile.com/ladders"

# poe.ninja API endpoints
POENINJA_BASE_URL = "https://poe.ninja/api/data"

# Current leagues (update as needed)
POE_LEAGUES = [
    "Affliction",
    "Standard",
    "Hardcore",
]

# Class mapping for PoE 1
POE1_CLASSES = {
    "Marauder": "Marauder",
    "Duelist": "Duelist",
    "Ranger": "Ranger",
    "Shadow": "Shadow",
    "Witch": "Witch",
    "Templar": "Templar",
    "Scion": "Scion"
}

def fetch_poe_ladder(league, offset=0, limit=200):
    """Fetch ladder data from PoE API"""
    url = f"{POE_BASE_URL}/{league}"
    params = {
        "offset": offset,
        "limit": limit,
        "ladder": 1
    }

    try:
        print(f"Fetching {league} ladder (offset {offset})...")
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching ladder: {e}")
        return None

def fetch_poeninja_builds(league="Affliction"):
    """
    Fetch character builds from poe.ninja
    Note: This fetches aggregate build data, not individual character names
    But we can extract naming patterns from build names if available
    """
    # poe.ninja builds overview endpoint (if available)
    # This is hypothetical - actual endpoint may differ
    url = f"https://poe.ninja/poe1/builds"

    try:
        print(f"Fetching poe.ninja builds for {league}...")
        # Note: poe.ninja doesn't have a documented public API for builds
        # This would need web scraping instead
        # For now, we'll return None and focus on the ladder API
        return None
    except Exception as e:
        print(f"Error fetching poe.ninja builds: {e}")
        return None

def clean_name(name):
    """Clean and validate character names"""
    if not name:
        return None

    # Remove special characters but keep letters, numbers, and underscores
    cleaned = re.sub(r'[^\w\s-]', '', name)

    # Remove extra whitespace
    cleaned = ' '.join(cleaned.split())

    # Skip very short or very long names
    if len(cleaned) < 3 or len(cleaned) > 24:
        return None

    return cleaned

def extract_names_by_class(ladder_data):
    """Extract character names organized by class"""
    names_by_class = defaultdict(set)

    if not ladder_data or 'entries' not in ladder_data:
        return names_by_class

    for entry in ladder_data['entries']:
        character = entry.get('character', {})
        name = character.get('name')
        char_class = character.get('class')

        if name and char_class and char_class in POE1_CLASSES:
            cleaned = clean_name(name)
            if cleaned:
                names_by_class[char_class].add(cleaned)

    return names_by_class

def analyze_name_patterns(names):
    """
    Analyze names to extract prefixes, suffixes, and patterns
    Uses multiple heuristics to identify name components
    """
    prefixes = defaultdict(int)
    suffixes = defaultdict(int)
    middle_parts = defaultdict(int)

    for name in names:
        # Skip names that are likely real names or too simple
        if len(name.split()) > 1:
            continue

        name_lower = name.lower()

        # Extract patterns of different lengths
        if len(name) >= 6:
            # First 3-5 characters as prefixes
            for i in range(3, min(6, len(name))):
                prefix = name_lower[:i]
                if prefix.isalpha():
                    prefixes[prefix] += 1

            # Last 3-5 characters as suffixes
            for i in range(3, min(6, len(name))):
                suffix = name_lower[-i:]
                if suffix.isalpha():
                    suffixes[suffix] += 1

        # Look for camelCase splits
        camel_parts = re.findall(r'[A-Z][a-z]+', name)
        for part in camel_parts:
            if len(part) >= 3:
                middle_parts[part.lower()] += 1

    # Sort by frequency and take top patterns
    top_prefixes = sorted(prefixes.items(), key=lambda x: x[1], reverse=True)[:50]
    top_suffixes = sorted(suffixes.items(), key=lambda x: x[1], reverse=True)[:50]

    return (
        [p[0] for p in top_prefixes],
        [s[0] for s in top_suffixes]
    )

def generate_statistics(all_names_by_class):
    """Generate statistics about collected names"""
    stats = {
        "total_names": sum(len(names) for names in all_names_by_class.values()),
        "by_class": {},
        "name_length_distribution": defaultdict(int),
        "common_patterns": {}
    }

    for char_class, names in all_names_by_class.items():
        stats["by_class"][char_class] = {
            "count": len(names),
            "avg_length": sum(len(n) for n in names) / len(names) if names else 0
        }

        # Analyze length distribution
        for name in names:
            length_bucket = (len(name) // 3) * 3  # Group by 3s
            stats["name_length_distribution"][length_bucket] += 1

    return stats

def main():
    print("=== PoE Character Name Scraper ===\n")
    print("Data sources:")
    print("1. Path of Exile Ladder API")
    print("2. poe.ninja (when available)\n")

    all_names_by_class = defaultdict(set)

    # Scrape PoE ladder
    print("\n--- Scraping PoE Ladder ---")
    for league in POE_LEAGUES:
        for offset in range(0, 1000, 200):  # Scrape first 1000 characters
            ladder_data = fetch_poe_ladder(league, offset)
            if not ladder_data:
                continue

            names = extract_names_by_class(ladder_data)
            for char_class, class_names in names.items():
                all_names_by_class[char_class].update(class_names)

            # Be nice to the API
            time.sleep(1)

        print(f"  Collected from {league}")

    # Prepare output
    output = {
        "metadata": {
            "scraped_date": time.strftime("%Y-%m-%d %H:%M:%S"),
            "sources": ["poe_ladder_api"],
            "leagues": POE_LEAGUES
        },
        "scraped_names": {
            char_class: sorted(list(names))
            for char_class, names in all_names_by_class.items()
        }
    }

    # Analyze patterns
    print("\n--- Analyzing Name Patterns ---")
    patterns = {}
    for char_class, names in all_names_by_class.items():
        print(f"  Analyzing {char_class}...")
        prefixes, suffixes = analyze_name_patterns(names)
        patterns[char_class] = {
            "prefixes": prefixes,
            "suffixes": suffixes,
            "sample_names": sorted(list(names))[:20]  # Include 20 sample names
        }

    output["patterns"] = patterns

    # Generate statistics
    stats = generate_statistics(all_names_by_class)
    output["statistics"] = stats

    # Save to file
    output_file = 'data/scraped_names.json'
    with open(output_file, 'w') as f:
        json.dump(output, f, indent=2)

    print("\n=== Scraping Complete ===")
    print(f"Total unique names collected: {stats['total_names']}")
    print(f"\nBreakdown by class:")
    for char_class, class_stats in stats['by_class'].items():
        print(f"  {char_class}: {class_stats['count']} names (avg length: {class_stats['avg_length']:.1f})")

    print(f"\nData saved to: {output_file}")
    print("\nTo use this data, integrate the patterns into data/name-components.json")

if __name__ == "__main__":
    main()
