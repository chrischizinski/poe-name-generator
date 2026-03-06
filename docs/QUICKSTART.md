# Quick Start Guide

## Try It Out Locally

1. Open the project folder:
```bash
cd /Users/cchizinski2/Dev/poe_namer
```

2. Start a local server:
```bash
python3 -m http.server 8000
```

3. Open your browser and visit:
```
http://localhost:8000
```

## Using the Generator

1. **Select Game Version**: Choose between Path of Exile 1 or Path of Exile 2
2. **Pick Your Class**: Select from available classes (changes based on game version)
3. **Choose Name Style**:
   - **Mixed** (Recommended): Random combination of all styles
   - **Simple**: Basic prefix + suffix (e.g., "DarkWhisper")
   - **Compound**: With connectors (e.g., "DarkofWhisper")
   - **Complex**: Includes titles (e.g., "DarkWhisper the Forsaken")
4. **Generate**: Click "Generate Name" for one, or "Generate 10 Names" for a batch
5. **Copy**: Click any name to copy it to your clipboard

## Features

- 40+ prefixes and 30+ suffixes per class
- 100+ lore names from PoE universe
- 30+ epic titles
- History tracking
- Keyboard shortcuts (Space/Enter to generate, Ctrl+C to copy)
- Dark theme matching PoE aesthetic

## Deploy to GitHub

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions on deploying to GitHub Pages, Netlify, or Vercel.

## Optional: Scrape Real Player Names

Want to analyze real player names from PoE ladder?

```bash
# Install dependencies
pip install requests

# Run the scraper (requires active league names)
python scripts/scrape_poe_names.py
```

This will create `data/scraped_names.json` with real player names organized by class.

---

Happy name generating, Exile!
