function initPaletteSwitcher() {
  const palettes = [
    "1-TrustNavy",
    "2-TechPurple",
    "3-PremiumMinimal",
    "4-AthleticVolt",
    "5-AcademicForest"
  ];

  // Try to load palette/theme from URL first, then localStorage
  const urlParams = new URLSearchParams(window.location.search);
  let currentPalette = urlParams.get('palette') || localStorage.getItem('coach-palette') || palettes[0];
  let currentTheme = urlParams.get('theme') || localStorage.getItem('theme') || 'auto';

  if (!palettes.includes(currentPalette)) {
    currentPalette = palettes[0];
  }

  // Load palette CSS files (light and dark variables are handled by media queries or html[data-theme] in the css)
  palettes.forEach(p => {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = `_static/palettes/${p}.css`;
    document.head.appendChild(link);
  });

  function applyPalette(palette) {
    document.documentElement.setAttribute('data-palette', palette);
    localStorage.setItem('coach-palette', palette);
    
    // Update URL if it has palette
    const url = new URL(window.location);
    if (url.searchParams.has('palette')) {
        url.searchParams.set('palette', palette);
        window.history.replaceState({}, '', url);
    }
  }

  applyPalette(currentPalette);

  // Create UI
  const ui = document.createElement('div');
  ui.id = 'palette-preview';
  ui.innerHTML = `
    <div class="palette-controls">
      <span class="palette-label">Palette</span>
      ${palettes.map((p, i) => `<button class="palette-btn" data-palette="${p}" title="${p}">${i + 1}</button>`).join('')}
    </div>
  `;
  document.body.appendChild(ui);

  // Event Listeners
  document.querySelectorAll('.palette-btn').forEach(btn => {
    btn.addEventListener('click', (e) => {
      applyPalette(e.target.dataset.palette);
      updateActiveBtn(e.target.dataset.palette);
    });
  });

  function updateActiveBtn(activePalette) {
    document.querySelectorAll('.palette-btn').forEach(btn => {
      if (btn.dataset.palette === activePalette) {
        btn.classList.add('active');
      } else {
        btn.classList.remove('active');
      }
    });
  }

  updateActiveBtn(currentPalette);

  // Keyboard shortcuts
  document.addEventListener('keydown', (e) => {
    // Ignore if focusing an input
    if (['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName)) return;
    
    const num = parseInt(e.key);
    if (num >= 1 && num <= 5) {
      const palette = palettes[num - 1];
      applyPalette(palette);
      updateActiveBtn(palette);
    }
  });
}

document.addEventListener('DOMContentLoaded', initPaletteSwitcher);
