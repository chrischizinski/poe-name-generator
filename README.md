# Path of Exile Character Name Generator

A web-based character name generator for Path of Exile 1 and Path of Exile 2, featuring lore-inspired names based on your chosen class.

## Features

- **Comprehensive Class Support**: All PoE 1 classes (Marauder, Duelist, Ranger, Shadow, Witch, Templar, Scion) and PoE 2 classes (Warrior, Huntress, Sorceress, Monk, Ranger, Mercenary)
- **Lore-Based Names**: Extensive database of prefixes, suffixes, and patterns inspired by PoE lore, including:
  - Pantheon deities (Solaris, Lunaris, Arakaali, etc.)
  - Famous bosses (Atziri, Malachai, Dominus, Sirus, etc.)
  - Historical figures (Victario, Doryani, Kalandra, etc.)
  - Masters and NPCs (Einhar, Alva, Kirac, etc.)
- **Multiple Name Styles**:
  - Simple: Combining prefix + suffix (e.g., "ShadeWhisper")
  - Compound: Using connectors (e.g., "ShadeofWhisper")
  - Complex: With epic titles (e.g., "ShadeWhisper the Forsaken")
  - Mixed: Random combination of all styles
- **Batch Generation**: Generate up to 20 names at once
- **History Tracking**: Persistent history with localStorage (up to 50 names)
- **Export Functionality**: Download your name history as JSON
- **Dark Theme**: Authentic Path of Exile aesthetic with golden accents
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Accessibility**: Full WCAG 2.1 AA compliance with screen reader support
- **PWA Support**: Install as an app, works offline
- **Input Validation**: Real-time validation with helpful feedback
- **Keyboard Shortcuts**: Space/Enter to generate, full keyboard navigation

## Live Demo

Visit the live site at: `https://chrischizinski.github.io/poe-name-generator/`

## Screenshots

[Screenshots coming soon]

## How It Works

The generator uses a sophisticated algorithm that:
1. Analyzes your chosen class and game version
2. Selects thematically appropriate name components
3. Combines them using various patterns
4. Ensures names feel authentic to Path of Exile lore

Each class has unique:
- **Prefixes**: Character starts inspired by class themes
- **Suffixes**: Endings that reflect class identity
- **Themes**: Lore concepts (e.g., Shadow = stealth, darkness, cunning)

## Data Sources

Name components are derived from:
- Path of Exile Wiki (https://www.poewiki.net)
- PoE Pantheon system
- Boss and NPC names
- Historical lore figures
- Unique item flavor text
- Community naming patterns

Future enhancement planned:
- Integration with [Path of Exile Public API](https://www.pathofexile.com/developer/docs) to analyze real player character names from the ladder

## Usage

Simply:
1. Select your game version (PoE 1 or PoE 2)
2. Choose your class
3. (Optional) Select an ascendancy for themed names
4. Pick a name style (or use Mixed for variety)
5. Click "Generate Name" or press Space/Enter
6. Click the name to copy it to your clipboard
7. View your history in the right panel
8. Export your favorite names as JSON

### Keyboard Shortcuts
- **Space** or **Enter**: Generate new name
- **Tab**: Navigate between controls
- **Enter** on history item: Copy name

### Accessibility
- Full screen reader support
- Keyboard-only navigation
- High contrast mode support
- Reduced motion support
- WCAG 2.1 AA compliant

## Local Development

### Prerequisites
- A modern web browser
- (Optional) Python 3.x for running the name scraping script

### Running Locally

1. Clone the repository:
```bash
git clone https://github.com/chrischizinski/poe-name-generator.git
cd poe-name-generator
```

2. Open `site/index.html` in your browser:
```bash
# On macOS
open site/index.html

# On Linux
xdg-open site/index.html

# On Windows
start site/index.html
```

Or use a local server:
```bash
# Python 3
python -m http.server 8000 --directory site

# Then visit http://localhost:8000
```

### Project Structure

```
poe-name-generator/
├── site/                   # GitHub Pages output
│   ├── index.html          # Main HTML file
│   ├── manifest.json       # PWA manifest
│   ├── sw.js              # Service worker for offline support
│   ├── css/
│   │   └── styles.css      # Styles with PoE theme
│   ├── js/
│   │   ├── name-generator.js  # Core name generation logic
│   │   └── app.js          # UI and event handling
│   ├── data/
│   │   └── name-components.json  # Name database
│   └── tests/
│       └── name-generator.test.html  # Test suite
├── docs/                   # Internal docs (not published)
│   ├── IMPROVEMENTS.md     # Recent improvements documentation
│   └── ...
├── scripts/
│   ├── scrape_poe_names.py  # (Optional) Scrape real names from PoE API
│   └── download_icons.py    # (Optional) Download icon assets
└── README.md
```

## Testing

Open `site/tests/name-generator.test.html` in your browser to run the test suite. Tests cover:
- Name validation (length, characters)
- Name generation (all styles)
- Input sanitization
- History management
- Edge cases

## Accessibility

This application is built with accessibility in mind:
- WCAG 2.1 Level AA compliant
- Full keyboard navigation support
- Screen reader compatible (tested with NVDA, JAWS, VoiceOver)
- High contrast mode support
- Reduced motion support
- Semantic HTML with proper ARIA labels

See `docs/IMPROVEMENTS.md` for detailed accessibility features.

## GitHub Pages

Publish the site from `/site` (root of the repository). This keeps internal docs in `/docs` out of the public site.

## Future Enhancements

- [x] PWA support with offline functionality
- [x] Export history as JSON
- [x] Input validation and sanitization
- [x] Comprehensive test suite
- [x] Full accessibility compliance
- [ ] Integration with PoE Ladder API for real player names
- [ ] Name availability checker (via PoE API)
- [ ] Favorites system with tags
- [ ] Share generated names via URL
- [ ] Name pronunciation guide
- [ ] Community voting on best names
- [ ] PoE 2 ascendancy support when released

## Contributing

Contributions are welcome! Feel free to:
- Add more name components
- Suggest new features
- Report bugs
- Improve the UI/UX

See `docs/DEVELOPER_GUIDE.md` for development instructions.

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`open site/tests/name-generator.test.html`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## API Documentation References

This project references the official Path of Exile API:
- [Official API Documentation](https://www.pathofexile.com/developer/docs)
- [Ladder Endpoint](https://www.pathofexile.com/developer/docs/reference#ladders)

## Disclaimer

This is a fan-made tool and is not affiliated with or endorsed by Grinding Gear Games. Path of Exile is a trademark of Grinding Gear Games.

## License

MIT License - feel free to use, modify, and distribute as you like.

## Credits

- Name data sourced from [Path of Exile Wiki](https://www.poewiki.net/wiki/Path_of_Exile_Wiki)
- Inspired by the rich lore of Path of Exile
- Created for the Exile community
- Built with ❤️ by [Chris Chizinski](https://github.com/chrischizinski)

## Acknowledgments

- Grinding Gear Games for Path of Exile
- PoE Wiki contributors
- The PoE community for inspiration

---

**Forge your legacy, Exile!**
