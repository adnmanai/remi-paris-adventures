const UI_TEXT = {
  fr: {
    eyebrow: 'Éveil 0–3 ans • Paris',
    seriesTitle: 'Les Petites Aventures de Rémi à Paris',
    navBooks: 'Bibliothèque',
    navCast: 'Les Amis',
    parentsBtn: 'Parents (2s)',
    seasonBadge: 'Saison 1 • Trilingue FR / EN / AR',
    heroHeading: 'Des histoires douces et malicieuses dans le Paris de Rémi',
    heroSub: 'Choisis un album pour lire mot à mot, écouter et toucher les personnages. Bascule instantanément en français, anglais ou arabe vocalisé (RTL).',
    readStory1: 'Lire l’histoire 1',
    meetCast: 'Découvrir la bande',
    shelfReadyTitle: 'Albums interactifs — Saison 1',
    shelfReadySub: 'Format carré 8.5" × 8.5" • 24 pages • Miroir RTL',
    shelfSoonTitle: 'Prochaines sorties — Saison 1 (Mois 4 & 5)',
    shelfSoonSub: 'Scripts trilingues approuvés',
    backShelf: 'Bibliothèque',
    artStyleSoft: 'Style : Doux',
    artStyleAlt: 'Style : Encadré',
    printGuide: 'Repères Print',
    readAlong: 'Écouter & Suivre',
    stopReadAlong: 'Arrêter',
    castHeading: 'La Bande de Rémi à Paris',
    castSub: 'Design bilatéral symétrique (Miroir RTL) • Touche un ami !',
    sheetsHeading: 'Planches & Feuilles de Modèle',
    studioTitle: 'Espace Parents & Édition Print',
    monthLabel: (n) => `Mois ${n}`,
    spreadLabel: (cur, total, pages) => `Planche ${cur} / ${total} • Pages ${pages.join('–')}`,
    illustratedBadge: 'Planches illustrées',
    briefBadge: 'Mode Storyboard',
    openBook: 'Ouvrir l’album →',
    rtlFlipped: 'Miroir RTL actif',
    rtlCentered: 'Composition centrée',
    lfPrompt: 'Cherche et touche les 4 trésors !',
    lfDone: 'Bravo ! Tu as tout trouvé ! 🎉',
    gateHint: 'Maintiens 2 secondes pour l’espace Parents'
  },
  en: {
    eyebrow: 'Ages 0–3 • Paris',
    seriesTitle: "Rémi's Little Parisian Adventures",
    navBooks: 'Bookshelf',
    navCast: 'Friends',
    parentsBtn: 'Parents (2s)',
    seasonBadge: 'Season 1 • Trilingual FR / EN / AR',
    heroHeading: 'Gentle, playful stories across Rémi’s Paris',
    heroSub: 'Tap any storybook for word-by-word read-along, touch animations, and instant switching between French, English, and vocalized Arabic (RTL).',
    readStory1: 'Read Story 1',
    meetCast: 'Meet the Cast',
    shelfReadyTitle: 'Interactive Storybooks — Season 1',
    shelfReadySub: '8.5" × 8.5" Square • 24 Pages • RTL Mirror Ready',
    shelfSoonTitle: 'Coming Next — Season 1 (Months 4 & 5)',
    shelfSoonSub: 'Trilingual scripts approved',
    backShelf: 'Bookshelf',
    artStyleSoft: 'Style: Soft',
    artStyleAlt: 'Style: Framed',
    printGuide: 'Print Guides',
    readAlong: 'Read Along',
    stopReadAlong: 'Stop',
    castHeading: 'Rémi’s Parisian Friends',
    castSub: 'Strictly symmetric designs (RTL Mirror Safe) • Tap a friend!',
    sheetsHeading: 'Character & Comic Production Sheets',
    studioTitle: 'Parents & Print Edition Specs',
    monthLabel: (n) => `Month ${n}`,
    spreadLabel: (cur, total, pages) => `Spread ${cur} / ${total} • Pages ${pages.join('–')}`,
    illustratedBadge: 'Illustrated Art',
    briefBadge: 'Storyboard Preview',
    openBook: 'Open book →',
    rtlFlipped: 'RTL Mirror Active',
    rtlCentered: 'Centered Layout',
    lfPrompt: 'Look and tap all 4 treasures!',
    lfDone: 'Hooray! You found them all! 🎉',
    gateHint: 'Press and hold 2 seconds for Parents area'
  },
  ar: {
    eyebrow: 'لِلْأَطْفَالِ ٠–٣ سَنَوَاتٍ • بَارِيسُ',
    seriesTitle: 'مُغَامَرَاتُ رِيمِي الصَّغِيرَةُ فِي بَارِيسَ',
    navBooks: 'الْمَكْتَبَةُ',
    navCast: 'الْأَصْدِقَاءُ',
    parentsBtn: 'لِلْوَالِدَيْنِ (٢ ث)',
    seasonBadge: 'الْمَوْسِمُ ١ • ثُلَاثِيُّ اللُّغَةِ (عَرَبِيٌّ بِالتَّشْكِيلِ)',
    heroHeading: 'قِصَصٌ لَطِيفَةٌ وَمَرِحَةٌ فِي بَارِيسَ مَعَ رِيمِي',
    heroSub: 'اِخْتَرْ قِصَّةً لِلْقِرَاءَةِ كَلِمَةً بِكَلِمَةٍ، وَلَمْسِ الشَّخْصِيَّاتِ، وَالتَّبْدِيلِ الْفَوْرِيِّ بَيْنَ الْفَرَنْسِيَّةِ وَالْإِنْجِلِيزِيَّةِ وَالْعَرَبِيَّةِ الْمُشَكَّلَةِ.',
    readStory1: 'اِقْرَأِ الْقِصَّةَ ١',
    meetCast: 'تَعَرَّفْ عَلَى الْأَصْدِقَاءِ',
    shelfReadyTitle: 'الْقِصَصُ التَّفَاعُلِيَّةُ — الْمَوْسِمُ ١',
    shelfReadySub: 'مَقَاسٌ مُرَبَّعٌ 8.5" × 8.5" • ٢٤ صَفْحَةً • عَكْسٌ مِرْآتِيٌّ RTL',
    shelfSoonTitle: 'قَرِيبًا — الْمَوْسِمُ ١ (الشَّهْرَانِ ٤ وَ٥)',
    shelfSoonSub: 'النُّصُوصُ الثُّلَاثِيَّةُ جَاهِزَةٌ',
    backShelf: 'الْمَكْتَبَةُ',
    artStyleSoft: 'النَّمَطُ: نَاعِمٌ',
    artStyleAlt: 'النَّمَطُ: مُؤَطَّرٌ',
    printGuide: 'حُدُودُ الطِّبَاعَةِ',
    readAlong: 'اِسْتَمِعْ وَتَابِعْ',
    stopReadAlong: 'إِيقَافٌ',
    castHeading: 'أَصْدِقَاءُ رِيمِي فِي بَارِيسَ',
    castSub: 'تَصْمِيمٌ مُتَمَاثِلٌ لِلْقِرَاءَةِ مِنَ الْيَمِينِ لِلْيَسَارِ • اِلْمِسْ صَدِيقًا!',
    sheetsHeading: 'لَوْحَاتُ الشَّخْصِيَّاتِ وَالْقِصَّةِ',
    studioTitle: 'مِسَاحَةُ الْوَالِدَيْنِ وَالطِّبَاعَةِ',
    monthLabel: (n) => `الشَّهْرُ ${n}`,
    spreadLabel: (cur, total, pages) => `اللَّوْحَةُ ${cur} / ${total} • الصَّفَحَاتُ ${pages.join('–')}`,
    illustratedBadge: 'رُسُومَاتٌ جَاهِزَةٌ',
    briefBadge: 'مُعَايَنَةُ السِّينَارْيُو',
    openBook: '← اِفْتَحِ الْقِصَّةَ',
    rtlFlipped: 'عَكْسٌ مِرْآتِيٌّ RTL',
    rtlCentered: 'تَكْوِينٌ مُتَوَسِّطٌ',
    lfPrompt: 'اِبْحَثْ وَاِلْمِسِ الْأَشْيَاءَ الْأَرْبَعَةَ!',
    lfDone: 'أَحْسَنْتَ! وَجَدْتَهَا كُلَّهَا! 🎉',
    gateHint: 'اِضْغَطْ لِمُدَّةِ ثَانِيَتَيْنِ لِفَتْحِ مِسَاحَةِ الْوَالِدَيْنِ'
  }
};

const LOOK_FIND_ITEMS = {
  story_01: [
    { emoji: '🥐', labels: { fr: 'Le croissant', en: 'The croissant', ar: 'الْكُرُوَاسَانُ' } },
    { emoji: '✨', labels: { fr: 'La miette', en: 'The crumb', ar: 'الْفُتَاتُ' } },
    { emoji: '🐦', labels: { fr: 'Le pigeon', en: 'The pigeon', ar: 'الْحَمَامَةُ' } },
    { emoji: '🪑', labels: { fr: 'Le banc', en: 'The bench', ar: 'الْمَقْعَدُ' } }
  ],
  story_02: [
    { emoji: '🫧', labels: { fr: 'La bulle', en: 'The bubble', ar: 'الْفُقَّاعَةُ' } },
    { emoji: '🧼', labels: { fr: 'Le savon', en: 'The soap', ar: 'الصَّابُونُ' } },
    { emoji: '🧺', labels: { fr: 'La serviette', en: 'The towel', ar: 'الْمِنْشَفَةُ' } },
    { emoji: '🦆', labels: { fr: 'Le canard', en: 'The duck', ar: 'الْبَطَّةُ' } }
  ],
  story_03: [
    { emoji: '🧺', labels: { fr: 'Le panier', en: 'The basket', ar: 'السَّلَّةُ' } },
    { emoji: '🍓', labels: { fr: 'La fraise', en: 'The strawberry', ar: 'الْفَرَاوِلَةُ' } },
    { emoji: '🧦', labels: { fr: 'La chaussette', en: 'The sock', ar: 'الْجَوْرَبُ' } },
    { emoji: '🪶', labels: { fr: 'La plume', en: 'The feather', ar: 'الرِّيشَةُ' } }
  ]
};

const state = {
  lang: localStorage.getItem('remi_lang') || 'fr',
  view: 'bookshelf',
  stories: [],
  upcoming: [],
  castData: null,
  currentStory: null,
  spreadIndex: 0,
  artVariant: 'primary',
  showPodGuides: false,
  readingTimers: [],
  isPlaying: false,
  foundSet: new Set()
};

// Lightweight Web Audio synthesizer for toddler-friendly chimes & pops (zero external audio dependencies)
let audioCtx = null;
function playTone(type) {
  try {
    if (!audioCtx) {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      audioCtx = new Ctx();
    }
    if (audioCtx.state === 'suspended') audioCtx.resume();
    const now = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.connect(gain);
    gain.connect(audioCtx.destination);

    if (type === 'hero') {
      osc.type = 'sine';
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.exponentialRampToValueAtTime(783.99, now + 0.14);
      gain.gain.setValueAtTime(0.16, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.24);
      osc.start(now);
      osc.stop(now + 0.25);
    } else if (type === 'prop') {
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(659.25, now);
      osc.frequency.exponentialRampToValueAtTime(987.77, now + 0.12);
      gain.gain.setValueAtTime(0.15, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
      osc.start(now);
      osc.stop(now + 0.23);
    } else {
      osc.type = 'sine';
      osc.frequency.setValueAtTime(587.33, now);
      osc.frequency.setValueAtTime(880, now + 0.1);
      gain.gain.setValueAtTime(0.14, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.3);
      osc.start(now);
      osc.stop(now + 0.32);
    }
  } catch (_) {
    // Ignore audio context blocks
  }
}

function getLangMeta(story, lang) {
  return (story.supported_languages || []).find((l) => l.code === lang) || story.supported_languages[0];
}

function applyLanguage(lang) {
  state.lang = lang;
  localStorage.setItem('remi_lang', lang);
  const isRtl = lang === 'ar';
  document.documentElement.lang = lang;
  document.documentElement.dir = isRtl ? 'rtl' : 'ltr';

  document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.lang === lang);
  });

  const t = UI_TEXT[lang];
  document.getElementById('seriesTitle').textContent = t.seriesTitle;
  document.getElementById('heroHeading').textContent = t.heroHeading;
  document.getElementById('heroSub').textContent = t.heroSub;

  document.querySelectorAll('[data-i18n]').forEach((el) => {
    const key = el.dataset.i18n;
    if (typeof t[key] === 'string') {
      el.textContent = t[key];
    }
  });

  renderBookshelf();
  if (state.castData) renderCast();
  if (state.currentStory && state.view === 'reader') {
    stopReadAlong();
    renderSpread();
  }
}

function switchView(viewName) {
  state.view = viewName;
  stopReadAlong();
  document.querySelectorAll('.view').forEach((v) => v.classList.remove('active'));
  document.getElementById(`${viewName}View`).classList.add('active');
  document.querySelectorAll('.tab-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.view === viewName);
  });
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function renderBookshelf() {
  const t = UI_TEXT[state.lang];
  const grid = document.getElementById('booksGrid');
  grid.innerHTML = '';

  state.stories.forEach((story) => {
    const langMeta = getLangMeta(story, state.lang);
    const otherTitles = story.supported_languages
      .filter((l) => l.code !== state.lang)
      .map((l) => l.title)
      .join(' • ');

    const card = document.createElement('article');
    card.className = 'book-card';
    card.innerHTML = `
      <div class="book-cover-wrap">
        <img class="book-cover-img" src="${story.cover_image}" alt="${langMeta.title}" />
        <span class="book-month-tag">${t.monthLabel(story.month)}</span>
        <span class="book-art-badge">${story.has_illustrated_panels ? t.illustratedBadge : t.briefBadge}</span>
      </div>
      <div class="book-info">
        <h4>${langMeta.title}</h4>
        <div class="book-sub-titles">${otherTitles}</div>
        <div class="book-footer-row">
          <span>${story.pod_page_count}p • ${story.age_range}</span>
          <span>${t.openBook}</span>
        </div>
      </div>
    `;
    card.addEventListener('click', () => openStory(story.story_id));
    grid.appendChild(card);
  });

  const upGrid = document.getElementById('upcomingGrid');
  upGrid.innerHTML = '';
  state.upcoming.forEach((item) => {
    const card = document.createElement('div');
    card.className = 'upcoming-card';
    card.innerHTML = `
      <img class="upcoming-thumb" src="${item.cover}" alt="${item.titles[state.lang]}" />
      <div>
        <h4>${t.monthLabel(item.month)} — ${item.titles[state.lang]}</h4>
        <p>${item.theme[state.lang]}</p>
      </div>
    `;
    upGrid.appendChild(card);
  });
}

async function openStory(storyId) {
  const res = await fetch(`/api/stories/${storyId}`);
  state.currentStory = await res.json();
  state.spreadIndex = 0;
  state.artVariant = 'primary';
  state.foundSet.clear();
  switchView('reader');
  renderSpread();
}

function renderSpread() {
  const story = state.currentStory;
  if (!story) return;
  const t = UI_TEXT[state.lang];
  const isRtl = state.lang === 'ar';
  const spread = story.spreads[state.spreadIndex];
  const langMeta = getLangMeta(story, state.lang);

  document.getElementById('readerStoryTitle').textContent = langMeta.title;
  const pages = isRtl ? spread.pod_pages_rtl : spread.pod_pages_ltr;
  document.getElementById('readerPageBadge').textContent = t.spreadLabel(
    spread.spread_number,
    story.spreads.length,
    pages
  );

  // Story 01 Art Style toggle (Spreads 1-6 have soft + framed alt)
  const artToggle = document.getElementById('artStyleToggle');
  const hasAlt = spread.preview_art && spread.preview_art.alt !== spread.preview_art.primary;
  artToggle.style.display = hasAlt ? 'inline-flex' : 'none';
  artToggle.textContent = state.artVariant === 'primary' ? t.artStyleSoft : t.artStyleAlt;

  // Spread canvas content
  const imgEl = document.getElementById('spreadImage');
  const briefEl = document.getElementById('artBriefCard');
  const lfEl = document.getElementById('lookFindStage');
  const heroSpot = document.getElementById('hotspotHero');
  const propSpot = document.getElementById('hotspotProp');

  const isLookFind = spread.spread_number === 11;
  const shouldMirror = isRtl && spread.rtl_mirror_safe;

  if (isLookFind) {
    imgEl.style.display = 'none';
    briefEl.style.display = 'none';
    lfEl.style.display = 'flex';
    heroSpot.style.display = 'none';
    propSpot.style.display = 'none';
    renderLookFind(story.story_id);
  } else if (spread.preview_art) {
    lfEl.style.display = 'none';
    briefEl.style.display = 'none';
    imgEl.style.display = 'block';
    imgEl.src = state.artVariant === 'alt' ? spread.preview_art.alt : spread.preview_art.primary;
    imgEl.className = 'spread-image';
    if (spread.preview_art.focus === 'nest') imgEl.classList.add('focus-nest');
    if (shouldMirror) imgEl.classList.add('rtl-mirrored');
    positionHotspots(spread, shouldMirror);
  } else {
    lfEl.style.display = 'none';
    imgEl.style.display = 'none';
    briefEl.style.display = 'flex';
    const briefImg = document.getElementById('briefPortrait');
    briefImg.src = story.cover_image;
    briefImg.className = 'brief-portrait' + (shouldMirror ? ' rtl-mirrored' : '');
    document.getElementById('briefPropTag').textContent = spread.layers?.interactive_prop?.id || 'prop';
    document.getElementById('briefRtlTag').textContent = shouldMirror ? t.rtlFlipped : t.rtlCentered;
    document.getElementById('briefNotes').textContent = spread.rtl_notes || '';
    positionHotspots(spread, shouldMirror);
  }

  // POD guide info
  document.getElementById('podOverlay').classList.toggle('visible', state.showPodGuides);
  document.getElementById('podRtlStatus').textContent = spread.rtl_mirror_safe
    ? `Pages ${pages.join('–')} • RTL Mirror Safe`
    : `Pages ${pages.join('–')} • Centered (No Mirror)`;

  // RTL mirror pill
  document.getElementById('rtlMirrorIndicator').textContent = shouldMirror ? t.rtlFlipped : t.rtlCentered;

  // Render word-by-word read-along spans
  const loc = spread.localization[state.lang];
  const wordsWrap = document.getElementById('readAlongWords');
  wordsWrap.innerHTML = '';
  (loc.word_timings_ms || []).forEach((item, idx) => {
    const span = document.createElement('span');
    span.className = 'word-span';
    span.dataset.idx = idx;
    span.textContent = item.word;
    wordsWrap.appendChild(span);
  });

  // Nav button states
  document.getElementById('prevSpreadBtn').disabled = state.spreadIndex === 0;
  document.getElementById('nextSpreadBtn').disabled = state.spreadIndex === story.spreads.length - 1;

  // Progress dots
  const dots = document.getElementById('spreadDots');
  dots.innerHTML = '';
  story.spreads.forEach((sp, idx) => {
    const d = document.createElement('button');
    d.className = 'dot-btn' + (idx === state.spreadIndex ? ' active' : '');
    d.setAttribute('aria-label', `Spread ${sp.spread_number}`);
    d.addEventListener('click', () => {
      stopReadAlong();
      state.spreadIndex = idx;
      renderSpread();
    });
    dots.appendChild(d);
  });
}

function positionHotspots(spread, shouldMirror) {
  const heroSpot = document.getElementById('hotspotHero');
  const propSpot = document.getElementById('hotspotProp');
  const charAnchor = spread.layers?.character?.anchor;
  const propAnchor = spread.layers?.interactive_prop?.anchor;

  if (charAnchor) {
    const x = shouldMirror ? 1 - charAnchor.x : charAnchor.x;
    heroSpot.style.display = 'flex';
    heroSpot.style.left = `${Math.round(x * 100)}%`;
    heroSpot.style.top = `${Math.round(charAnchor.y * 100)}%`;
  } else {
    heroSpot.style.display = 'none';
  }

  if (propAnchor) {
    const x = shouldMirror ? 1 - propAnchor.x : propAnchor.x;
    propSpot.style.display = 'flex';
    propSpot.style.left = `${Math.round(x * 100)}%`;
    propSpot.style.top = `${Math.round(propAnchor.y * 100)}%`;
  } else {
    propSpot.style.display = 'none';
  }
}

function renderLookFind(storyId) {
  const t = UI_TEXT[state.lang];
  const items = LOOK_FIND_ITEMS[storyId] || LOOK_FIND_ITEMS.story_01;
  document.getElementById('lfHeader').textContent = t.lfPrompt;
  const grid = document.getElementById('lfGrid');
  grid.innerHTML = '';

  items.forEach((it, idx) => {
    const btn = document.createElement('button');
    btn.className = 'lf-item' + (state.foundSet.has(idx) ? ' found' : '');
    btn.innerHTML = `<span class="lf-emoji">${it.emoji}</span><span class="lf-label">${it.labels[state.lang]}</span>`;
    btn.addEventListener('click', () => {
      state.foundSet.add(idx);
      playTone('win');
      renderLookFind(storyId);
    });
    grid.appendChild(btn);
  });

  document.getElementById('lfStatus').textContent =
    state.foundSet.size === items.length ? t.lfDone : `${state.foundSet.size} / ${items.length}`;
}

function triggerHotspot(kind) {
  const spread = state.currentStory?.spreads[state.spreadIndex];
  if (!spread) return;
  playTone(kind);

  const layer = kind === 'hero' ? spread.layers?.character : spread.layers?.interactive_prop;
  const anim = layer?.tap_interaction?.animation || 'bounce';
  const toast = document.getElementById('tapToast');
  toast.textContent = `✨ ${anim.replace(/_/g, ' ')}`;
  toast.classList.add('visible');
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => toast.classList.remove('visible'), 1200);

  const img = document.getElementById('spreadImage');
  const portrait = document.getElementById('briefPortrait');
  if (img.style.display !== 'none') {
    img.classList.remove('bounce-pop');
    void img.offsetWidth;
    img.classList.add('bounce-pop');
  } else {
    portrait.classList.remove('wiggle-hit');
    void portrait.offsetWidth;
    portrait.classList.add('wiggle-hit');
  }
}

function stopReadAlong() {
  state.readingTimers.forEach((id) => clearTimeout(id));
  state.readingTimers = [];
  state.isPlaying = false;
  if ('speechSynthesis' in window) {
    window.speechSynthesis.cancel();
  }
  document.querySelectorAll('.word-span').forEach((s) => s.classList.remove('active'));
  const btn = document.getElementById('playReadAlongBtn');
  if (btn) {
    btn.classList.remove('playing');
    document.getElementById('playIcon').textContent = '▶';
    btn.querySelector('[data-i18n]').textContent = UI_TEXT[state.lang].readAlong;
  }
}

function startReadAlong() {
  if (state.isPlaying) {
    stopReadAlong();
    return;
  }
  const spread = state.currentStory?.spreads[state.spreadIndex];
  if (!spread) return;

  const loc = spread.localization[state.lang];
  const timings = loc.word_timings_ms || [];
  state.isPlaying = true;

  const btn = document.getElementById('playReadAlongBtn');
  btn.classList.add('playing');
  document.getElementById('playIcon').textContent = '■';
  btn.querySelector('[data-i18n]').textContent = UI_TEXT[state.lang].stopReadAlong;

  // Speak using browser Web Speech API if available
  if ('speechSynthesis' in window) {
    const utter = new SpeechSynthesisUtterance(loc.text);
    utter.lang = state.lang === 'fr' ? 'fr-FR' : state.lang === 'ar' ? 'ar-SA' : 'en-US';
    utter.rate = 0.88;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(utter);
  }

  const spans = document.querySelectorAll('.word-span');
  let maxEnd = 0;
  timings.forEach((item, idx) => {
    if (item.end > maxEnd) maxEnd = item.end;
    state.readingTimers.push(
      setTimeout(() => {
        spans.forEach((s) => s.classList.remove('active'));
        if (spans[idx]) spans[idx].classList.add('active');
      }, item.start)
    );
  });

  state.readingTimers.push(setTimeout(() => stopReadAlong(), maxEnd + 400));
}

function renderCast() {
  if (!state.castData) return;
  const grid = document.getElementById('castGrid');
  grid.innerHTML = '';

  state.castData.cast.forEach((char) => {
    const card = document.createElement('article');
    card.className = 'cast-card';
    card.innerHTML = `
      <img class="cast-avatar" src="${char.portrait}" alt="${char.names[state.lang]}" />
      <h4>${char.names[state.lang]}</h4>
      <div class="cast-species">${char.species[state.lang]}</div>
      <p class="cast-role">${char.role[state.lang]}</p>
      <div class="swatches">
        ${char.palette.map((hex) => `<span class="swatch" style="background:${hex}" title="${hex}"></span>`).join('')}
      </div>
    `;
    card.addEventListener('click', () => {
      playTone('hero');
      card.classList.remove('bouncing');
      void card.offsetWidth;
      card.classList.add('bouncing');
    });
    grid.appendChild(card);
  });

  const sheetsGrid = document.getElementById('sheetsGrid');
  sheetsGrid.innerHTML = '';
  state.castData.sheets.forEach((sheet) => {
    const fig = document.createElement('figure');
    fig.className = 'sheet-card';
    fig.innerHTML = `<img src="${sheet.src}" alt="${sheet.title}" loading="lazy" /><figcaption>${sheet.title}</figcaption>`;
    sheetsGrid.appendChild(fig);
  });
}

function openStudioModal() {
  const body = document.getElementById('studioModalBody');
  const rows = state.stories
    .map((s) => {
      const fr = s.supported_languages.find((l) => l.code === 'fr');
      const en = s.supported_languages.find((l) => l.code === 'en');
      const ar = s.supported_languages.find((l) => l.code === 'ar');
      return `
        <tr>
          <td><strong>${s.story_id.toUpperCase()}</strong></td>
          <td>${fr?.isbn_print || 'TBD'}</td>
          <td>${en?.isbn_print || 'TBD'}</td>
          <td>${ar?.isbn_print || 'TBD'}</td>
        </tr>
      `;
    })
    .join('');

  body.innerHTML = `
    <p><strong>Print-on-Demand Format:</strong> 8.5" × 8.5" Square (216 × 216 mm), 24 interior pages, 0.125" bleed, zero baked-in text on art layers.</p>
    <table class="isbn-table">
      <thead>
        <tr><th>Story</th><th>ISBN FR (LTR)</th><th>ISBN EN (LTR)</th><th>ISBN AR (RTL)</th></tr>
      </thead>
      <tbody>${rows}</tbody>
    </table>
    <p style="font-size:0.86rem;color:#5E554E;">All stories load dynamically from <code>stories/story_XX_manifest.json</code> with 100% Arabic Tashkeel vocalization and horizontal RTL mirroring.</p>
  `;
  document.getElementById('studioModal').classList.add('open');
}

function setupParentalGate() {
  const btn = document.getElementById('parentGateBtn');
  const ring = document.getElementById('gateRing');
  let timer = null;
  let start = 0;
  const HOLD_MS = 2000;

  const cancel = () => {
    clearInterval(timer);
    timer = null;
    ring.style.width = '0%';
  };

  const begin = (e) => {
    e.preventDefault();
    start = Date.now();
    timer = setInterval(() => {
      const pct = Math.min(100, ((Date.now() - start) / HOLD_MS) * 100);
      ring.style.width = `${pct}%`;
      if (pct >= 100) {
        cancel();
        playTone('win');
        openStudioModal();
      }
    }, 40);
  };

  btn.addEventListener('pointerdown', begin);
  btn.addEventListener('pointerup', cancel);
  btn.addEventListener('pointerleave', cancel);
  btn.addEventListener('pointercancel', cancel);
}

async function init() {
  const [storiesRes, castRes] = await Promise.all([fetch('/api/stories'), fetch('/api/cast')]);
  const storiesPayload = await storiesRes.json();
  state.stories = storiesPayload.stories;
  state.upcoming = storiesPayload.upcoming;
  state.castData = await castRes.json();

  // Wire controls
  document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.addEventListener('click', () => applyLanguage(btn.dataset.lang));
  });

  document.querySelectorAll('.tab-btn').forEach((btn) => {
    btn.addEventListener('click', () => switchView(btn.dataset.view));
  });

  document.getElementById('homeBtn').addEventListener('click', () => switchView('bookshelf'));
  document.getElementById('startStory01Btn').addEventListener('click', () => openStory('story_01'));
  document.getElementById('openCastBtn').addEventListener('click', () => switchView('cast'));
  document.getElementById('backToShelfBtn').addEventListener('click', () => switchView('bookshelf'));

  document.getElementById('prevSpreadBtn').addEventListener('click', () => {
    if (state.spreadIndex > 0) {
      stopReadAlong();
      state.spreadIndex--;
      renderSpread();
    }
  });

  document.getElementById('nextSpreadBtn').addEventListener('click', () => {
    if (state.currentStory && state.spreadIndex < state.currentStory.spreads.length - 1) {
      stopReadAlong();
      state.spreadIndex++;
      renderSpread();
    }
  });

  document.getElementById('artStyleToggle').addEventListener('click', () => {
    state.artVariant = state.artVariant === 'primary' ? 'alt' : 'primary';
    renderSpread();
  });

  document.getElementById('podGuideToggle').addEventListener('click', (e) => {
    state.showPodGuides = !state.showPodGuides;
    e.currentTarget.classList.toggle('active', state.showPodGuides);
    renderSpread();
  });

  document.getElementById('hotspotHero').addEventListener('click', () => triggerHotspot('hero'));
  document.getElementById('hotspotProp').addEventListener('click', () => triggerHotspot('prop'));
  document.getElementById('playReadAlongBtn').addEventListener('click', startReadAlong);

  document.getElementById('closeStudioBtn').addEventListener('click', () => {
    document.getElementById('studioModal').classList.remove('open');
  });
  document.getElementById('studioModal').addEventListener('click', (e) => {
    if (e.target.id === 'studioModal') {
      document.getElementById('studioModal').classList.remove('open');
    }
  });

  // Keyboard navigation in reader (automatically respects RTL!)
  window.addEventListener('keydown', (e) => {
    if (state.view !== 'reader' || !state.currentStory) return;
    const isRtl = state.lang === 'ar';
    const goNext = isRtl ? e.key === 'ArrowLeft' : e.key === 'ArrowRight';
    const goPrev = isRtl ? e.key === 'ArrowRight' : e.key === 'ArrowLeft';
    if (goNext && state.spreadIndex < state.currentStory.spreads.length - 1) {
      stopReadAlong();
      state.spreadIndex++;
      renderSpread();
    } else if (goPrev && state.spreadIndex > 0) {
      stopReadAlong();
      state.spreadIndex--;
      renderSpread();
    }
  });

  // Touch swipe navigation on book stage (respects RTL!)
  let touchStartX = 0;
  const stage = document.getElementById('bookStage');
  stage.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].clientX;
  });
  stage.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(dx) < 45 || !state.currentStory) return;
    const isRtl = state.lang === 'ar';
    const swipedNext = isRtl ? dx > 0 : dx < 0;
    if (swipedNext && state.spreadIndex < state.currentStory.spreads.length - 1) {
      stopReadAlong();
      state.spreadIndex++;
      renderSpread();
    } else if (!swipedNext && state.spreadIndex > 0) {
      stopReadAlong();
      state.spreadIndex--;
      renderSpread();
    }
  });

  setupParentalGate();
  applyLanguage(state.lang);
}

init();
