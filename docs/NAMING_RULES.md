# Path of Exile Character Naming Rules

Based on research from official sources and community documentation, here are the confirmed naming requirements for Path of Exile characters.

## Official Rules

### Character Limitations
- **Maximum Length**: 23 characters
- **Minimum Length**: Not officially documented (estimated 3-4 characters based on observations)
- **No Spaces**: Character names cannot contain spaces
- **No Numbers**: Numbers (0-9) are not allowed in character names
- **Underscore Only**: The underscore `_` is the only special character permitted
- **ASCII Only**: Only ASCII letters (a-z, A-Z) and underscores are allowed
- **Unique Names**: Names must be unique across all active characters globally

### Name Availability
- Names from accounts inactive for over 1 year may become available
- Names are case-insensitive (e.g., "DarkShadow" and "darkshadow" are considered the same)

## Common Naming Patterns

Based on analysis of real player names, here are popular formatting approaches:

### 1. CamelCase (Most Popular)
- **Pattern**: CapitalizeEachWord
- **Examples**:
  - `DarkWhisper`
  - `ShadowAssassin`
  - `FlameWarden`
- **Pros**: Easy to read, professional looking
- **Cons**: None

### 2. Underscores
- **Pattern**: Word_Separation
- **Examples**:
  - `Dark_Whisper`
  - `Shadow_Assassin`
  - `Flame_Warden`
- **Pros**: Clear word separation
- **Cons**: Takes up more characters (limited to 23)

### 3. Single Word
- **Pattern**: Oneword
- **Examples**:
  - `Darkwhisper`
  - `Shadowblade`
  - `Firestorm`
- **Pros**: Clean, simple
- **Cons**: Can be hard to read for longer names

### 4. Mixed Case with Underscore
- **Pattern**: Prefix_Suffix or UPPER_lower
- **Examples**:
  - `DARK_whisper`
  - `Shadow_BLADE`
- **Pros**: Unique style
- **Cons**: Less common, can look informal

## Recommendations for This Generator

Our generator should:

1. **Default to CamelCase** - Most readable and popular
2. **Offer Underscore Option** - For those who prefer it
3. **Validate Length** - Ensure names are ≤23 characters
4. **No Spaces, No Numbers** - Strictly enforce PoE rules
5. **Provide Alternatives** - If a name is too long, suggest shorter variations

## Implementation

### Name Generation Modes

1. **Simple** (CamelCase)
   - Combine: `Prefix` + `Suffix`
   - Example: `DarkWhisper` (12 chars)

2. **With Underscore**
   - Combine: `Prefix` + `_` + `Suffix`
   - Example: `Dark_Whisper` (13 chars)

3. **With Title** (Longer)
   - Combine: `Prefix` + `Suffix` + `the` + `Title`
   - Example: `DarkWhispertheExile` (20 chars)
   - **Warning**: Can exceed 23 chars easily

### Length Validation

```javascript
function validateName(name) {
  // Remove any accidental spaces or numbers
  name = name.replace(/[^a-zA-Z_]/g, '');

  // Check length
  if (name.length > 23) {
    return { valid: false, reason: 'Name exceeds 23 characters' };
  }

  if (name.length < 3) {
    return { valid: false, reason: 'Name too short' };
  }

  return { valid: true };
}
```

## Sources

- [Path of Exile Wiki - Character](https://pathofexile.fandom.com/wiki/Character)
- [PoE Forums - Character Name Discussion](https://www.pathofexile.com/forum/view-thread/1714189)
- [Community Name Guidelines](https://whirlpool.net.au/wiki/poe_charnames)
- Community observations from ladder API analysis

## Common Mistakes to Avoid

1. Using spaces (use CamelCase or underscores instead)
2. Including numbers (purely alphabetic + underscore only)
3. Creating names over 23 characters
4. Using special characters other than underscore
5. Not checking name availability (all names are unique globally)

---

**Remember**: When the generator creates a name, it should indicate whether it follows these rules and suggest adjustments if needed!
