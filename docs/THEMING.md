# Path of Exile Theming Guide

## 🎨 Authentic PoE Aesthetic

The website now features an **authentic Path of Exile dark fantasy theme** inspired by the game's signature visual style.

## Color Palette

### Core Colors
- **Background**: Deep charcoal blacks with brown undertones (#0d0d0d, #1a1612)
- **Panels**: Semi-transparent aged panels (rgba(20, 18, 15, 0.95))
- **Borders**: Ornate bronze/brown borders (#453d2f)

### Accent Colors
- **Primary Gold**: Warm metallic gold (#b89968) - PoE's signature color
- **Bright Gold**: Luminous highlights (#dbb871)
- **Dark Gold**: Aged bronze (#8a7350)
- **Danger Red**: Blood red (#a03838)
- **Info Blue**: Steel blue (#4a6b8a)

### Text Colors
- **Primary**: Parchment white (#d4cfc0)
- **Secondary**: Aged paper (#9a8f7e)
- **Muted**: Faded brown (#6b6355)

## Visual Effects

### 1. Atmospheric Background
- **Radial gradients** creating depth and focal points
- **Subtle texture overlay** mimicking aged parchment
- **Fixed attachment** for parallax-like effect

### 2. Ornate Borders
- **Corner decorations** on header (L-shaped golden accents)
- **Double borders** on panels (outer and inner accent lines)
- **Metallic borders** with bronze/gold tones

### 3. Glow Effects
- **Text glows** on important elements (titles, generated names)
- **Border glows** on hover and focus states
- **Shadow glows** creating depth and mystique

### 4. Metallic Buttons
- **Gradient backgrounds** simulating metallic surfaces
- **Inset shadows** creating pressed/embossed appearance
- **Bright highlights** on top edges
- **3D transform effects** on hover (lift and shadow)

### 5. Name Display
- **Central spotlight** with dramatic shadows
- **Ornate corner brackets** (L-shapes in bottom corners)
- **Glowing text** with multiple shadow layers
- **Bounce animation** on appearance with blur effect

## Typography

### Font Choices
- **Headers**: 'Cinzel' serif - Medieval fantasy aesthetic
- **Body**: 'Roboto' sans-serif - Modern readability
- **Generated Names**: 'Cinzel' at 2.8rem with glow effects

### Text Treatments
- **Uppercase labels** with wide letter-spacing
- **Text shadows** for depth and readability
- **Italic accents** for flavor text and hints

## Interactive Elements

### Hover States
- **Buttons**: Lift with enhanced glow
- **Dropdowns**: Border glow and background brighten
- **Batch items**: Slide right with accent glow
- **History items**: Background brighten and border accent

### Focus States
- **Form controls**: Golden border with glow ring
- **Accessibility**: Clear focus indicators

### Active States
- **Buttons**: Press down with shadow reduction
- **Checkboxes**: Golden accent color

## Component Styles

### Header
```
- Ornate panel with deep shadows
- Corner decorations (top-left, top-right)
- Glowing title with multiple shadow layers
- Uppercase subtitle with wide spacing
```

### Generator Section
```
- Main panel with double border effect
- Inner accent border for depth
- Dark metallic inputs with inset shadows
- Golden labels and hover effects
```

### Name Display
```
- Deep inset with dramatic shadows
- Bottom corner ornamental brackets
- Central focus with dark gradient background
- Glowing text with bounce animation
```

### Batch Results
```
- Left accent border (golden bar)
- Horizontal gradient backgrounds
- Slide-in hover animation
- Serif font for name emphasis
```

### History Section
```
- Ornate panel matching generator style
- Custom golden scrollbar
- Horizontal gradient item backgrounds
- Uppercase metadata labels
```

## Responsive Behavior

### Desktop (>768px)
- Full ornamental details
- Larger glows and shadows
- Multi-column grid layouts
- Hover effects fully visible

### Tablet (768px)
- Reduced ornamental sizes
- Single column grids
- Simplified shadows
- Touch-friendly sizing

### Mobile (<480px)
- Minimal ornaments
- Stacked layouts
- Reduced font sizes
- Always-visible hints

## Animation Details

### Name Appearance
```css
- 0%: Opacity 0, scaled down, blurred
- 60%: Overshoot scale (1.05) for bounce
- 100%: Final state with clear text
Duration: 0.6s
Easing: cubic-bezier(0.34, 1.56, 0.64, 1) - elastic bounce
```

### Button Interactions
```css
Hover: TranslateY(-2px) + enhanced shadows
Active: TranslateY(0) + reduced shadows
Duration: 0.3s
Easing: ease
```

### Element Transitions
```css
Most elements: 0.2-0.3s ease
Smooth color transitions
Transform transitions for lift effects
```

## Accessibility

### Contrast Ratios
- **Gold on dark**: 4.5:1+ (WCAG AA)
- **White on dark**: 7:1+ (WCAG AAA)
- **Focus indicators**: Clear golden rings

### Interactive Feedback
- Visual state changes
- Cursor changes (pointer on clickable)
- Disabled state visual dimming
- Loading/active states

### Screen Reader Support
- Semantic HTML
- Proper label associations
- ARIA attributes where needed

## PoE-Specific Details

### Inspired By
1. **Inventory UI**: Dark panels with golden borders
2. **Skill Tree**: Ornate connecting lines and nodes
3. **Item Names**: Glowing text with rarity colors
4. **Character Select**: Atmospheric backgrounds
5. **Pantheon UI**: Decorative corner elements

### Signature Elements
- ✅ Warm metallic gold (#b89968)
- ✅ Deep charcoal backgrounds
- ✅ Ornate border treatments
- ✅ Glowing text effects
- ✅ Medieval fantasy typography
- ✅ Atmospheric gradients
- ✅ Aged parchment tones

## Browser Compatibility

### Tested On
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

### Fallbacks
- Gradient backgrounds → solid colors
- Text glows → regular text shadows
- Transforms → position changes
- Custom scrollbars → default scrollbars

## Performance

### Optimizations
- CSS-only animations (no JS)
- Hardware-accelerated transforms
- Minimal reflows/repaints
- Efficient selectors
- No heavy background images

### Loading
- Google Fonts preconnect
- Critical CSS inline (optional)
- Progressive enhancement

---

**The result**: A website that feels like it belongs in the Path of Exile universe, with every interaction reinforcing the dark fantasy atmosphere of Wraeclast.

**Forge your legacy, Exile!** 🗡️
