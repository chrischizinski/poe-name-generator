#!/usr/bin/env python3
import argparse
import json
import subprocess
import sys
import time
import urllib.request

CONFIG_PATH = "site/data/league-config.json"
BLOCKLIST_PATH = "site/data/blocked-terms.txt"
BLOCKLIST_URL = "https://raw.githubusercontent.com/LDNOOBW/List-of-Dirty-Naughty-Obscene-and-Otherwise-Bad-Words/master/en"


def fetch_json(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "poe-namer/league-config",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_text(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "poe-namer/league-config",
            "Accept": "text/plain",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def pick_poe1_league():
    url = "https://api.pathofexile.com/leagues?type=main&compact=1"
    leagues = fetch_json(url)
    excluded = {
        "Standard",
        "Hardcore",
        "Solo Self-Found",
        "Hardcore SSF",
        "Ruthless",
        "Hardcore Ruthless",
        "SSF Ruthless",
        "Hardcore SSF Ruthless",
    }
    for league in leagues:
        league_id = league.get("id")
        if league_id and league_id not in excluded:
            return league_id, "poe_api"
    return "Standard", "poe_api"


def pick_poe2_league():
    url = "https://poe.ninja/poe2/api/data/build-index-state"
    data = fetch_json(url)
    league_builds = data.get("leagueBuilds", [])
    filtered = []
    for league in league_builds:
        name = league.get("leagueName", "")
        if any(token in name for token in ["HC", "SSF", "Standard"]):
            continue
        filtered.append(league)
    if filtered:
        filtered.sort(key=lambda item: item.get("total", 0), reverse=True)
        return filtered[0]["leagueName"], "poe_ninja"
    return "Standard", "poe_ninja"


def run_command(command):
    subprocess.run(command, check=True)


def main():
    parser = argparse.ArgumentParser(description="Update league config and optionally refresh data.")
    parser.add_argument("--refresh-data", action="store_true", help="Refresh league data and update name components.")
    parser.add_argument("--poe1-target", type=int, default=25000, help="Target ladder names to collect for PoE1.")
    parser.add_argument("--poe1-sleep", type=float, default=1.25, help="Sleep between PoE1 ladder requests.")
    args = parser.parse_args()

    poe1_league, poe1_source = pick_poe1_league()
    poe2_league, poe2_source = pick_poe2_league()

    config = {
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "poe1": {"current_league": poe1_league, "source": poe1_source},
        "poe2": {"current_league": poe2_league, "source": poe2_source},
    }

    with open(CONFIG_PATH, "w") as f:
        json.dump(config, f, indent=2)

    print(f"Updated {CONFIG_PATH}")
    print(f"PoE1: {poe1_league} ({poe1_source})")
    print(f"PoE2: {poe2_league} ({poe2_source})")

    if not args.refresh_data:
        return

    print("Refreshing league data...")
    blocklist = fetch_text(BLOCKLIST_URL)
    with open(BLOCKLIST_PATH, "w") as file:
        file.write(blocklist.strip() + "\n")
    print(f"Updated {BLOCKLIST_PATH}")
    run_command(
        [
            sys.executable,
            "scripts/scrape_poe_ladder_names.py",
            "--league",
            poe1_league,
            "--target",
            str(args.poe1_target),
            "--sleep",
            str(args.poe1_sleep),
            "--out",
            "site/data/poe1_ladder_names.json",
        ]
    )
    run_command(
        [
            "node",
            "scripts/scrape_poeninja_builds.mjs",
            "--poe2",
            poe2_league,
            "--poe2-extra-league",
            "Standard",
            "--poe2-all-timeframes",
            "--out",
            "site/data/poe2_poeninja_build_names.json",
        ]
    )
    run_command(
        [
            sys.executable,
            "scripts/update_name_components.py",
            "--name-components",
            "site/data/name-components.json",
            "--poe1",
            "site/data/poe1_ladder_names.json",
            "--poe2",
            "site/data/poe2_poeninja_build_names.json",
        ]
    )
    print("League data refreshed.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Failed to update league config: {exc}", file=sys.stderr)
        sys.exit(1)
