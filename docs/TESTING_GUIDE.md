# Testing Guide

This guide helps you verify that all features are working correctly.

## Quick Test Checklist

### Basic Functionality ✓

- [ ] Page loads without errors
- [ ] Can select game version (PoE 1 / PoE 2)
- [ ] Can select a class
- [ ] Can generate a single name
- [ ] Can generate a batch of names
- [ ] Can copy names to clipboard
- [ ] History updates after generation
- [ ] Can clear history

### Advanced Features ✓

- [ ] Custom prefix/suffix works
- [ ] Underscore mode works
- [ ] Different name styles work
- [ ] Ascendancy selection works (when available)
- [ ] Export history works
- [ ] History persists after page refresh
- [ ] Loading overlay appears on first load
- [ ] Error messages appear when appropriate

### Accessibility ✓

- [ ] Can navigate entire app with keyboard only
- [ ] Tab key moves through controls logically
- [ ] Space/Enter generates names
- [ ] Focus indicators are visible
- [ ] Screen reader announces changes (if available)
- [ ] All buttons have clear labels

### Offline Support ✓

- [ ] App works after first visit
- [ ] Can generate names offline
- [ ] History persists offline
- [ ] Service worker registers successfully

## Detailed Test Procedures

### 1. Basic Name Generation

**Steps:**
1. Open the application
2. Wait for loading to complete
3. Select "Path of Exile 2" from game version
4. Select "Warrior" from class dropdown
5. Click "Generate" button

**Expected Result:**
- A name appears in large gold text
- Name length is shown (e.g., "Length: 11")
- Validity status shows "✓ Valid"
- Name appears in history panel on right
- Copy button appears below name

**Pass Criteria:** ✅ All expected results occur

---

### 2. Batch Generation

**Steps:**
1. Select a class (if not already selected)
2. Change batch count to "15"
3. Click "Generate Batch" button

**Expected Result:**
- Batch results section appears
- 15 names are displayed
- Each name has a "Copy" button
- Valid names have green indicator
- Invalid names have red indicator (rare)
- All names appear in history

**Pass Criteria:** ✅ 15 names generated and displayed

---

### 3. Custom Prefix/Suffix

**Steps:**
1. Scroll to "Custom" section in left panel
2. Enter "Dark" in Custom Prefix field
3. Enter "Lord" in Custom Suffix field
4. Click "Generate" button

**Expected Result:**
- Generated name includes "Dark" and "Lord"
- Name is properly capitalized (e.g., "DarkLord" or "DarkShadowLord")
- Name validates correctly
- Invalid characters are automatically removed

**Pass Criteria:** ✅ Custom components appear in generated name

---

### 4. Input Validation

**Steps:**
1. In Custom Prefix field, type "Test123!@#"
2. Observe the field

**Expected Result:**
- Numbers and special characters are automatically removed
- Field shows only "Test"
- No error messages appear
- Validation happens in real-time

**Pass Criteria:** ✅ Invalid characters removed automatically

---

### 5. History Persistence

**Steps:**
1. Generate 3-5 names
2. Note the names in history
3. Refresh the page (F5 or Cmd+R)
4. Check history panel

**Expected Result:**
- All previously generated names still appear
- History order is preserved (newest first)
- Can still click names to copy them

**Pass Criteria:** ✅ History persists after refresh

---

### 6. Export History

**Steps:**
1. Generate several names (if history is empty)
2. Click "Export" button in history panel header
3. Check downloads folder

**Expected Result:**
- JSON file downloads (e.g., `poe-names-2024-12-05.json`)
- File contains all history entries
- File includes metadata (version, timestamp, count)
- File is valid JSON

**Pass Criteria:** ✅ JSON file downloads with correct data

---

### 7. Keyboard Navigation

**Steps:**
1. Refresh page
2. Press Tab key repeatedly
3. Navigate through all controls
4. Press Space when on "Generate" button

**Expected Result:**
- Tab moves focus through controls in logical order
- Focus indicator is clearly visible
- Space key generates a name
- Enter key also generates a name
- Can navigate history with Tab
- Enter on history item copies name

**Pass Criteria:** ✅ All controls accessible via keyboard

---

### 8. Offline Functionality

**Steps:**
1. Open application and generate a name
2. Open browser DevTools (F12)
3. Go to Network tab
4. Check "Offline" checkbox
5. Try generating more names

**Expected Result:**
- Names continue to generate offline
- History still works
- All features functional
- No error messages about network

**Pass Criteria:** ✅ App works completely offline

---

### 9. Error Handling

**Steps:**
1. Open browser DevTools (F12)
2. Go to Application → Service Workers
3. Unregister service worker
4. Go to Application → Storage → Clear site data
5. Refresh page

**Expected Result:**
- Loading overlay appears
- If data loads: app works normally
- If data fails: error message appears
- Error message is user-friendly
- Error auto-dismisses after 5 seconds

**Pass Criteria:** ✅ Errors handled gracefully

---

### 10. Name Validation

**Steps:**
1. Generate names until you get one that's 20+ characters
2. Check the validity indicator

**Expected Result:**
- Names under 24 characters show "✓ Valid"
- Names over 23 characters show "✗ Name too long"
- Length is always displayed
- Invalid names still appear but marked

**Pass Criteria:** ✅ Validation works correctly

---

## Accessibility Testing

### Screen Reader Test (Optional)

**Requirements:** NVDA (Windows), JAWS (Windows), or VoiceOver (Mac)

**Steps:**
1. Enable screen reader
2. Navigate through the application
3. Generate a name
4. Check history

**Expected Result:**
- All controls are announced
- Labels are clear and descriptive
- Generated name is announced
- History updates are announced
- No unlabeled elements

**Pass Criteria:** ✅ All content accessible to screen reader

---

### Keyboard-Only Test

**Steps:**
1. Close mouse/trackpad (or don't use it)
2. Use only keyboard to:
   - Select game version
   - Select class
   - Generate name
   - Copy name
   - Clear history

**Expected Result:**
- All tasks completable with keyboard
- Focus always visible
- No keyboard traps
- Logical tab order

**Pass Criteria:** ✅ Complete workflow possible with keyboard only

---

### High Contrast Test

**Steps:**
1. Enable high contrast mode in OS
   - Windows: Settings → Ease of Access → High Contrast
   - Mac: System Preferences → Accessibility → Display → Increase Contrast
2. Check application appearance

**Expected Result:**
- Text remains readable
- Borders are visible
- Focus indicators clear
- No information lost

**Pass Criteria:** ✅ Usable in high contrast mode

---

## Performance Testing

### Load Time Test

**Steps:**
1. Open DevTools → Network tab
2. Hard refresh (Ctrl+Shift+R or Cmd+Shift+R)
3. Check load time

**Expected Result:**
- First load: < 1 second
- Subsequent loads: < 200ms
- All resources load successfully
- No 404 errors

**Pass Criteria:** ✅ Fast load times

---

### Offline Performance Test

**Steps:**
1. Visit site once (to cache)
2. Enable offline mode
3. Refresh page
4. Generate 20 names in batch

**Expected Result:**
- Page loads from cache instantly
- Name generation is instant (<1ms)
- No lag or delays
- Smooth animations

**Pass Criteria:** ✅ Performance maintained offline

---

## Browser Compatibility

Test in multiple browsers:

### Chrome/Edge (Chromium)
- [ ] All features work
- [ ] Service worker registers
- [ ] PWA installable

### Firefox
- [ ] All features work
- [ ] Service worker registers
- [ ] PWA installable

### Safari (Mac/iOS)
- [ ] All features work
- [ ] Service worker registers
- [ ] PWA installable

### Mobile Browsers
- [ ] Responsive layout
- [ ] Touch interactions work
- [ ] Can install as app
- [ ] Offline works

---

## Automated Tests

### Running the Test Suite

**Steps:**
1. Open `site/tests/name-generator.test.html` in browser
2. Wait for tests to complete

**Expected Result:**
- All tests pass (green)
- 30+ tests run
- Summary shows "X passed, 0 failed"
- No console errors

**Pass Criteria:** ✅ All automated tests pass

---

## Common Issues & Solutions

### Issue: Names not generating

**Check:**
- Browser console for errors
- Network tab for failed requests
- Class is selected

**Solution:**
- Refresh page
- Clear cache
- Check internet connection (first visit)

---

### Issue: History not persisting

**Check:**
- localStorage is enabled
- Not in private/incognito mode
- No browser extensions blocking storage

**Solution:**
- Enable localStorage in browser settings
- Use normal browsing mode
- Disable blocking extensions

---

### Issue: Offline mode not working

**Check:**
- Service worker registered (DevTools → Application)
- Visited site at least once while online
- Browser supports service workers

**Solution:**
- Visit site while online first
- Use modern browser (Chrome, Firefox, Safari)
- Check service worker status in DevTools

---

### Issue: Keyboard navigation not working

**Check:**
- Focus indicators visible
- Tab key working
- No JavaScript errors

**Solution:**
- Refresh page
- Check browser console
- Try different browser

---

## Reporting Issues

If you find a bug:

1. **Check console** for errors (F12 → Console)
2. **Note steps** to reproduce
3. **Record details:**
   - Browser and version
   - Operating system
   - What you expected
   - What actually happened
4. **Create issue** on [GitHub](https://github.com/chrischizinski/poe-name-generator/issues) with details

---

## Test Results Template

```
# Test Results - [Date]

## Environment
- Browser: [Chrome 120 / Firefox 121 / Safari 17]
- OS: [Windows 11 / macOS 14 / iOS 17]
- Device: [Desktop / Mobile]

## Basic Functionality
- [ ] Name generation: PASS/FAIL
- [ ] Batch generation: PASS/FAIL
- [ ] History: PASS/FAIL
- [ ] Copy to clipboard: PASS/FAIL

## Advanced Features
- [ ] Custom prefix/suffix: PASS/FAIL
- [ ] Export history: PASS/FAIL
- [ ] Offline mode: PASS/FAIL
- [ ] Persistence: PASS/FAIL

## Accessibility
- [ ] Keyboard navigation: PASS/FAIL
- [ ] Screen reader: PASS/FAIL (if tested)
- [ ] Focus indicators: PASS/FAIL

## Performance
- [ ] Load time: [X]ms
- [ ] Generation speed: Instant/Slow
- [ ] Offline performance: Good/Poor

## Issues Found
1. [Description of issue]
2. [Description of issue]

## Overall: PASS/FAIL
```

---

## Continuous Testing

### Before Each Release

- [ ] Run automated test suite
- [ ] Test in 3+ browsers
- [ ] Test on mobile device
- [ ] Test offline functionality
- [ ] Test accessibility with keyboard
- [ ] Check console for errors
- [ ] Verify all documentation is current

### After Deployment

- [ ] Test production URL
- [ ] Verify service worker updates
- [ ] Check analytics (if enabled)
- [ ] Monitor error logs
- [ ] Test from different networks

---

## Success Criteria

The application passes testing if:

✅ All basic functionality works  
✅ No console errors  
✅ Keyboard navigation complete  
✅ Offline mode functional  
✅ History persists  
✅ All automated tests pass  
✅ Works in 3+ browsers  
✅ Mobile responsive  
✅ Accessible to screen readers  

---

**Happy Testing!** 🧪
