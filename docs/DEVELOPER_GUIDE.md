# Developer Guide

## Quick Start

### Running Locally

```bash
# Clone the repository
git clone https://github.com/chrischizinski/poe-name-generator.git
cd poe-name-generator

# Serve the site directory
cd site
python -m http.server 8000

# Open http://localhost:8000 in your browser
```

### Running Tests

Open `site/tests/name-generator.test.html` in your browser to run the test suite.

## Project Structure

```
site/
├── index.html              # Main HTML (semantic, accessible)
├── manifest.json           # PWA manifest
├── sw.js                   # Service worker
├── css/
│   └── styles.css         # All styles (600+ lines)
├── js/
│   ├── name-generator.js  # Core logic (400+ lines)
│   └── app.js             # UI controller (450+ lines)
├── data/
│   └── name-components.json  # Name database
└── tests/
    └── name-generator.test.html  # Test suite
```

## Architecture

### NameGenerator Class (`name-generator.js`)

Core business logic for name generation.

**Key Methods:**
- `initialize()` - Load data from JSON
- `generateName()` - Generate a single name
- `validateName()` - Validate against PoE rules
- `sanitizeInput()` - Clean user input
- `addToHistory()` - Add to persistent history
- `exportHistory()` - Export as JSON

**Key Properties:**
- `nameData` - Loaded name components
- `history` - Array of generated names
- `MAX_LENGTH` - 23 characters (PoE limit)
- `MIN_LENGTH` - 3 characters

### App Controller (`app.js`)

UI logic and event handling.

**Key Functions:**
- `init()` - Initialize app with loading state
- `generateSingleName()` - Generate and display one name
- `generateBatch()` - Generate multiple names
- `updateHistory()` - Refresh history display
- `showError()` - Display error messages
- `showLoading()` - Show/hide loading overlay

**Key Variables:**
- `generator` - NameGenerator instance
- `currentGame` - Selected game (poe1/poe2)
- `currentClass` - Selected class
- `currentAscendancy` - Selected ascendancy

## Adding New Features

### Adding a New Class

1. Edit `site/data/name-components.json`:

```json
{
  "poe2": {
    "NewClass": {
      "themes": ["theme1", "theme2"],
      "prefixes": ["Prefix1", "Prefix2"],
      "suffixes": ["Suffix1", "Suffix2"]
    }
  }
}
```

2. Add icon to `site/data/icon-config.json` (optional):

```json
{
  "classes": {
    "poe2": {
      "NewClass": "icons/poe2/classes/NewClass.png"
    }
  }
}
```

3. No code changes needed - it's data-driven!

### Adding a New Name Style

1. Add generation method in `name-generator.js`:

```javascript
generateNewStyle(classData, useUnderscore = false) {
  const prefixes = classData.prefixes || [];
  const suffixes = classData.suffixes || [];
  // Your logic here
  return generatedName;
}
```

2. Update `generateName()` to include new style:

```javascript
if (style === 'newstyle' || (style === 'mixed' && randomStyle < 0.X)) {
  generatedName = this.generateNewStyle(classData, useUnderscoreResolved);
}
```

3. Add option to UI in `index.html`:

```html
<option value="newstyle">New Style</option>
```

### Adding Tests

Add to `site/tests/name-generator.test.html`:

```javascript
runner.test('Should do something', () => {
  const result = generator.someMethod();
  assert(result, 'Should return truthy value');
  assertEquals(result, expectedValue, 'Should match expected');
});
```

## Code Style Guidelines

### JavaScript

- Use ES6+ features (classes, arrow functions, const/let)
- No external dependencies
- Comprehensive error handling with try-catch
- Validate all user input
- Use meaningful variable names
- Add JSDoc comments for complex functions

### HTML

- Semantic HTML5 elements
- ARIA labels on all interactive elements
- Proper heading hierarchy
- Form labels associated with inputs
- Alt text for images (or role="presentation")

### CSS

- CSS custom properties for theming
- Mobile-first responsive design
- Accessibility: focus indicators, high contrast support
- Consistent naming (kebab-case)
- Organized by component

## Testing Checklist

Before committing changes:

- [ ] Run test suite - all tests pass
- [ ] Check browser console - no errors
- [ ] Test keyboard navigation
- [ ] Test with screen reader (if UI changes)
- [ ] Test on mobile device
- [ ] Test offline functionality (if relevant)
- [ ] Validate HTML (https://validator.w3.org/)
- [ ] Check accessibility (browser DevTools)

## Common Tasks

### Update Name Database

Edit `site/data/name-components.json` and add new entries to the appropriate sections.

### Change Theme Colors

Edit CSS custom properties in `site/css/styles.css`:

```css
:root {
  --color-text-accent: #ffc800;  /* Change this */
  --color-bg-primary: #010101;   /* And this */
}
```

### Adjust Validation Rules

Edit constants in `name-generator.js`:

```javascript
this.MAX_LENGTH = 23;  // PoE's limit
this.MIN_LENGTH = 3;
```

### Update Service Worker Cache

When adding new files, update `sw.js`:

```javascript
const urlsToCache = [
  '/',
  '/index.html',
  '/css/styles.css',
  '/js/name-generator.js',
  '/js/app.js',
  '/data/name-components.json',
  '/your-new-file.js'  // Add here
];
```

Also increment the cache version:

```javascript
const CACHE_NAME = 'poe-name-generator-v2';  // Increment
```

## Debugging

### Enable Verbose Logging

Add to `app.js`:

```javascript
const DEBUG = true;

function log(...args) {
  if (DEBUG) console.log('[PoE Names]', ...args);
}
```

### Test Error Handling

Temporarily break something to test error states:

```javascript
// In name-generator.js initialize()
throw new Error('Test error handling');
```

### Check Service Worker

Open DevTools → Application → Service Workers to see registration status and cache contents.

### Test Offline Mode

1. Open DevTools → Network
2. Check "Offline" checkbox
3. Reload page - should still work

## Performance Tips

### Optimize Name Generation

- Keep name component arrays reasonably sized
- Use `randomChoice()` for O(1) selection
- Avoid nested loops in generation logic

### Optimize UI Updates

- Batch DOM updates
- Use `documentFragment` for multiple insertions
- Debounce expensive operations (already done for input validation)

### Optimize Loading

- Service Worker caches everything
- Minimize JSON file size
- Use compression on server (gzip/brotli)

## Security Considerations

### Input Sanitization

Always sanitize user input:

```javascript
sanitizeInput(input) {
  return input.replace(/[^a-zA-Z]/g, '').substring(0, 12);
}
```

### XSS Prevention

- Never use `innerHTML` with user input
- Use `textContent` instead
- Validate all data from localStorage

### Safe JSON Parsing

Always wrap in try-catch:

```javascript
try {
  const data = JSON.parse(stored);
} catch (error) {
  console.warn('Invalid JSON:', error);
  return defaultValue;
}
```

## Deployment

### GitHub Pages

1. Push to `main` branch
2. Go to Settings → Pages
3. Select source: `main` branch, `/site` folder
4. Save

### Custom Domain

1. Add `CNAME` file to `site/` directory
2. Configure DNS with your provider
3. Enable HTTPS in GitHub Pages settings

### Update Service Worker

After deployment, users will get updates on next visit. To force update:

1. Increment cache version in `sw.js`
2. Deploy changes
3. Service worker will auto-update

## Troubleshooting

### Names Not Generating

- Check browser console for errors
- Verify `name-components.json` loaded correctly
- Check class selection is valid

### History Not Persisting

- Check localStorage is enabled
- Check for quota exceeded errors
- Verify `STORAGE_KEY` is consistent

### Offline Mode Not Working

- Check service worker registered successfully
- Verify all URLs in cache list are correct
- Check browser supports service workers

### Accessibility Issues

- Run Lighthouse audit in Chrome DevTools
- Test with actual screen reader
- Check ARIA labels are present
- Verify keyboard navigation works

## Resources

### Documentation
- [MDN Web Docs](https://developer.mozilla.org/)
- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [PWA Documentation](https://web.dev/progressive-web-apps/)

### Tools
- [HTML Validator](https://validator.w3.org/)
- [Lighthouse](https://developers.google.com/web/tools/lighthouse)
- [axe DevTools](https://www.deque.com/axe/devtools/)

### PoE Resources
- [Path of Exile Wiki](https://www.poewiki.net/)
- [PoE API Docs](https://www.pathofexile.com/developer/docs)
- [poe.ninja](https://poe.ninja/)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests
5. Submit a pull request

### Commit Message Format

```
type: brief description

Longer description if needed

- Bullet points for details
- Reference issues: #123
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

## License

MIT License - see LICENSE file for details.
