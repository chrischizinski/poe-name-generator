# Repository Guidelines

## Project Structure & Module Organization
- `index.html` hosts the single-page UI.
- `css/styles.css` contains the PoE-themed styles.
- `js/name-generator.js` holds generation + validation logic; `js/app.js` wires UI events.
- `data/name-components.json` is the source of prefixes, suffixes, titles, and themes.
- `scripts/` includes optional tooling (e.g., `scrape_poe_names.py`).
- `logs/` is used for generated artifacts or local scratch output.

## Build, Test, and Development Commands
- `python3 -m http.server 8000` starts a static server for local use at `http://localhost:8000`.
- `open index.html` (macOS) opens the app directly without a server.
- `pip install requests` installs the scraper dependency.
- `python scripts/scrape_poe_names.py` pulls real player names into `data/scraped_names.json`.

## Coding Style & Naming Conventions
- Use 2-space indentation in HTML/CSS/JS; keep semicolons in JS.
- Class names are PascalCase (e.g., `NameGenerator`); variables/functions are camelCase.
- Keep data keys and filenames lowercase with hyphens (e.g., `name-components.json`).
- Prefer small, focused functions; avoid introducing new dependencies for the static site.

## Testing Guidelines
- No automated test framework is configured.
- Manual checks: load the page, generate single/batch names, copy to clipboard, validate length.
- If you add tests, document the runner and expected location (e.g., `tests/`).

## Commit & Pull Request Guidelines
- Recent commits use short, imperative summaries and sometimes conventional prefixes
  (e.g., `chore(snapshot): ...`). Follow that pattern when possible.
- PRs should include: concise summary, testing notes, and screenshots for UI changes.
- Link related issues or feature requests when applicable.

## Data & Content Notes
- Keep names PoE-compliant: letters and underscores only; 3–23 chars.
- Update `NAMING_RULES.md` if validation rules change, and keep them in sync with logic.
