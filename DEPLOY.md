# Deployment Guide for GitHub Pages

## Quick Deploy

Your repository is already set up! Here's how to deploy:

### Step 1: Push Your Code

```bash
# If you haven't initialized git yet
git init
git add .
git commit -m "Add comprehensive improvements: accessibility, PWA, testing, docs"

# Add your remote (already exists)
git remote add origin https://github.com/chrischizinski/poe-name-generator.git

# Push to GitHub
git push -u origin main
```

### Step 2: Enable GitHub Pages

1. Go to https://github.com/chrischizinski/poe-name-generator
2. Click **Settings** (top right)
3. Scroll down to **Pages** (left sidebar)
4. Under **Source**, select:
   - Branch: `main`
   - Folder: `/site`
5. Click **Save**

### Step 3: Wait for Deployment

- GitHub will build and deploy your site
- Takes 1-2 minutes
- You'll see a green checkmark when ready

### Step 4: Visit Your Site

Your site will be live at:
**https://chrischizinski.github.io/poe-name-generator/**

## Verify Deployment

### Check These Features:

1. **Basic Functionality**
   - [ ] Page loads without errors
   - [ ] Can generate names
   - [ ] Can copy names
   - [ ] History works

2. **PWA Features**
   - [ ] Service worker registers (check DevTools → Application)
   - [ ] Can install as app
   - [ ] Works offline after first visit

3. **Accessibility**
   - [ ] Keyboard navigation works
   - [ ] Focus indicators visible
   - [ ] Screen reader compatible

## Troubleshooting

### Site Not Loading?

**Check:**
- GitHub Pages is enabled in Settings
- Source is set to `main` branch, `/site` folder
- Wait 2-3 minutes for initial deployment

**Fix:**
- Go to Settings → Pages
- Verify configuration
- Try disabling and re-enabling Pages

### 404 Errors?

**Check:**
- All files are in the `site/` directory
- `index.html` exists in `site/`
- Paths in HTML are relative (not absolute)

**Fix:**
- Ensure all assets use relative paths
- Check browser console for errors

### Service Worker Not Working?

**Check:**
- Site is served over HTTPS (GitHub Pages does this automatically)
- Service worker file exists at `/sw.js`
- Browser supports service workers

**Fix:**
- Clear browser cache
- Check DevTools → Application → Service Workers
- Verify `sw.js` is accessible

## Custom Domain (Optional)

### Add Custom Domain

1. Go to Settings → Pages
2. Under **Custom domain**, enter your domain
3. Click **Save**
4. Add DNS records at your domain provider:
   ```
   Type: CNAME
   Name: www (or @)
   Value: chrischizinski.github.io
   ```
5. Wait for DNS propagation (up to 24 hours)

### Enable HTTPS

1. After DNS propagates, check **Enforce HTTPS** in Settings → Pages
2. GitHub provides free SSL certificate
3. Wait a few minutes for certificate to activate

## Updates & Maintenance

### Deploying Updates

```bash
# Make your changes
git add .
git commit -m "Description of changes"
git push origin main
```

GitHub Pages will automatically rebuild and deploy.

### Update Service Worker

When you make changes, update the cache version in `site/sw.js`:

```javascript
const CACHE_NAME = 'poe-name-generator-v2'; // Increment this
```

This forces browsers to update the cached version.

### Monitor Deployment

- Go to your repository
- Click **Actions** tab
- See deployment status
- Green checkmark = successful

## Testing Production

### After Deployment

1. **Visit Site**
   - https://chrischizinski.github.io/poe-name-generator/

2. **Test Offline**
   - Visit site once
   - Turn off WiFi
   - Refresh page
   - Should still work

3. **Test Installation**
   - Look for install button in browser
   - Install as app
   - Open from home screen/desktop

4. **Check Console**
   - Open DevTools (F12)
   - Check for errors
   - Verify service worker registered

## Performance

### Check Performance

1. Open DevTools → Lighthouse
2. Run audit
3. Should see:
   - Performance: 90+
   - Accessibility: 100
   - Best Practices: 90+
   - SEO: 90+
   - PWA: Installable

### Optimize If Needed

- Minimize images
- Enable compression (GitHub Pages does this)
- Use CDN for fonts (already done)

## Analytics (Optional)

### Add Google Analytics

1. Get tracking ID from Google Analytics
2. Add to `site/index.html` before `</head>`:

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=YOUR-ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'YOUR-ID');
</script>
```

3. Commit and push

## Sharing

### Share Your Site

- **Reddit:** r/pathofexile
- **Twitter/X:** #PathOfExile #PoE
- **Discord:** PoE community servers
- **Forums:** Official PoE forums

### Example Post

```
🎮 Path of Exile Name Generator

Generate lore-inspired character names for PoE 1 & 2!

✨ Features:
- Works offline
- Install as app
- Batch generation
- Export history
- Fully accessible

Try it: https://chrischizinski.github.io/poe-name-generator/

Open source: https://github.com/chrischizinski/poe-name-generator
```

## Maintenance Schedule

### Regular Tasks

**Weekly:**
- Check for issues on GitHub
- Monitor analytics (if enabled)
- Test site functionality

**Monthly:**
- Update league config (if applicable)
- Review and respond to issues
- Check for browser compatibility

**As Needed:**
- Add new classes/ascendancies
- Update name database
- Fix reported bugs

## Backup

### Backup Your Data

Your code is already backed up on GitHub, but you can also:

```bash
# Clone to another location
git clone https://github.com/chrischizinski/poe-name-generator.git backup/

# Or download ZIP from GitHub
# Click "Code" → "Download ZIP"
```

## Support

### Get Help

- **Issues:** https://github.com/chrischizinski/poe-name-generator/issues
- **Discussions:** GitHub Discussions (enable in Settings)
- **Email:** Your email (if you want to provide it)

### Report Bugs

Use the issue template:
1. Go to Issues
2. Click "New Issue"
3. Describe the problem
4. Include browser/OS info
5. Add screenshots if helpful

## Success Checklist

- [ ] Code pushed to GitHub
- [ ] GitHub Pages enabled
- [ ] Site loads at https://chrischizinski.github.io/poe-name-generator/
- [ ] All features working
- [ ] Service worker registered
- [ ] Can install as app
- [ ] Works offline
- [ ] No console errors
- [ ] Lighthouse score 90+

## Next Steps

1. ✅ Deploy to GitHub Pages
2. ✅ Test all features
3. ✅ Share with community
4. 🔲 Monitor feedback
5. 🔲 Iterate and improve

---

**Your site is ready to deploy!** 🚀

**Live URL:** https://chrischizinski.github.io/poe-name-generator/  
**Repository:** https://github.com/chrischizinski/poe-name-generator

**Forge your legacy, Exile!** ⚔️
