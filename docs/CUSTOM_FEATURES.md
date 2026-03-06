# Custom Features Guide

## 🎯 New Features Added

### 1. Custom Prefix/Suffix Input

Create personalized character names by providing your own prefix or suffix!

#### How It Works

**Custom Prefix** - Place your text at the START of the name:
- Input: `DM`
- Generated: `DMWhisper`, `DMShadow`, `DMBlade`, etc.

**Custom Suffix** - Place your text at the END of the name:
- Input: `Chris`
- Generated: `DarkChris`, `ShadowChris`, `BladeChris`, etc.

**Both Custom** - Use both fields:
- Prefix: `DM`, Suffix: `Chris`
- Result: `DMChris` (or `DM_Chris` with underscores enabled)

#### Usage Examples

**Example 1: Clan Tag Prefix**
```
Custom Prefix: "DM"
Class: Shadow
Result: "DMNightblade", "DMDarkwhisper", "DMVoidwalker"
```

**Example 2: Personal Name Suffix**
```
Custom Suffix: "Chris"
Class: Marauder
Result: "IronfistChris", "WarriorChris", "TitanChris"
```

**Example 3: Both Custom**
```
Custom Prefix: "Lord"
Custom Suffix: "Smith"
Result: "LordSmith" or "Lord_Smith"
```

#### Rules & Validation

- **Max Length**: 12 characters per field (to stay within 23 char limit)
- **Auto-Clean**: Automatically removes invalid characters (spaces, numbers, special chars except underscore)
- **Auto-Capitalize**: Properly capitalizes your input (chris → Chris)
- **Smart Generation**: If only prefix OR suffix provided, generates the other part from class themes
- **Length Check**: Validates final name meets PoE's 23 character limit

### 2. Batch Count Selector

Choose how many names to generate at once!

#### Options
- **5 Names** - Quick small batch
- **10 Names** - Default, good balance
- **15 Names** - More options to choose from
- **20 Names** - Maximum batch size

#### Usage
1. Select desired count from dropdown
2. Click "Generate Batch"
3. All names appear in scrollable list below
4. Click any name to copy

### 3. Regenerate Button

Instantly create a new batch with the same settings!

#### How It Works
- Appears when batch names are displayed
- Uses same settings (game, class, style, custom inputs, count)
- One-click to get completely new set of names
- Rotating icon animation on hover

#### Usage
1. Generate a batch of names
2. Browse the results
3. Not satisfied? Click "↻ Regenerate"
4. Get a fresh batch instantly!

## 💡 Pro Tips

### Tip 1: Shorter Custom Inputs
Keep custom prefix/suffix short (3-6 chars) to allow more variety in generated parts.

**Good:**
- `DM` (2 chars) → plenty of room for suffix
- `Chris` (5 chars) → good balance

**Risky:**
- `ShadowMaster` (12 chars) → may exceed limit with additions

### Tip 2: Use Underscores for Readability
Enable "Use Underscores" when using custom inputs for better readability:
- Without: `DMChris` (compact)
- With: `DM_Chris` (more readable)

### Tip 3: Mix Custom with Generated
Only provide ONE custom field to get variety:
- **Prefix only**: `DM` + random suffix → `DMBlade`, `DMWhisper`, etc.
- **Suffix only**: random prefix + `Chris` → `DarkChris`, `IronChris`, etc.

### Tip 4: Batch Generation for Variety
Generate multiple batches with same custom input to find the perfect match:
1. Enter custom prefix/suffix
2. Generate batch (10 names)
3. Don't like them? Hit "Regenerate"
4. Repeat until you find the perfect name!

### Tip 5: Class-Appropriate Combinations
The generator uses class themes even with custom inputs:
- Shadow + "DM" → `DMVoid`, `DMDark`, `DMGhost`
- Marauder + "DM" → `DMIron`, `DMStone`, `DMFist`

## 🔧 Technical Details

### Name Generation Logic

**With Custom Prefix Only:**
```
1. Clean and validate custom prefix
2. Select suffix from class theme
3. Combine: CustomPrefix + Suffix
4. Validate length (≤23 chars)
5. If too long, retry with shorter suffix
```

**With Custom Suffix Only:**
```
1. Clean and validate custom suffix
2. Select prefix from class theme
3. Combine: Prefix + CustomSuffix
4. Validate length (≤23 chars)
5. If too long, retry with shorter prefix
```

**With Both Custom:**
```
1. Clean both inputs
2. Combine: CustomPrefix + CustomSuffix
3. Validate length (≤23 chars)
4. Add underscore if enabled
```

### Validation Process

Every generated name goes through:
1. **Character cleaning**: Remove invalid chars
2. **Length check**: Ensure 3-23 characters
3. **Format check**: Only letters and underscores
4. **Retry logic**: Up to 10 attempts for valid name
5. **Fallback**: Use shorter components if needed

### Batch Generation

```javascript
// Generate batch with custom inputs
for (let i = 0; i < count; i++) {
  names.push(
    generator.generateName(
      game,
      class,
      style,
      useUnderscore,
      customPrefix,
      customSuffix
    )
  );
}
```

Each name in batch is:
- Independently generated
- Fully validated
- Shows character count
- Marked valid/invalid with color

## 🎨 UI Features

### Custom Input Section
- **Ornate panel** with golden accent border
- **Placeholder hints** showing examples
- **Character limit** enforced (maxlength=12)
- **Visual feedback** on focus (golden glow)
- **Help text** explaining placement

### Batch Controls
- **Inline dropdown** for count selection
- **Metallic styling** matching PoE theme
- **Clear labeling** (e.g., "10 Names")
- **Grouped layout** with generate button

### Regenerate Button
- **Icon rotation** animation on hover (180°)
- **Positioned** in batch results header
- **Quick access** without scrolling
- **Same styling** as other controls

### Batch Display
- **Character count** shown in hint
- **Valid/invalid** visual indicators
- **Click to copy** any name
- **Scrollable** for large batches

## 🚀 Quick Start Examples

### Example 1: Clan Tag
```
Scenario: You want all your characters to have "DM" clan tag

Steps:
1. Select your class (e.g., Shadow)
2. Enter "DM" in Custom Prefix
3. Generate Batch (10 names)
4. Pick from: DMVoid, DMDark, DMShadow, etc.
5. Not satisfied? Click Regenerate!
```

### Example 2: Personal Suffix
```
Scenario: You want your character name to end with "Chris"

Steps:
1. Select your class (e.g., Marauder)
2. Enter "Chris" in Custom Suffix
3. Enable "Use Underscores" for Iron_Chris style
4. Generate Batch (15 names)
5. Browse and copy your favorite!
```

### Example 3: Multiple Characters
```
Scenario: Creating 3 characters, want consistent theme

Steps:
1. Character 1: Prefix="Shadow", Generate single
2. Character 2: Prefix="Shadow", Generate single again
3. Character 3: Prefix="Shadow", Generate single again
Result: ShadowBlade, ShadowFist, ShadowWarden (consistent theme!)
```

### Example 4: Finding Perfect Match
```
Scenario: Want exactly the right name

Steps:
1. Set Custom Prefix: "Dark"
2. Select Class: Shadow
3. Choose Count: 20 Names
4. Generate Batch
5. Scroll through all 20
6. Still not perfect? Hit Regenerate
7. Repeat until you find THE name!
```

## 📊 Comparison

### Before (Original)
- Generate 1 name at a time
- Fixed batch of 10
- No customization
- Manual regeneration

### After (Enhanced)
- ✅ Generate 1 name OR batch
- ✅ Choose batch size (5/10/15/20)
- ✅ Custom prefix/suffix input
- ✅ One-click regenerate
- ✅ Visual validation feedback
- ✅ Character count display

## 🎯 Best Practices

1. **Keep it simple**: Shorter custom inputs work best
2. **Test variations**: Use regenerate to explore options
3. **Mix and match**: Try different class + custom combinations
4. **Check validation**: Green checkmark = ready to use
5. **Save favorites**: Copy to notepad before regenerating

---

**Create your perfect Path of Exile character name!** ⚔️✨
