# Established Name Dictionaries / Sources for Fantasy, Horror, Sci‑Fi Character Names
*(For building a PoE2-style class/ascendancy/bloodline name generator)*

Below is a curated list of **structured, established sources** you can use to build “name dictionaries” comprised of **existing character names** from **fantasy / horror / science‑fiction** literature and movies, plus a few “name-bank” style sources that are generator-friendly.

---

## A) Best “real character name dictionaries” (structured + usable)

### 1) Wikidata (recommended core source)
**What you get:** Fictional character names tied to works (books/films/games), often including genres, series membership, aliases, and universe/franchise info.

**Why it’s great:**
- Fully queryable via SPARQL
- Can export to CSV/JSON
- Easy to build buckets like `fantasy_names`, `horror_names`, `scifi_names`

**References (official / primary):**
- Wikidata Query Service (SPARQL):  
  https://query.wikidata.org/
- Wikidata property “characters” (work → characters):  
  https://www.wikidata.org/wiki/Property:P674
- Wikidata property “list of characters”:  
  https://www.wikidata.org/wiki/Property:P1085

**How you’d use it in a generator:**
- Pull: `character label`, `work label`, `genre`, `series/franchise`, `aliases`
- Create “bloodlines” from universe / series / house names where available

---

### 2) IMDb Datasets (film/TV focused, huge)
**What you get:** Large-scale film/TV metadata. Some tables contain role/character fields and can be joined with genre/title tables.

**Why it’s useful:**
- Enormous coverage of film + TV
- Official downloadable dataset bundle

**Reference (official):**
- IMDb Non-Commercial Datasets:  
  https://developer.imdb.com/non-commercial-datasets/

**Notes / gotchas:**
- Character values can be noisy (e.g., “Man #2”, “Cop”, “Young Woman”)
- Licensing: **non-commercial** and you must follow their terms

---

## B) High-volume extraction sources (good for huge pools)

### 3) Movie script datasets (IMSDb-derived / public research sets)
**What you get:** Speaker/character names extracted from scripts.

**Why it’s good:**
- Character names are often explicitly listed (speaker tags)
- Great for expanding your dictionaries once your Wikidata core is in place

**Reference:**
- Dataset listing (IMSDb-derived) via Google Dataset Search:  
  https://datasetsearch.research.google.com/search?query=Internet%20Movie%20Script%20Dataset

**Notes / gotchas:**
- Licensing varies widely by script source—verify if you plan to redistribute

---

### 4) Subtitle corpora (OpenSubtitles / OPUS)
**What you get:** Massive subtitle text corpora (tons of film dialogue).

**Use case:**
- Not a “character list” by default, but can be mined via NLP (NER) for name candidates
- Useful for statistical patterns, co-occurrence, and name frequency

**References:**
- OPUS OpenSubtitles corpus:  
  https://opus.nlpl.eu/OpenSubtitles-v2018.php
- OpenSubtitles2016 dataset release paper:  
  https://aclanthology.org/L16-1147/

**Notes / gotchas:**
- Subtitles rarely label speakers cleanly
- Best used as an “expansion source” after you have curated name lists

---

## C) Generator-friendly name banks (not always “established characters”)

These are **excellent** for expanding a generator’s variety, but they are generally **not** lists of existing film/lit character names.

### 5) FantasyNameGenerators.com
**What you get:** Massive category-based name generators (fantasy/horror/sci‑fi and more).

**Reference (site + usage notes):**
- https://www.fantasynamegenerators.com/

**Notes:**
- Great for “filler” pools (towns, bloodlines, demon names, etc.)
- Mostly synthetic names rather than canonical characters

---

### 6) donjon name generators (TTRPG style)
**What you get:** A variety of fantasy-oriented name generators useful for RPG vibes.

**Reference:**
- https://donjon.bin.sh/fantasy/name/

---

## D) Quick caution on “fictional character datasets” on Kaggle
You will find Kaggle datasets titled “fictional characters,” but many are **synthetic** or have unclear provenance.

Example:
- Synthetic Fictional Characters Dataset:  
  https://www.kaggle.com/datasets/elvinrustamov/synthetic-fictional-characters-dataset

**Recommendation:** fine for testing your pipeline, but not ideal if you specifically want names from real works.

---

## Recommended build strategy (best practical combo)

If you want:

> “Established character names from fantasy/horror/sci‑fi movies & literature, organized into dictionaries usable in a PoE2 name generator”

### ✅ Recommended approach
1. **Wikidata SPARQL** → “canonical” character dictionaries (genre-filterable)  
2. **IMDb datasets** → expand film/TV coverage (bigger volume)  
3. Optional: **Movie scripts** → extra speaker/character names

### Suggested output structure
- `fantasy.json`
- `horror.json`
- `scifi.json`
- plus a `bloodlines.json` (houses, clans, dynasties, orders)

### PoE2-flavored mapping layer (example)
- Witch / Occult: horror + dark fantasy buckets  
- Warrior: epic fantasy buckets  
- Ranger: wilderness + adventure buckets  
- Duelist / Mercenary: swashbuckler + action buckets  
- Monk: martial mystic buckets  
- Shadow / Assassin: noir + dark fantasy buckets  
- Bloodlines: houses/clans/orders (from franchise/universe labels)

---

## Next step (if you want)
If you want, I can generate:
- A **Wikidata SPARQL query** that exports character names filtered by genre
- A **Python script** that turns the export into clean JSON dictionaries
- A set of cleaning rules (dedupe, remove “Man #2”, keep aliases, etc.)

Just tell me your preferred format: **JSON**, **CSV**, or **YAML**.
