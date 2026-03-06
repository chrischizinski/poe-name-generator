// Initialize the name generator
const generator = new NameGenerator();
let currentGame = 'poe2';
let currentClass = '';
let currentAscendancy = '';

// Icon config (loaded from data/icon-config.json)
let iconConfig = {
  games: { poe1: { logo: '' }, poe2: { logo: '' } },
  classes: { poe1: {}, poe2: {} },
  ascendancies: { poe1: {}, poe2: {} },
  bloodlines: { poe1: {}, poe2: {} }
};

// DOM Elements
const loadingOverlay = document.getElementById('loading-overlay');
const errorMessage = document.getElementById('error-message');
const gameVersionIcon = document.getElementById('game-version-icon');
const classIcon = document.getElementById('class-icon');
const ascendancyIcon = document.getElementById('ascendancy-icon');
const gameSelect = document.getElementById('game-select');
const classSelect = document.getElementById('class-select');
const ascendancyGroup = document.getElementById('ascendancy-group');
const ascendancySelect = document.getElementById('ascendancy-select');
const styleSelect = document.getElementById('style-select');
const stylePreview = document.getElementById('style-preview');
const underscoreCheck = document.getElementById('underscore-check');
const underscoreMode = document.getElementById('underscore-mode');
const customPrefix = document.getElementById('custom-prefix');
const customSuffix = document.getElementById('custom-suffix');
const batchCount = document.getElementById('batch-count');
const generateBtn = document.getElementById('generate-btn');
const generateBatchBtn = document.getElementById('generate-batch-btn');
const regenerateBtn = document.getElementById('regenerate-btn');
const nameDisplay = document.getElementById('name-display');
const nameInfo = document.getElementById('name-info');
const nameLength = document.getElementById('name-length');
const nameValidity = document.getElementById('name-validity');
const copyBtn = document.getElementById('copy-btn');
const historyList = document.getElementById('history-list');
const clearHistoryBtn = document.getElementById('clear-history-btn');
const exportHistoryBtn = document.getElementById('export-history-btn');
const themesList = document.getElementById('themes-list');
const batchResults = document.getElementById('batch-results');
const batchList = document.getElementById('batch-list');
const leagueStatus = document.getElementById('league-status');

// Initialize app
async function init() {
  showLoading(true);
  try {
    await generator.initialize();
    await loadIconConfig();
    populateClasses(currentGame);
    setupEventListeners();
    await loadLeagueStatus();
    updateHistory();
    updateStylePreview();
    updateGameVersionIcon();
    updateClassIcon();
    updateAscendancyIcon();
    showLoading(false);
  } catch (error) {
    showLoading(false);
    showError('Failed to load name generator. Please refresh the page and try again.');
    console.error('Initialization error:', error);
  }
}

function showLoading(show) {
  if (loadingOverlay) {
    loadingOverlay.style.display = show ? 'flex' : 'none';
  }
}

function showError(message) {
  if (errorMessage) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
    setTimeout(() => {
      errorMessage.style.display = 'none';
    }, 5000);
  }
}

async function loadIconConfig() {
  try {
    const response = await fetch('data/icon-config.json');
    if (!response.ok) {
      throw new Error('Failed to load icon config');
    }
    const config = await response.json();
    if (config && typeof config === 'object') {
      iconConfig = config;
    }
  } catch (error) {
    console.warn('Icon config not available, using defaults:', error);
  }
}

async function loadLeagueStatus() {
  if (!leagueStatus) {
    return;
  }
  try {
    const response = await fetch('data/league-config.json');
    if (!response.ok) {
      throw new Error('Failed to load league config');
    }
    const config = await response.json();
    const current = config[currentGame];
    if (!current || !current.current_league) {
      leagueStatus.textContent = 'Updated for current league';
      return;
    }
    const dateSuffix = config.updated_at ? ` (as of ${config.updated_at.split('T')[0]})` : '';
    leagueStatus.textContent = `Updated for ${current.current_league}${dateSuffix}`;
  } catch (error) {
    console.warn('League config not available:', error);
    leagueStatus.textContent = 'Updated for current league';
  }
}

// Icon update functions
function updateGameVersionIcon() {
  const logo = iconConfig.games?.[currentGame]?.logo;
  if (logo) {
    gameVersionIcon.src = logo;
    gameVersionIcon.style.display = 'inline-block';
  } else {
    gameVersionIcon.style.display = 'none';
  }
}

function updateClassIcon() {
  const classIconUrl = iconConfig.classes?.[currentGame]?.[currentClass];
  if (currentClass && classIconUrl) {
    classIcon.src = classIconUrl;
    classIcon.style.display = 'inline-block';
  } else {
    classIcon.style.display = 'none';
  }
}

function updateAscendancyIcon() {
  const ascendancyIconUrl = iconConfig.ascendancies?.[currentGame]?.[currentAscendancy]
    || iconConfig.bloodlines?.[currentGame]?.[currentAscendancy];
  if (currentAscendancy && ascendancyIconUrl) {
    ascendancyIcon.src = ascendancyIconUrl;
    ascendancyIcon.style.display = 'inline-block';
  } else {
    ascendancyIcon.style.display = 'none';
  }
}

// Update style preview
function updateStylePreview() {
  const selectedStyle = styleSelect.value;
  let example = '';
  switch (selectedStyle) {
    case 'simple':
      example = 'e.g., DarkWhisper';
      break;
    case 'compound':
      example = 'e.g., DarkofWhisper';
      break;
    case 'complex':
      example = 'e.g., DarkWhisperExile';
      break;
    case 'mixed':
    default:
      example = 'e.g., Any style';
      break;
  }
  stylePreview.textContent = example;
}

// Populate class dropdown
function populateClasses(game) {
  const classes = generator.getAllClasses(game);
  classSelect.innerHTML = '<option value="">Select a class...</option>';
  classes.forEach(cls => {
    const option = document.createElement('option');
    option.value = cls;
    option.textContent = cls;
    classSelect.appendChild(option);
  });
}

// Populate ascendancy dropdown
function populateAscendancies(game, className) {
  const ascendancies = generator.getAscendancies(game, className);
  const bloodlines = Object.keys(iconConfig.bloodlines?.[game] || {});
  const combined = ascendancies.concat(bloodlines.filter((name) => !ascendancies.includes(name)));
  ascendancySelect.innerHTML = '<option value="">Select an ascendancy...</option>';

  if (combined.length > 0) {
    combined.forEach(asc => {
      const option = document.createElement('option');
      option.value = asc;
      option.textContent = asc;
      ascendancySelect.appendChild(option);
    });
    ascendancyGroup.style.display = 'block';
    ascendancySelect.disabled = false;
  } else {
    ascendancyGroup.style.display = 'none';
    ascendancySelect.disabled = true;
  }
}


// Update themes display
function updateThemes() {
  if (!currentClass) {
    themesList.textContent = 'Select a class';
    return;
  }
  const themes = generator.getClassThemes(currentGame, currentClass, currentAscendancy);
  themesList.innerHTML = themes.map(theme => `<span class="theme-tag">${theme}</span>`).join('');
}

// Generate single name
function generateSingleName() {
  if (!currentClass) return;

  try {
    const style = styleSelect.value;
    const useUnderscore = underscoreCheck.checked
      ? (underscoreMode.value === 'always' ? 'force' : true)
      : false;
    const prefix = customPrefix.value.trim();
    const suffix = customSuffix.value.trim();

    const name = generator.generateName(currentGame, currentClass, currentAscendancy, style, useUnderscore, prefix, suffix);

    nameDisplay.innerHTML = `<div class="generated-name">${name}</div>`;
    copyBtn.style.display = 'inline-block';
    batchResults.style.display = 'none';

    const validation = generator.validateName(name);
    nameInfo.style.display = 'block';
    nameLength.textContent = `Length: ${validation.length}`;
    nameValidity.textContent = validation.valid ? '✓ Valid' : `✗ ${validation.reason}`;
    nameValidity.className = validation.valid ? 'valid' : 'invalid';

    updateHistory();
  } catch (error) {
    showError('Failed to generate name. Please try again.');
    console.error('Generation error:', error);
  }
}

// Generate batch of names
function generateBatch() {
  if (!currentClass) return;

  try {
    const count = parseInt(batchCount.value);
    const style = styleSelect.value;
    const useUnderscore = underscoreCheck.checked
      ? (underscoreMode.value === 'always' ? 'force' : true)
      : false;
    const prefix = customPrefix.value.trim();
    const suffix = customSuffix.value.trim();

    const names = Array.from({ length: count }, () => 
      generator.generateName(currentGame, currentClass, currentAscendancy, style, useUnderscore, prefix, suffix)
    );

    displayBatchNames(names);

    nameDisplay.innerHTML = `<div class="name-placeholder">${count} names generated</div>`;
    copyBtn.style.display = 'none';
    nameInfo.style.display = 'none';
    batchResults.style.display = 'block';

    updateHistory();
  } catch (error) {
    showError('Failed to generate batch. Please try again.');
    console.error('Batch generation error:', error);
  }
}

// Display batch names
function displayBatchNames(names) {
  batchList.innerHTML = names.map((name, index) => {
    const validation = generator.validateName(name);
    const validClass = validation.valid ? 'valid' : 'invalid';
    return `
      <div class="batch-item ${validClass}">
        <span class="batch-name">${name}</span>
        <button class="btn-copy-small" onclick="copyNameAndNotify('${name}', this)">Copy</button>
      </div>`;
  }).join('');
}

// Copy name from batch and show notification
function copyNameAndNotify(name, element) {
  navigator.clipboard.writeText(name).then(() => {
    const originalText = element.textContent;
    element.textContent = 'Copied!';
    element.classList.add('copied');
    setTimeout(() => {
      element.textContent = originalText;
      element.classList.remove('copied');
    }, 1500);
  }).catch(err => {
    console.error('Failed to copy:', err);
    showError('Failed to copy to clipboard');
  });
}
window.copyNameAndNotify = copyNameAndNotify;

// Copy main name to clipboard
function copyToClipboard(text) {
  if (!text) {
    const nameElement = document.querySelector('.generated-name');
    text = nameElement ? nameElement.textContent : '';
  }
  if (!text) return;

  navigator.clipboard.writeText(text).then(showCopyFeedback)
    .catch(err => {
      console.error('Failed to copy:', err);
      showError('Failed to copy to clipboard');
    });
}

// Show feedback on main copy button
function showCopyFeedback() {
  const originalText = copyBtn.textContent;
  copyBtn.textContent = 'Copied!';
  copyBtn.classList.add('copied');
  setTimeout(() => {
    copyBtn.textContent = originalText;
    copyBtn.classList.remove('copied');
  }, 1500);
}

// Update history display
function updateHistory() {
  const history = generator.getHistory(15);
  if (history.length === 0) {
    historyList.innerHTML = '<div class="history-empty">No names generated yet</div>';
    if (exportHistoryBtn) exportHistoryBtn.style.display = 'none';
    return;
  }
  
  if (exportHistoryBtn) exportHistoryBtn.style.display = 'inline-block';
  
  historyList.innerHTML = history.map(item => `
    <div class="history-item" onclick="copyToClipboard('${item.name}')" role="listitem" tabindex="0" 
         onkeypress="if(event.key==='Enter') copyToClipboard('${item.name}')">
      <span class="history-name">${item.name}</span>
      <span class="history-meta">${item.game.toUpperCase()} / ${item.class}</span>
    </div>
  `).join('');
}

// Export history as JSON
function exportHistory() {
  try {
    const data = generator.exportHistory();
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `poe-names-${new Date().toISOString().split('T')[0]}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  } catch (error) {
    showError('Failed to export history');
    console.error('Export error:', error);
  }
}

// Debounce helper
function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

// Validate custom input in real-time
function validateCustomInput(input) {
  const value = input.value;
  const sanitized = value.replace(/[^a-zA-Z]/g, '');
  if (value !== sanitized) {
    input.value = sanitized;
  }
}

// Setup event listeners
function setupEventListeners() {
  gameSelect.addEventListener('change', (e) => {
    currentGame = e.target.value;
    currentClass = '';
    currentAscendancy = '';
    classSelect.value = '';
    ascendancySelect.value = '';
    ascendancyGroup.style.display = 'none';
    ascendancySelect.disabled = true;
    populateClasses(currentGame);
    generateBtn.disabled = true;
    generateBatchBtn.disabled = true;
    nameDisplay.innerHTML = '<div class="name-placeholder">Select a class to begin</div>';
    copyBtn.style.display = 'none';
    nameInfo.style.display = 'none';
    batchResults.style.display = 'none';
    updateThemes();
    updateGameVersionIcon();
    updateClassIcon();
    updateAscendancyIcon();
    loadLeagueStatus();
  });

  classSelect.addEventListener('change', (e) => {
    currentClass = e.target.value;
    currentAscendancy = '';
    ascendancySelect.value = '';
    const isClassSelected = !!currentClass;
    generateBtn.disabled = !isClassSelected;
    generateBatchBtn.disabled = !isClassSelected;
    nameDisplay.innerHTML = isClassSelected
      ? '<div class="name-placeholder">Ready to generate</div>'
      : '<div class="name-placeholder">Select a class to begin</div>';
    copyBtn.style.display = 'none';
    nameInfo.style.display = 'none';
    batchResults.style.display = 'none';
    populateAscendancies(currentGame, currentClass);
    updateThemes();
    updateClassIcon();
    updateAscendancyIcon();
  });

  ascendancySelect.addEventListener('change', (e) => {
    currentAscendancy = e.target.value;
    updateThemes();
    updateAscendancyIcon();
  });

  styleSelect.addEventListener('change', updateStylePreview);

  generateBtn.addEventListener('click', generateSingleName);
  generateBatchBtn.addEventListener('click', generateBatch);
  regenerateBtn.addEventListener('click', generateBatch);
  copyBtn.addEventListener('click', () => copyToClipboard());
  
  clearHistoryBtn.addEventListener('click', () => {
    if (confirm('Are you sure you want to clear all history?')) {
      generator.clearHistory();
      updateHistory();
    }
  });

  if (exportHistoryBtn) {
    exportHistoryBtn.addEventListener('click', exportHistory);
  }

  // Input validation for custom fields
  const debouncedValidation = debounce(validateCustomInput, 300);
  customPrefix.addEventListener('input', () => debouncedValidation(customPrefix));
  customSuffix.addEventListener('input', () => debouncedValidation(customSuffix));

  // Keyboard shortcuts
  document.addEventListener('keydown', (e) => {
    if (e.code === 'Space' && e.target.tagName !== 'INPUT' && e.target.tagName !== 'SELECT') {
      e.preventDefault();
      if (!generateBtn.disabled) generateBtn.click();
    }
    if (e.code === 'Enter' && e.target.tagName !== 'INPUT' && e.target.tagName !== 'SELECT') {
      e.preventDefault();
      if (!generateBtn.disabled) generateBtn.click();
    }
  });
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', init);
window.copyToClipboard = copyToClipboard;

// Register service worker for PWA support
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('/sw.js')
      .then((registration) => {
        console.log('ServiceWorker registered:', registration.scope);
      })
      .catch((error) => {
        console.log('ServiceWorker registration failed:', error);
      });
  });
}
