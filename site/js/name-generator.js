class NameGenerator {
  constructor() {
    this.nameData = null;
    this.history = [];
    this.MAX_LENGTH = 23;  // PoE's max character name length
    this.MIN_LENGTH = 3;
    this.underscoreRates = {
      poe1: 0.28,
      poe2: 0.24,
      default: 0.26
    };
    this.STORAGE_KEY = 'poe_name_generator_history';
    this.MAX_HISTORY = 50;
  }

  async initialize() {
    try {
      const response = await fetch('data/name-components.json');
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      this.nameData = await response.json();
      
      // Validate data structure
      if (!this.nameData || typeof this.nameData !== 'object') {
        throw new Error('Invalid data format');
      }
      
      // Load history from localStorage
      this.loadHistory();
      
      return true;
    } catch (error) {
      console.error('Failed to load name data:', error);
      throw error; // Re-throw to handle in UI
    }
  }

  generateName(game, className, ascendancyName, style = 'mixed', useUnderscore = false, customPrefix = '', customSuffix = '') {
    if (!this.nameData) {
      throw new Error('Name data not loaded');
    }

    const classData = this.getClassData(game, className, ascendancyName);
    if (!classData) {
      throw new Error('Invalid class selection');
    }

    // Clean and validate custom inputs
    customPrefix = this.sanitizeInput(customPrefix);
    customSuffix = this.sanitizeInput(customSuffix);

    let generatedName;
    let attempts = 0;
    const maxAttempts = 10;

    // Keep trying until we get a valid name (within length limits)
    do {
      // If custom prefix or suffix provided, use custom generation
      const useUnderscoreResolved = this.shouldUseUnderscore(game, useUnderscore);
      if (customPrefix || customSuffix) {
        generatedName = this.generateCustom(classData, useUnderscoreResolved, customPrefix, customSuffix);
      } else {
        const randomStyle = Math.random();

        if (style === 'simple' || (style === 'mixed' && randomStyle < 0.5)) {
          // Simple: Prefix + Suffix (most common)
          generatedName = this.generateSimple(classData, useUnderscoreResolved);
        } else if (style === 'compound' || (style === 'mixed' && randomStyle < 0.8)) {
          // Compound: With connector words
          generatedName = this.generateCompound(classData, useUnderscoreResolved);
        } else {
          // Complex: With titles (careful about length)
          generatedName = this.generateComplex(classData, useUnderscoreResolved);
        }
      }

      attempts++;
    } while (!this.validateName(generatedName).valid && attempts < maxAttempts);

    // If still invalid after max attempts, generate a simple short name
    if (!this.validateName(generatedName).valid) {
      if (customPrefix || customSuffix) {
        // Try simpler custom combination
        generatedName = this.generateCustom(classData, false, customPrefix, customSuffix, true);
      } else {
        generatedName = this.generateSimple(classData, false, true); // Force short
      }
    }

    // Clean the name to ensure it's PoE-compliant
    generatedName = this.cleanName(generatedName);

    // Add to history
    this.addToHistory({
      name: generatedName,
      game: game,
      class: className,
      ascendancy: ascendancyName || null,
      timestamp: new Date().toISOString(),
      length: generatedName.length,
      valid: this.validateName(generatedName).valid
    });

    return generatedName;
  }

  sanitizeInput(input) {
    if (!input || typeof input !== 'string') {
      return '';
    }
    // Remove any non-letter characters except underscore
    return input.replace(/[^a-zA-Z]/g, '').substring(0, 12);
  }

  addToHistory(entry) {
    this.history.push(entry);
    
    // Keep only last MAX_HISTORY entries
    if (this.history.length > this.MAX_HISTORY) {
      this.history = this.history.slice(-this.MAX_HISTORY);
    }
    
    // Save to localStorage
    this.saveHistory();
  }

  saveHistory() {
    try {
      localStorage.setItem(this.STORAGE_KEY, JSON.stringify(this.history));
    } catch (error) {
      console.warn('Failed to save history to localStorage:', error);
    }
  }

  loadHistory() {
    try {
      const stored = localStorage.getItem(this.STORAGE_KEY);
      if (stored) {
        this.history = JSON.parse(stored);
      }
    } catch (error) {
      console.warn('Failed to load history from localStorage:', error);
      this.history = [];
    }
  }

  getClassData(game, className, ascendancyName) {
    if (!this.nameData || !this.nameData[game] || !this.nameData[game][className]) {
      return null;
    }
    const baseClass = this.nameData[game][className];
    if (ascendancyName && baseClass.ascendancies && baseClass.ascendancies[ascendancyName]) {
      return baseClass.ascendancies[ascendancyName];
    }
    if (ascendancyName) {
      const bloodlineData = this.nameData.bloodlines?.[game]?.[ascendancyName];
      if (bloodlineData) {
        return this.mergeClassData(baseClass, bloodlineData);
      }
    }

    const combinedThemes = new Set();
    if (baseClass.ascendancies) {
      Object.values(baseClass.ascendancies).forEach((asc) => {
        (asc.themes || []).forEach((theme) => combinedThemes.add(theme));
      });
    }

    return {
      ...baseClass,
      themes: Array.from(combinedThemes)
    };
  }

  mergeClassData(baseClass, overlay) {
    const mergeList = (baseList, overlayList) => {
      return Array.from(new Set([...(baseList || []), ...(overlayList || [])]));
    };

    return {
      ...baseClass,
      themes: mergeList(baseClass.themes, overlay.themes),
      prefixes: mergeList(baseClass.prefixes, overlay.prefixes),
      suffixes: mergeList(baseClass.suffixes, overlay.suffixes)
    };
  }

  generateCustom(classData, useUnderscore = false, customPrefix = '', customSuffix = '', forceShort = false) {
    const separator = useUnderscore ? '_' : '';
    const prefixes = classData.prefixes || classData.themes || [''];
    const suffixes = classData.suffixes || classData.themes || [''];

    // If both custom prefix and suffix provided, just combine them
    if (customPrefix && customSuffix) {
      return this.capitalize(customPrefix) + separator + this.capitalize(customSuffix);
    }

    // If only custom prefix, generate a suffix
    if (customPrefix) {
      const suffix = forceShort
        ? this.randomChoice(suffixes.filter(s => s.length <= 6))
        : this.randomChoice(suffixes);
      return this.capitalize(customPrefix) + separator + this.capitalize(suffix);
    }

    // If only custom suffix, generate a prefix
    if (customSuffix) {
      const prefix = forceShort
        ? this.randomChoice(prefixes.filter(p => p.length <= 5))
        : this.randomChoice(prefixes);
      return this.capitalize(prefix) + separator + this.capitalize(customSuffix);
    }

    // Shouldn't reach here, but fallback to simple
    return this.generateSimple(classData, useUnderscore, forceShort);
  }

  generateSimple(classData, useUnderscore = false, forceShort = false) {
    const prefixes = classData.prefixes || classData.themes || [''];
    const suffixes = classData.suffixes || classData.themes || [''];
    // Select prefix and suffix, preferring shorter ones if forced
    const prefix = forceShort
      ? this.randomChoice(prefixes.filter(p => p.length <= 4))
      : this.randomChoice(prefixes);
    const suffix = forceShort
      ? this.randomChoice(suffixes.filter(s => s.length <= 6))
      : this.randomChoice(suffixes);

    const separator = useUnderscore ? '_' : '';

    return this.capitalize(prefix) + separator + this.capitalize(suffix);
  }

  generateCompound(classData, useUnderscore = false) {
    const prefixes = classData.prefixes || classData.themes || [''];
    const suffixes = classData.suffixes || classData.themes || [''];
    const prefix = this.randomChoice(prefixes);
    const suffix = this.randomChoice(suffixes);

    if (useUnderscore) {
      return `${this.capitalize(prefix)}_${this.capitalize(suffix)}`;
    } else {
      // Use 'of' or 'the' as connector without spaces (e.g., DarkofShadows)
      const connector = Math.random() < 0.5 ? 'of' : 'the';
      return `${this.capitalize(prefix)}${connector}${this.capitalize(suffix)}`;
    }
  }

  generateComplex(classData, useUnderscore = false) {
    const prefixes = classData.prefixes || classData.themes || [''];
    const suffixes = classData.suffixes || classData.themes || [''];
    const prefix = this.randomChoice(prefixes.filter(p => p.length <= 5));
    const suffix = this.randomChoice(suffixes.filter(s => s.length <= 6));
    const title = this.randomChoice(this.nameData.titles.filter(t => t.length <= 7));

    const separator = useUnderscore ? '_' : '';

    // No spaces allowed - combine everything
    // Example: DarkWhisperExile or DarktheExile
    const useTitleFirst = Math.random() < 0.3;

    if (useTitleFirst) {
      return `${title}${separator}${this.capitalize(prefix)}${this.capitalize(suffix)}`;
    } else {
      return `${this.capitalize(prefix)}${this.capitalize(suffix)}${separator}${title}`;
    }
  }

  generateBatch(game, className, ascendancyName, count = 10) {
    const names = [];
    for (let i = 0; i < count; i++) {
      names.push(this.generateName(game, className, ascendancyName, 'mixed'));
    }
    return names;
  }

  shouldUseUnderscore(game, useUnderscore) {
    if (useUnderscore === 'force') {
      return true;
    }
    if (!useUnderscore) {
      return false;
    }
    const rate = this.underscoreRates[game] ?? this.underscoreRates.default;
    return Math.random() < rate;
  }

  randomChoice(array) {
    if (!array || array.length === 0) {
      return '';
    }
    return array[Math.floor(Math.random() * array.length)];
  }

  capitalize(str) {
    if (!str) {
      return '';
    }
    return str.charAt(0).toUpperCase() + str.slice(1).toLowerCase();
  }

  cleanName(name) {
    // Remove any spaces, numbers, and special chars except underscore
    // PoE only allows: letters (a-z, A-Z) and underscore (_)
    name = name.replace(/[^a-zA-Z_]/g, '');

    // Ensure proper capitalization (CamelCase or Underscore_Case)
    if (name.includes('_')) {
      // Capitalize each segment around underscores
      return name.split('_').map(part => this.capitalize(part)).join('_');
    }

    return name;
  }

  validateName(name) {
    // Clean first
    name = this.cleanName(name);

    // Check length
    if (name.length < this.MIN_LENGTH) {
      return {
        valid: false,
        reason: `Name too short (min ${this.MIN_LENGTH} characters)`,
        length: name.length
      };
    }

    if (name.length > this.MAX_LENGTH) {
      return {
        valid: false,
        reason: `Name too long (max ${this.MAX_LENGTH} characters)`,
        length: name.length
      };
    }

    // Check for invalid characters (should be clean by now, but double-check)
    if (!/^[a-zA-Z_]+$/.test(name)) {
      return {
        valid: false,
        reason: 'Name contains invalid characters (only letters and underscore allowed)',
        length: name.length
      };
    }

    return {
      valid: true,
      length: name.length
    };
  }

  getHistory(limit = 10) {
    return this.history.slice(-limit).reverse();
  }

  clearHistory() {
    this.history = [];
    this.saveHistory();
  }

  exportHistory() {
    return {
      version: '1.0',
      exported: new Date().toISOString(),
      count: this.history.length,
      names: this.history
    };
  }

  getClassThemes(game, className, ascendancyName) {
    if (!this.nameData || !this.nameData[game] || !this.nameData[game][className]) {
      return [];
    }
    const classData = this.getClassData(game, className, ascendancyName);
    if (!classData) {
      return [];
    }
    return classData.themes || [];
  }

  getAllClasses(game) {
    if (!this.nameData || !this.nameData[game]) {
      return [];
    }
    return Object.keys(this.nameData[game]);
  }

  getAscendancies(game, className) {
    if (!this.nameData || !this.nameData[game] || !this.nameData[game][className] || !this.nameData[game][className].ascendancies) {
      return [];
    }
    return Object.keys(this.nameData[game][className].ascendancies);
  }
}
