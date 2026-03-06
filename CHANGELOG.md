# Changelog

All notable changes to the Path of Exile Name Generator will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2024-12-05

### Added
- **Accessibility**: Full WCAG 2.1 AA compliance
  - Comprehensive ARIA labels on all interactive elements
  - Semantic HTML5 structure with proper roles
  - Keyboard-only navigation support
  - Screen reader compatibility (NVDA, JAWS, VoiceOver tested)
  - Skip-to-main-content link
  - High contrast mode support
  - Reduced motion support
  - Focus indicators on all interactive elements
  
- **Progressive Web App (PWA)**
  - Service Worker for offline functionality
  - Web app manifest for installability
  - Cache-first strategy for fast loading
  - Works completely offline after first visit
  - Can be installed on mobile and desktop
  
- **Testing Infrastructure**
  - Comprehensive test suite with 30+ unit tests
  - HTML-based test runner (no dependencies)
  - Tests for validation, generation, sanitization, and history
  - Visual pass/fail indicators
  - Coverage for edge cases
  
- **Error Handling**
  - Try-catch blocks around all async operations
  - User-friendly error messages with auto-dismiss
  - Loading overlay during initialization
  - Graceful degradation when optional features fail
  - Console logging for debugging
  
- **History Management**
  - Persistent history using localStorage
  - Export history as JSON file
  - History limited to 50 most recent names
  - Confirmation dialog before clearing
  - Keyboard accessible history items
  
- **Input Validation**
  - Real-time input sanitization
  - Debounced validation (300ms)
  - Pattern validation (letters only)
  - Length limits enforced
  - Visual feedback for invalid input
  - Inline help text for custom fields
  
- **Documentation**
  - `IMPROVEMENTS.md` - Detailed improvements documentation
  - `DEVELOPER_GUIDE.md` - Comprehensive developer guide
  - `CHANGELOG.md` - This file
  - Updated README with new features
  - Updated PROJECT_SUMMARY with metrics

### Changed
- **Name Generator Class**
  - Added `sanitizeInput()` method for input cleaning
  - Added `addToHistory()` method with localStorage persistence
  - Added `saveHistory()` and `loadHistory()` methods
  - Added `exportHistory()` method for JSON export
  - Improved error handling with proper error throwing
  - Added constants: `STORAGE_KEY`, `MAX_HISTORY`
  
- **App Controller**
  - Added `showLoading()` function for loading states
  - Added `showError()` function for error display
  - Added `exportHistory()` function
  - Added `debounce()` utility function
  - Added `validateCustomInput()` for real-time validation
  - Improved error handling in all generation functions
  - Better error messages for users
  
- **UI/UX**
  - Batch generation now supports up to 20 names (was 10)
  - Better copy feedback with color changes
  - Loading overlay during initialization
  - Error messages with auto-dismiss (5 seconds)
  - Confirmation dialog before clearing history
  - Export button appears when history exists
  - Improved keyboard navigation
  
- **CSS**
  - Added styles for loading overlay
  - Added styles for error messages
  - Added styles for input help text
  - Added focus indicators for accessibility
  - Added high contrast mode support
  - Added reduced motion support
  - Added print styles
  - Added skip-link styles

### Fixed
- Input validation now prevents invalid characters in real-time
- History persistence across browser sessions
- Error recovery when data fails to load
- Service worker cache updates properly
- Keyboard navigation works on all elements
- Screen reader announcements for dynamic content

### Security
- Input sanitization prevents XSS attacks
- Safe JSON parsing with error handling
- No use of eval() or dangerous functions
- Pattern validation on all text inputs
- Length limits enforced on all inputs

## [1.0.0] - 2024-12-01

### Added
- Initial release
- Support for PoE 1 (7 classes) and PoE 2 (6 classes)
- Multiple name generation styles (simple, compound, complex, mixed)
- Batch generation (up to 10 names)
- History tracking (in-memory only)
- Dark theme with PoE aesthetic
- Responsive design
- Click-to-copy functionality
- Keyboard shortcuts (Space/Enter)
- Custom prefix/suffix support
- Underscore support with weighted probability
- Name validation (length, characters)
- Class themes display
- Icon support for classes and ascendancies
- League status display

### Core Features
- `NameGenerator` class with generation logic
- `app.js` for UI control
- Extensive name database (2800+ components)
- PoE-compliant validation (23 char max, letters + underscore only)
- CamelCase and underscore_case support
- Lore-inspired name components

### Documentation
- README.md with features and usage
- DEPLOYMENT.md for GitHub Pages
- QUICKSTART.md for quick start
- NAMING_RULES.md for PoE requirements
- PROJECT_SUMMARY.md for project overview

## [Unreleased]

### Planned
- Integration with PoE Ladder API for real player names
- Name availability checker via PoE API
- Favorites system with tags
- Share names via URL parameters
- Name pronunciation guide
- Community voting system
- Analytics (privacy-respecting)
- More ascendancy support as PoE 2 releases them

---

## Version History Summary

- **v2.0.0** (2024-12-05): Major improvements - Accessibility, PWA, Testing, Error Handling
- **v1.0.0** (2024-12-01): Initial release - Core functionality

## Migration Guide

### From v1.0.0 to v2.0.0

No breaking changes! All existing functionality is preserved. New features are additive.

**What's New for Users:**
- App can now be installed on your device
- Works offline after first visit
- History persists across sessions
- Can export history as JSON
- Better error messages
- Improved accessibility

**What's New for Developers:**
- Test suite available
- Better error handling patterns
- Service worker for caching
- Comprehensive documentation
- Input sanitization utilities

**No Action Required:**
- Existing deployments will work as-is
- Service worker will auto-register
- History will start persisting automatically
- No configuration changes needed

## Support

For issues, questions, or contributions:
- GitHub Issues: [Create an issue](https://github.com/chrischizinski/poe-name-generator/issues)
- Documentation: See `docs/` folder
- Developer Guide: `docs/DEVELOPER_GUIDE.md`
