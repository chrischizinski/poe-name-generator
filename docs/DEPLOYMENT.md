# Deployment Guide

## Deploying to GitHub Pages

Follow these steps to deploy your PoE Character Name Generator to GitHub Pages:

### Step 1: Create a GitHub Repository

1. Go to [GitHub](https://github.com) and create a new repository
2. Name it `poe-name-generator` (or your preferred name)
3. Make it public
4. Don't initialize with README (we already have one)

### Step 2: Initialize Git (if not already done)

If this directory isn't already a git repository:

```bash
cd /Users/cchizinski2/Dev/poe_namer
git init
git branch -M main
```

### Step 3: Add and Commit Files

```bash
# Add all project files
git add .

# Commit
git commit -m "Initial commit: PoE Character Name Generator

- Comprehensive name database with PoE lore
- Support for all PoE1 and PoE2 classes
- Multiple name generation styles
- Dark theme with PoE aesthetic
- Mobile responsive design"
```

### Step 4: Connect to GitHub

Replace `yourusername` with your actual GitHub username:

```bash
git remote add origin https://github.com/yourusername/poe-name-generator.git
git push -u origin main
```

### Step 5: Enable GitHub Pages

1. Go to your repository on GitHub
2. Click on "Settings"
3. Scroll down to "Pages" in the left sidebar
4. Under "Source", select:
   - Branch: `main`
   - Folder: `/ (root)`
5. Click "Save"

### Step 6: Access Your Site

After a few minutes, your site will be available at:
```
https://yourusername.github.io/poe-name-generator/
```

GitHub will show you the URL in the Pages settings once it's deployed.

## Alternative: Deploy to Netlify

1. Go to [Netlify](https://www.netlify.com/)
2. Sign up / Log in
3. Click "Add new site" > "Import an existing project"
4. Connect your GitHub repository
5. Build settings:
   - Build command: (leave empty)
   - Publish directory: `/`
6. Click "Deploy site"

Your site will be live with a URL like `https://your-site-name.netlify.app`

## Alternative: Deploy to Vercel

1. Go to [Vercel](https://vercel.com/)
2. Sign up / Log in
3. Click "New Project"
4. Import your GitHub repository
5. Framework Preset: Other
6. Click "Deploy"

## Testing Locally

Before deploying, test locally:

```bash
# Simple Python server
python3 -m http.server 8000

# Or using PHP
php -S localhost:8000

# Or using Node.js (if you have it)
npx serve
```

Then visit `http://localhost:8000` in your browser.

## Updating Your Deployment

To update the site after making changes:

```bash
git add .
git commit -m "Description of changes"
git push
```

GitHub Pages, Netlify, and Vercel will automatically redeploy when you push changes.

## Custom Domain (Optional)

### GitHub Pages:
1. Buy a domain from a registrar
2. Add a `CNAME` file to your repository with your domain name
3. Configure your domain's DNS settings
4. In GitHub Settings > Pages, add your custom domain

### Netlify/Vercel:
1. Go to site settings
2. Add your custom domain
3. Follow their DNS configuration instructions

## Troubleshooting

### Site not loading?
- Check that `index.html` is in the root directory
- Verify GitHub Pages is enabled in settings
- Wait a few minutes for DNS propagation

### JavaScript not working?
- Check browser console for errors
- Verify file paths in HTML are correct
- Ensure all files were committed and pushed

### Styles not applying?
- Check CSS file path in `index.html`
- Verify CSS file was committed
- Clear browser cache

## Performance Optimization

For production, consider:
1. Minifying JavaScript and CSS
2. Optimizing images (if you add any)
3. Enabling caching headers
4. Using a CDN for fonts

## Monitoring

Once deployed, you can monitor:
- **GitHub Pages**: Limited analytics through GitHub Insights
- **Netlify**: Built-in analytics available
- **Vercel**: Built-in analytics available
- **Google Analytics**: Add tracking code to `index.html`

## Security

This is a static site with no backend, so security concerns are minimal. However:
- Keep dependencies updated
- Use HTTPS (automatic with GitHub Pages/Netlify/Vercel)
- Don't commit sensitive information
- Review pull requests carefully if accepting contributions

---

Need help? Check the [GitHub Pages documentation](https://docs.github.com/en/pages) or open an issue!
