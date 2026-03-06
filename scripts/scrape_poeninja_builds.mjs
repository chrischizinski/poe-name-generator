#!/usr/bin/env node
import fs from "fs/promises";
import os from "os";
import path from "path";
import { pathToFileURL } from "url";

const GAME_CONFIG = {
  poe1: {
    indexState: "https://poe.ninja/poe1/api/data/index-state",
    buildsBase: "https://poe.ninja/poe1/api/builds",
    classMap: null,
  },
  poe2: {
    indexState: "https://poe.ninja/poe2/api/data/index-state",
    buildsBase: "https://poe.ninja/poe2/api/builds",
    classMap: {
      0: "Witch",
      1: "Ranger",
      2: "Warrior",
      3: "Sorceress",
      4: "Huntress",
      5: "Mercenary",
      6: "Monk",
      7: "Druid",
    },
  },
};

const DECODER_ASSET_URL = "https://assets.poe.ninja/asset.EIxHTLDP.mjs";
const ASSET_IMPORT_RE = /from["']\.\/(asset\.[^"']+\.mjs)["']/g;

function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i += 1) {
    const arg = argv[i];
    if (!arg.startsWith("--")) {
      continue;
    }
    const key = arg.slice(2);
    const value = argv[i + 1] && !argv[i + 1].startsWith("--") ? argv[i + 1] : true;
    args[key] = value;
    if (value !== true) {
      i += 1;
    }
  }
  return args;
}

async function fetchJson(url) {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`Request failed: ${url} (${res.status})`);
  }
  return res.json();
}

async function fetchText(url) {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`Request failed: ${url} (${res.status})`);
  }
  return res.text();
}

async function downloadFile(url, dest) {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`Failed to download ${url} (${res.status})`);
  }
  const data = new Uint8Array(await res.arrayBuffer());
  await fs.writeFile(dest, data);
}

async function downloadAssets(entryUrl, destDir) {
  const queue = [entryUrl];
  const seen = new Set();

  while (queue.length > 0) {
    const url = queue.shift();
    if (seen.has(url)) {
      continue;
    }
    seen.add(url);

    const filename = url.split("/").pop();
    const filePath = path.join(destDir, filename);
    await downloadFile(url, filePath);

    const contents = await fs.readFile(filePath, "utf8");
    let match;
    while ((match = ASSET_IMPORT_RE.exec(contents)) !== null) {
      const importUrl = `https://assets.poe.ninja/${match[1]}`;
      if (!seen.has(importUrl)) {
        queue.push(importUrl);
      }
    }
  }
}

async function loadDecoder(tempDir) {
  await fs.mkdir(tempDir, { recursive: true });
  await downloadAssets(DECODER_ASSET_URL, tempDir);

  const entryPath = path.join(tempDir, path.basename(DECODER_ASSET_URL));
  const exportPath = entryPath.replace(/\.mjs$/, ".export.mjs");
  const contents = await fs.readFile(entryPath, "utf8");
  await fs.writeFile(exportPath, `${contents}\nexport { W as SearchResult };\n`);

  globalThis.window = {
    location: { search: "", pathname: "/" },
    history: { replaceState: () => {} },
    dispatchEvent: () => {},
    CustomEvent: class {},
  };
  globalThis.document = {};

  const moduleUrl = pathToFileURL(exportPath);
  const decoder = await import(moduleUrl.href);
  return decoder.SearchResult;
}

function normalizeLeagueName(name) {
  return name.toLowerCase().trim();
}

function findLeagueEntry(leagues, leagueName) {
  const target = normalizeLeagueName(leagueName);
  return (
    leagues.find((l) => normalizeLeagueName(l.name) === target) ||
    leagues.find((l) => normalizeLeagueName(l.name).includes(target)) ||
    leagues.find((l) => target.includes(normalizeLeagueName(l.name)))
  );
}

function pickSnapshot(snapshotVersions, leagueEntry) {
  const candidates = snapshotVersions.filter((v) => v.url === leagueEntry.url);
  if (candidates.length === 0) {
    return null;
  }
  const preferred = candidates.find((v) => v.type === "exp");
  return preferred || candidates[0];
}

function cleanName(name) {
  const cleaned = name.replace(/[^a-zA-Z_]/g, "");
  if (cleaned.length < 3 || cleaned.length > 23) {
    return null;
  }
  return cleaned;
}

function analyzePatterns(names) {
  const prefixes = new Map();
  const suffixes = new Map();
  const parts = new Map();
  const lengthBuckets = new Map();
  let underscores = 0;
  let camelCase = 0;

  for (const rawName of names) {
    const cleaned = cleanName(rawName);
    if (!cleaned) {
      continue;
    }
    if (cleaned.includes("_")) {
      underscores += 1;
    }
    const length = cleaned.length;
    const bucket = Math.floor(length / 3) * 3;
    lengthBuckets.set(bucket, (lengthBuckets.get(bucket) || 0) + 1);

    const lettersOnly = cleaned.replace(/_/g, "");
    if (lettersOnly.length >= 6) {
      for (let i = 3; i <= 5 && i < lettersOnly.length; i += 1) {
        const prefix = lettersOnly.slice(0, i).toLowerCase();
        const suffix = lettersOnly.slice(-i).toLowerCase();
        prefixes.set(prefix, (prefixes.get(prefix) || 0) + 1);
        suffixes.set(suffix, (suffixes.get(suffix) || 0) + 1);
      }
    }

    const camelParts = cleaned.split("_").flatMap((segment) => {
      const matches = segment.match(/[A-Z][a-z]+/g);
      return matches ? matches : [];
    });
    if (camelParts.length > 0) {
      camelCase += 1;
    }
    for (const part of camelParts) {
      const key = part.toLowerCase();
      if (key.length >= 3) {
        parts.set(key, (parts.get(key) || 0) + 1);
      }
    }
  }

  function topKeys(map, limit) {
    return [...map.entries()]
      .sort((a, b) => b[1] - a[1])
      .slice(0, limit)
      .map(([key]) => key);
  }

  return {
    total_cleaned: names.length,
    underscore_names: underscores,
    camelcase_names: camelCase,
    length_distribution: Object.fromEntries([...lengthBuckets.entries()].sort((a, b) => a[0] - b[0])),
    prefixes: topKeys(prefixes, 50),
    suffixes: topKeys(suffixes, 50),
    parts: topKeys(parts, 50),
  };
}

function parseTimeframes(value) {
  if (!value) {
    return [];
  }
  if (Array.isArray(value)) {
    return value;
  }
  return value
    .split(",")
    .map((label) => label.trim())
    .filter(Boolean);
}

async function fetchBuildNames(game, leagueName, SearchResult, options = {}) {
  const config = GAME_CONFIG[game];
  if (!config) {
    throw new Error(`Unknown game: ${game}`);
  }
  const indexState = await fetchJson(config.indexState);
  const leagues = [...indexState.buildLeagues, ...indexState.oldBuildLeagues];
  const leagueEntry = findLeagueEntry(leagues, leagueName);
  if (!leagueEntry) {
    throw new Error(`League not found for ${game}: ${leagueName}`);
  }

  const snapshot = pickSnapshot(indexState.snapshotVersions, leagueEntry);
  if (!snapshot) {
    throw new Error(`Snapshot not found for ${game}: ${leagueEntry.name}`);
  }

  const timeframes = parseTimeframes(options.timeframes);
  const labels =
    timeframes.length > 0 ? timeframes : snapshot.timeMachineLabels || [];
  const aggregatedNames = new Set();
  const namesByClass = new Map();
  const timeframeStats = [];

  const baseParams = new URLSearchParams({
    overview: snapshot.snapshotName,
  });
  if (snapshot.type) {
    baseParams.set("type", snapshot.type);
  }

  const requests = labels.length > 0 ? labels : [null];
  for (const label of requests) {
    const params = new URLSearchParams(baseParams);
    if (label) {
      params.set("timemachine", label);
    }
    const url = `${config.buildsBase}/${snapshot.version}/search?${params.toString()}`;
    const res = await fetch(url);
    if (!res.ok) {
      throw new Error(`Build search failed: ${url} (${res.status})`);
    }
    const buffer = new Uint8Array(await res.arrayBuffer());
    const result = SearchResult.fromBinary(buffer);
    const nameList = result.valueLists.find((list) => list.id === "name");
    const classList = result.valueLists.find((list) => list.id === "class");
    const names = nameList ? nameList.values.map((value) => value.str).filter(Boolean) : [];
    const classes = classList ? classList.values.map((value) => value.str || value.number) : [];
    names.forEach((name) => aggregatedNames.add(name));
    names.forEach((name, index) => {
      const rawClass = classes[index];
      if (rawClass === undefined) {
        return;
      }
      const mappedClass = typeof rawClass === "number"
        ? (config.classMap ? config.classMap[rawClass] : String(rawClass))
        : rawClass;
      if (!mappedClass) {
        return;
      }
      if (!namesByClass.has(mappedClass)) {
        namesByClass.set(mappedClass, []);
      }
      namesByClass.get(mappedClass).push(name);
    });
    timeframeStats.push({
      label: label || "current",
      total_characters: result.total,
      names: names.length,
    });
  }

  const classPatterns = {};
  for (const [className, classNames] of namesByClass.entries()) {
    classPatterns[className] = analyzePatterns(classNames);
  }

  return {
    league: leagueEntry.name,
    league_url: leagueEntry.url,
    snapshot_name: snapshot.snapshotName,
    snapshot_version: snapshot.version,
    total_characters: timeframeStats[0]?.total_characters || 0,
    names: [...aggregatedNames],
    names_by_class: Object.fromEntries(namesByClass.entries()),
    class_patterns: classPatterns,
    timeframes: timeframeStats,
  };
}

async function main() {
  const args = parseArgs(process.argv);
  const poe1League = args.poe1 || args.league || args.league1;
  const poe2League = args.poe2 || args.league2;
  const poe2Timeframes = parseTimeframes(args["poe2-timeframes"] || args.timeframes);
  const poe2AllTimeframes = Boolean(args["poe2-all-timeframes"]);
  const outputPath = args.out || "site/data/poeninja_build_names.json";

  if (!poe1League && !poe2League) {
    console.error("Usage: node scripts/scrape_poeninja_builds.mjs --poe1 \"Keepers\" --poe2 \"Fate of the Vaal\" [--out path]");
    process.exit(1);
  }

  const tempDir = path.join(os.tmpdir(), "poe-ninja-assets");
  const SearchResult = await loadDecoder(tempDir);

  const results = {
    scraped_at: new Date().toISOString(),
    sources: ["poe.ninja builds (protobuf)"],
    leagues: {},
  };

  if (poe1League) {
    const data = await fetchBuildNames("poe1", poe1League, SearchResult);
    results.leagues.poe1 = {
      ...data,
      patterns: analyzePatterns(data.names),
    };
  }

  if (poe2League) {
    const data = await fetchBuildNames("poe2", poe2League, SearchResult, {
      timeframes: poe2AllTimeframes ? [] : poe2Timeframes,
    });
    results.leagues.poe2 = {
      ...data,
      patterns: analyzePatterns(data.names),
    };
  }

  if (args["poe2-extra-league"]) {
    const extraLeagues = parseTimeframes(args["poe2-extra-league"]);
    results.leagues.poe2_extra = [];
    for (const league of extraLeagues) {
      const data = await fetchBuildNames("poe2", league, SearchResult, {
        timeframes: poe2AllTimeframes ? [] : poe2Timeframes,
      });
      results.leagues.poe2_extra.push({
        ...data,
        patterns: analyzePatterns(data.names),
      });
    }
  }

  await fs.writeFile(outputPath, JSON.stringify(results, null, 2));
  console.log(`Saved build name analysis to ${outputPath}`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
