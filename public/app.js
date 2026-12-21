const UI_TEXT = {
  fr: {
    eyebrow: 'Collection Cartonné 0–3 ans • Paris',
    seriesTitle: 'Les Petites Aventures de Rémi à Paris',
    navBooks: 'Bibliothèque',
    navCast: 'Les Amis',
    parentsBtn: 'Parents (3s)',
    seasonBadge: 'Édition Trilingue • FR • EN • عربي',
    heroHeading: 'Un vrai livre illustré entre vos mains, pensé pour l’iPad et l’iPhone',
    heroSub: 'Feuilletez les doubles pages en cartonné sur iPad ou lisez d’une seule main sur iPhone avec suivi mot à mot, sons doux et inversion miroir arabe RTL.',
    readStory1: 'Ouvrir l’album n°1',
    meetCast: 'Découvrir les personnages',
    shelfReadyTitle: 'Étagère de Lecture — Collection',
    shelfReadySub: 'Cartonné 8.5" × 8.5" • 24 pages • Audio & Miroir RTL',
    shelfSoonTitle: 'Bientôt dans la collection',
    shelfSoonSub: 'Couvertures originales & scripts trilingues prêts',
    backShelf: 'Bibliothèque',
    artStyleSoft: 'Style : Doux',
    artStyleAlt: 'Style : Encadré',
    printGuide: 'Repères Print',
    readAlong: 'Écouter & Suivre',
    listenShort: 'Écouter',
    stopReadAlong: 'Arrêter',
    beginReading: 'Ouvrir le livre →',
    rereadBook: 'Relire depuis le début',
    castHeading: 'La Bande de Rémi à Paris',
    castSub: 'Design bilatéral symétrique (Miroir RTL) • Touche un ami !',
    sheetsHeading: 'Planches & Feuilles d’Illustration',
    studioTitle: 'Espace Parents & Édition Print',
    volumeLabel: (n) => `Album N°${n}`,
    coverBadge: (p) => `Page ${p} • Demi-titre`,
    colophonBadge: (p) => `Page ${p} • Fin de l’album`,
    spreadLabel: (cur, total, pages) => `Planche ${cur} / ${total} • Pages ${pages.join('–')}`,
    artProgress: (done, total) => done >= total ? '★ 10/10 planches illustrées' : `${done}/${total} illustrées + Storyboard`,
    rtlFlipped: 'Miroir RTL actif',
    rtlCentered: 'Composition centrée',
    coverKicker: 'Demi-titre • Éveil 0–3 ans',
    colophonKicker: 'Fin de l’histoire • Colophon',
    spreadKicker: (n) => `Planche ${n}`,
    lfPrompt: 'Cherche et touche les 4 trésors !',
    lfDone: 'Bravo ! Tu as tout trouvé ! 🎉',
    colophonCopy: (isbn) => `Édition trilingue (FR • EN • AR vocalisé). Conçu pour l’éveil des tout-petits (0–3 ans). Format carré 8.5" × 8.5". ISBN : ${isbn}`
  },
  en: {
    eyebrow: 'Board Book Collection Ages 0–3 • Paris',
    seriesTitle: "Rémi's Little Parisian Adventures",
    navBooks: 'Bookshelf',
    navCast: 'Friends',
    parentsBtn: 'Parents (3s)',
    seasonBadge: 'Trilingual Edition • FR • EN • عربي',
    heroHeading: 'A tactile illustrated storybook crafted for iPad and iPhone',
    heroSub: 'Read open hardcover two-page spreads on iPad or cuddle one-handed on iPhone with word-by-word read-along, gentle sound effects, and Arabic RTL mirroring.',
    readStory1: 'Open Book #1',
    meetCast: 'Meet the Cast',
    shelfReadyTitle: 'Reading Shelf — Collection',
    shelfReadySub: '8.5" × 8.5" Board Book • 24 Pages • Read-Along & RTL',
    shelfSoonTitle: 'Coming Next in the Collection',
    shelfSoonSub: 'Original watercolor covers & trilingual scripts ready',
    backShelf: 'Bookshelf',
    artStyleSoft: 'Style: Soft',
    artStyleAlt: 'Style: Framed',
    printGuide: 'Print Guides',
    readAlong: 'Read Along',
    listenShort: 'Listen',
    stopReadAlong: 'Stop',
    beginReading: 'Open Book →',
    rereadBook: 'Read Again',
    castHeading: 'Rémi’s Parisian Friends',
    castSub: 'Strictly symmetric designs (RTL Mirror Safe) • Tap a friend!',
    sheetsHeading: 'Character & Story Artwork Gallery',
    studioTitle: 'Parents & Print Edition Specs',
    volumeLabel: (n) => `Book #${n}`,
    coverBadge: (p) => `Page ${p} • Half-Title`,
    colophonBadge: (p) => `Page ${p} • The End`,
    spreadLabel: (cur, total, pages) => `Spread ${cur} / ${total} • Pages ${pages.join('–')}`,
    artProgress: (done, total) => done >= total ? '★ 10/10 Illustrated Spreads' : `${done}/${total} Illustrated + Storyboard`,
    rtlFlipped: 'RTL Mirror Active',
    rtlCentered: 'Centered Layout',
    coverKicker: 'Half-Title • Ages 0–3',
    colophonKicker: 'The End • Colophon',
    spreadKicker: (n) => `Spread ${n}`,
    lfPrompt: 'Look and tap all 4 treasures!',
    lfDone: 'Hooray! You found them all! 🎉',
    colophonCopy: (isbn) => `Trilingual edition (FR • EN • Vocalized AR). Crafted for early childhood (ages 0–3). 8.5" × 8.5" square format. ISBN: ${isbn}`
  },
  ar: {
    eyebrow: 'سِلْسِلَةُ الْكُتُبِ الْمُقَوَّاةِ ٠–٣ سَنَوَاتٍ • بَارِيسُ',
    seriesTitle: 'مُغَامَرَاتُ رِيمِي الصَّغِيرَةُ فِي بَارِيسَ',
    navBooks: 'الْمَكْتَبَةُ',
    navCast: 'الْأَصْدِقَاءُ',
    parentsBtn: 'لِلْوَالِدَيْنِ (٣ ث)',
    seasonBadge: 'طَبْعَةٌ ثُلَاثِيَّةُ اللُّغَةِ • عَرَبِيٌّ بِالتَّشْكِيلِ',
    heroHeading: 'كِتَابٌ مُصَوَّرٌ حَقِيقِيٌّ بَيْنَ يَدَيْكَ، مُصَمَّمٌ لِلْآيبَادِ وَالْآيفُونِ',
    heroSub: 'تَصَفَّحْ صَفَحَاتٍ مَفْتُوحَةً كَالْكِتَابِ الْوَرَقِيِّ عَلَى الْآيبَادِ، أَوِ اِقْرَأْ بِيَدٍ وَاحِدَةٍ عَلَى الْآيفُونِ مَعَ تَتَبُّعِ الْكَلِمَاتِ وَالْعَكْسِ الْمِرْآتِيِّ RTL.',
    readStory1: 'اِفْتَحِ الْقِصَّةَ ١',
    meetCast: 'تَعَرَّفْ عَلَى الْأَصْدِقَاءِ',
    shelfReadyTitle: 'رَفُّ الْقِرَاءَةِ — الْمَجْمُوعَةُ',
    shelfReadySub: 'مَقَاسٌ مُرَبَّعٌ 8.5" × 8.5" • ٢٤ صَفْحَةً • عَكْسٌ مِرْآتِيٌّ RTL',
    shelfSoonTitle: 'قَرِيبًا فِي الْمَجْمُوعَةِ',
    shelfSoonSub: 'أَغْلِفَةٌ مَائِيَّةٌ أَصْلِيَّةٌ وَنُصُوصٌ جَاهِزَةٌ',
    backShelf: 'الْمَكْتَبَةُ',
    artStyleSoft: 'النَّمَطُ: نَاعِمٌ',
    artStyleAlt: 'النَّمَطُ: مُؤَطَّرٌ',
    printGuide: 'حُدُودُ الطِّبَاعَةِ',
    readAlong: 'اِسْتَمِعْ وَتَابِعْ',
    listenShort: 'اِسْتَمِعْ',
    stopReadAlong: 'إِيقَافٌ',
    beginReading: '← اِفْتَحِ الْكِتَابَ',
    rereadBook: 'أَعِدِ الْقِرَاءَةَ',
    castHeading: 'أَصْدِقَاءُ رِيمِي فِي بَارِيسَ',
    castSub: 'تَصْمِيمٌ مُتَمَاثِلٌ لِلْقِرَاءَةِ مِنَ الْيَمِينِ لِلْيَسَارِ • اِلْمِسْ صَدِيقًا!',
    sheetsHeading: 'مَعْرِضُ الرُّسُومَاتِ وَالشَّخْصِيَّاتِ',
    studioTitle: 'مِسَاحَةُ الْوَالِدَيْنِ وَالطِّبَاعَةِ',
    volumeLabel: (n) => `الْقِصَّةُ رَقْمُ ${n}`,
    coverBadge: (p) => `الصَّفْحَةُ ${p} • الْغِلَافُ الدَّاخِلِيُّ`,
    colophonBadge: (p) => `الصَّفْحَةُ ${p} • النِّهَايَةُ`,
    spreadLabel: (cur, total, pages) => `اللَّوْحَةُ ${cur} / ${total} • الصَّفَحَاتُ ${pages.join('–')}`,
    artProgress: (done, total) => done >= total ? '★ ١٠/١٠ لَوْحَاتٍ مُصَوَّرَةٍ' : `${done}/${total} مُصَوَّرَةٌ + سِينَارْيُو`,
    rtlFlipped: 'عَكْسٌ مِرْآتِيٌّ RTL',
    rtlCentered: 'تَكْوِينٌ مُتَوَسِّطٌ',
    coverKicker: 'الْعُنْوَانُ • ٠–٣ سَنَوَاتٍ',
    colophonKicker: 'النِّهَايَةُ • بَيَانَاتُ النَّشْرِ',
    spreadKicker: (n) => `اللَّوْحَةُ ${n}`,
    lfPrompt: 'اِبْحَثْ وَاِلْمِسِ الْأَشْيَاءَ الْأَرْبَعَةَ!',
    lfDone: 'أَحْسَنْتَ! وَجَدْتَهَا كُلَّهَا! 🎉',
    colophonCopy: (isbn) => `طَبْعَةٌ ثُلَاثِيَّةُ اللُّغَةِ (فَرَنْسِيٌّ • إِنْجِلِيزِيٌّ • عَرَبِيٌّ بِالتَّشْكِيلِ). مُصَمَّمٌ لِلْأَطْفَالِ ٠–٣ سَنَوَاتٍ. رَدْمَك: ${isbn}`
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
  device: localStorage.getItem('remi_device') || 'auto',
  view: 'bookshelf',
  stories: [],
  upcoming: [],
  castData: null,
  currentStory: null,
  // pageIdx: 0 = Half-Title Cover (P1), 1..11 = Spreads 1..11, 12 = Colophon (P24)
  pageIdx: 0,
  artVariant: 'primary',
  showPodGuides: false,
  soundEnabled: true,
  readingTimers: [],
  isPlaying: false,
  foundSet: new Set()
};

// Web Audio synthesizer: gentle chimes + authentic paper page-turn rustle
let audioCtx = null;
function ensureAudio() {
  if (!state.soundEnabled) return null;
  try {
    if (!audioCtx) {
      const Ctx = window.AudioContext || window.webkitAudioContext;
      audioCtx = new Ctx();
    }
    if (audioCtx.state === 'suspended') audioCtx.resume();
    return audioCtx;
  } catch (_) {
    return null;
  }
}

function playPageRustle() {
  const ctx = ensureAudio();
  if (!ctx) return;
  try {
    const dur = 0.19;
    const bufferSize = Math.floor(ctx.sampleRate * dur);
    const buffer = ctx.createBuffer(1, bufferSize, ctx.sampleRate);
    const data = buffer.getChannelData(0);
    for (let i = 0; i < bufferSize; i++) {
      const env = Math.sin((i / bufferSize) * Math.PI);
      data[i] = (Math.random() * 2 - 1) * env * 0.12;
    }
    const noise = ctx.createBufferSource();
    noise.buffer = buffer;
    const filter = ctx.createBiquadFilter();
    filter.type = 'bandpass';
    filter.frequency.setValueAtTime(1400, ctx.currentTime);
    filter.Q.setValueAtTime(1.1, ctx.currentTime);
    noise.connect(filter);
    filter.connect(ctx.destination);
    noise.start();
  } catch (_) {}
}

function playTone(type) {
  const ctx = ensureAudio();
  if (!ctx) return;
  try {
    const now = ctx.currentTime;
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.connect(gain);
    gain.connect(ctx.destination);

    if (type === 'hero') {
      osc.type = 'sine';
      osc.frequency.setValueAtTime(523.25, now);
      osc.frequency.exponentialRampToValueAtTime(783.99, now + 0.14);
      gain.gain.setValueAtTime(0.15, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
      osc.start(now);
      osc.stop(now + 0.26);
    } else if (type === 'prop') {
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(659.25, now);
      osc.frequency.exponentialRampToValueAtTime(987.77, now + 0.12);
      gain.gain.setValueAtTime(0.14, now);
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
  } catch (_) {}
}

function getLangMeta(story, lang) {
  return (story.supported_languages || []).find((l) => l.code === lang) || story.supported_languages[0];
}

function setDeviceMode(mode) {
  state.device = mode;
  localStorage.setItem('remi_device', mode);
  document.documentElement.setAttribute('data-device', mode);
  document.querySelectorAll('.device-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.device === mode);
  });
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

  if (state.stories.length > 0) {
    const s1 = state.stories[0];
    document.getElementById('featuredCoverTitle').textContent = getLangMeta(s1, lang).title;
  }

  renderBookshelf();
  if (state.castData) renderCast();
  if (state.currentStory && state.view === 'reader') {
    stopReadAlong();
    renderPage();
  }
}

function isCompactOrTouch() {
  return (
    state.device === 'phone' ||
    state.device === 'ipad' ||
    window.innerWidth <= 1024 ||
    window.matchMedia('(hover: none) and (pointer: coarse)').matches
  );
}

function enterNativeFullscreen() {
  try {
    const el = document.documentElement;
    if (document.fullscreenElement || document.webkitFullscreenElement) return;
    if (el.requestFullscreen) el.requestFullscreen().catch(() => {});
    else if (el.webkitRequestFullscreen) el.webkitRequestFullscreen();
  } catch (_) {}
}

function exitNativeFullscreen() {
  try {
    if (document.fullscreenElement && document.exitFullscreen) {
      document.exitFullscreen().catch(() => {});
    } else if (document.webkitFullscreenElement && document.webkitExitFullscreen) {
      document.webkitExitFullscreen();
    }
  } catch (_) {}
}

function syncFullscreenButton() {
  const btn = document.getElementById('fullscreenToggleBtn');
  if (!btn) return;
  const active = document.body.classList.contains('reader-fullscreen');
  btn.classList.toggle('active', active);
  btn.setAttribute('aria-pressed', String(active));
  btn.textContent = active ? '⤡' : '⛶';
}

function toggleReaderFullscreen() {
  const active = document.body.classList.toggle('reader-fullscreen');
  if (active) enterNativeFullscreen();
  else exitNativeFullscreen();
  syncFullscreenButton();
}

function switchView(viewName) {
  state.view = viewName;
  stopReadAlong();
  document.querySelectorAll('.view').forEach((v) => v.classList.remove('active'));
  document.getElementById(`${viewName}View`).classList.add('active');
  document.querySelectorAll('.tab-btn').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.view === viewName);
  });

  if (viewName === 'reader' && isCompactOrTouch()) {
    document.body.classList.add('reader-fullscreen');
    enterNativeFullscreen();
  } else if (viewName !== 'reader') {
    document.body.classList.remove('reader-fullscreen');
    exitNativeFullscreen();
  }
  syncFullscreenButton();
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
    const isComplete = story.illustrated_count >= story.total_story_spreads;

    const item = document.createElement('div');
    item.className = 'shelf-book-item';
    item.innerHTML = `
      <div class="hardcover-book">
        <div class="book-spine-strip" style="--spine:${story.spine_color};"></div>
        <div class="book-face">
          <img src="${story.cover_image}" alt="${langMeta.title}" />
          <div class="book-gold-frame"></div>
          <div class="book-cover-caption">
            <span class="cover-series-tag">${t.volumeLabel(story.volume ?? 1)} • ${story.ornament}</span>
            <strong>${langMeta.title}</strong>
          </div>
        </div>
        <div class="book-page-edges"></div>
        <div class="book-ribbon-tail" style="background:${story.accent_color};"></div>
      </div>
      <div class="shelf-book-meta">
        <h4>${langMeta.title}</h4>
        <div class="shelf-book-sub">${otherTitles}</div>
        <span class="shelf-progress-pill ${isComplete ? 'complete' : ''}">
          ${t.artProgress(story.illustrated_count, story.total_story_spreads)}
        </span>
      </div>
    `;
    item.addEventListener('click', () => openStory(story.story_id));
    grid.appendChild(item);
  });

  const upGrid = document.getElementById('upcomingGrid');
  upGrid.innerHTML = '';
  state.upcoming.forEach((item) => {
    const card = document.createElement('div');
    card.className = 'upcoming-card';
    card.innerHTML = `
      <img class="upcoming-thumb" src="${item.cover}" alt="${item.titles[state.lang]}" />
      <div>
        <h4>${item.ornament} ${t.volumeLabel(item.volume ?? 1)} — ${item.titles[state.lang]}</h4>
        <p>${item.theme[state.lang]}</p>
      </div>
    `;
    upGrid.appendChild(card);
  });
}

async function openStory(storyId) {
  const res = await fetch(`./data/stories/${storyId}.json`);
  state.currentStory = await res.json();
  state.pageIdx = 0; // Start on Page 1 Half-Title Cover like a real board book
  state.artVariant = 'primary';
  state.foundSet.clear();
  playPageRustle();
  switchView('reader');
  renderPage();
}

function totalPagesCount() {
  if (!state.currentStory) return 0;
  // 0 = Half-Title (P1), 1..spreads.length = Spreads, spreads.length+1 = Colophon (P24)
  return state.currentStory.spreads.length + 2;
}

function goToPage(newIdx, dir) {
  const maxIdx = totalPagesCount() - 1;
  if (newIdx < 0 || newIdx > maxIdx || newIdx === state.pageIdx) return;
  stopReadAlong();
  playPageRustle();

  const grid = document.getElementById('bookPagesGrid');
  grid.classList.remove('turning-next', 'turning-prev');
  void grid.offsetWidth;
  grid.classList.add(dir === 'prev' ? 'turning-prev' : 'turning-next');

  state.pageIdx = newIdx;
  renderPage();
}

function renderPage() {
  const story = state.currentStory;
  if (!story) return;
  const t = UI_TEXT[state.lang];
  const isRtl = state.lang === 'ar';
  const langMeta = getLangMeta(story, state.lang);
  const lastIdx = totalPagesCount() - 1;

  document.getElementById('readerStoryTitle').textContent = langMeta.title;
  document.getElementById('readerOrnament').textContent = story.ornament || '✨';
  document.getElementById('textPageOrnament').textContent = story.ornament || '✨';

  // Reset stage modes
  const artFrame = document.getElementById('artFrame');
  const imgEl = document.getElementById('spreadImage');
  const coverCard = document.getElementById('coverSpreadCard');
  const briefEl = document.getElementById('artBriefCard');
  const lfEl = document.getElementById('lookFindStage');
  const coloArt = document.getElementById('colophonArtCard');
  const heroSpot = document.getElementById('hotspotHero');
  const propSpot = document.getElementById('hotspotProp');
  const artToggle = document.getElementById('artStyleToggle');
  const playBtn = document.getElementById('playReadAlongBtn');
  const coverOpenBtn = document.getElementById('coverOpenBtn');
  const rereadBtn = document.getElementById('rereadBtn');
  const coloMeta = document.getElementById('colophonMetaText');
  const wordsWrap = document.getElementById('readAlongWords');
  const kicker = document.getElementById('chapterKicker');
  const rtlPill = document.getElementById('rtlMirrorIndicator');

  artFrame.style.display = 'none';
  coverCard.style.display = 'none';
  briefEl.style.display = 'none';
  lfEl.style.display = 'none';
  coloArt.style.display = 'none';
  heroSpot.style.display = 'none';
  propSpot.style.display = 'none';
  artToggle.style.display = 'none';
  playBtn.style.display = 'none';
  coverOpenBtn.style.display = 'none';
  rereadBtn.style.display = 'none';
  coloMeta.style.display = 'none';

  // MODE A: HALF-TITLE COVER (Page 1 LTR / Page 24 AR)
  if (state.pageIdx === 0) {
    const pNum = isRtl ? 24 : 1;
    document.getElementById('readerPageBadge').textContent = t.coverBadge(pNum);
    document.getElementById('folioArt').textContent = '';
    document.getElementById('folioText').textContent = pNum;

    coverCard.style.display = 'flex';
    document.getElementById('coverSpotImg').src = story.cover_image;
    kicker.textContent = t.coverKicker;
    wordsWrap.innerHTML = `<span class="word-span">${langMeta.title}</span>`;
    coverOpenBtn.style.display = 'inline-flex';
    coverOpenBtn.textContent = t.beginReading;
    rtlPill.textContent = `ISBN ${langMeta.isbn_print}`;
  }
  // MODE B: COLOPHON / END MATTER (Page 24 LTR / Page 1 AR)
  else if (state.pageIdx === lastIdx) {
    const pNum = isRtl ? 1 : 24;
    document.getElementById('readerPageBadge').textContent = t.colophonBadge(pNum);
    document.getElementById('folioArt').textContent = '';
    document.getElementById('folioText').textContent = pNum;

    coloArt.style.display = 'flex';
    kicker.textContent = t.colophonKicker;
    wordsWrap.innerHTML = `<span class="word-span">${langMeta.title}</span>`;
    coloMeta.style.display = 'block';
    coloMeta.textContent = t.colophonCopy(langMeta.isbn_print);
    rereadBtn.style.display = 'inline-flex';
    rereadBtn.textContent = t.rereadBook;
    rtlPill.textContent = '8.5" × 8.5" • 24p';
  }
  // MODE C: STORY SPREADS 1..11
  else {
    const spread = story.spreads[state.pageIdx - 1];
    const pages = isRtl ? spread.pod_pages_rtl : spread.pod_pages_ltr;
    const shouldMirror = isRtl && spread.rtl_mirror_safe;

    document.getElementById('readerPageBadge').textContent = t.spreadLabel(
      spread.spread_number,
      story.spreads.length,
      pages
    );
    document.getElementById('folioArt').textContent = pages[0];
    document.getElementById('folioText').textContent = pages[1];
    kicker.textContent = t.spreadKicker(spread.spread_number);

    const hasAlt = spread.preview_art && spread.preview_art.alt !== spread.preview_art.primary;
    artToggle.style.display = hasAlt ? 'inline-flex' : 'none';
    artToggle.textContent = state.artVariant === 'primary' ? t.artStyleSoft : t.artStyleAlt;

    const isLookFind = spread.spread_number === 11;
    if (isLookFind) {
      lfEl.style.display = 'flex';
      renderLookFind(story.story_id);
    } else if (spread.preview_art) {
      artFrame.style.display = 'flex';
      imgEl.src = state.artVariant === 'alt' ? spread.preview_art.alt : spread.preview_art.primary;
      const fitClass = spread.preview_art.fit === 'contain' ? ' fit-contain' : '';
      imgEl.className = 'spread-image' + fitClass + (shouldMirror ? ' rtl-mirrored' : '');
      positionHotspots(spread, shouldMirror);
    } else {
      briefEl.style.display = 'flex';
      const briefImg = document.getElementById('briefPortrait');
      briefImg.src = spread.storyboard_portrait || story.cover_image;
      briefImg.className = 'brief-portrait' + (shouldMirror ? ' rtl-mirrored' : '');
      document.getElementById('briefPropTag').textContent = (spread.layers?.interactive_prop?.id || 'prop').replace(/^prop_/, '').replace(/_/g, ' ');
      document.getElementById('briefRtlTag').textContent = shouldMirror ? t.rtlFlipped : t.rtlCentered;
      document.getElementById('briefNotes').textContent = spread.rtl_notes || '';
      positionHotspots(spread, shouldMirror);
    }

    // Atomic whole-token word spans (preserves Arabic cursive ligatures & Harakat)
    const loc = spread.localization[state.lang];
    wordsWrap.innerHTML = '';
    (loc.word_timings_ms || []).forEach((item, idx) => {
      const span = document.createElement('span');
      span.className = 'word-span';
      span.dataset.idx = idx;
      span.textContent = item.word;
      wordsWrap.appendChild(span);
    });

    playBtn.style.display = 'inline-flex';
    rtlPill.textContent = shouldMirror ? t.rtlFlipped : t.rtlCentered;

    document.getElementById('podRtlStatus').textContent = spread.rtl_mirror_safe
      ? `Pages ${pages.join('–')} • RTL Mirror Safe`
      : `Pages ${pages.join('–')} • Centered`;
  }

  document.getElementById('podOverlay').classList.toggle('visible', state.showPodGuides);

  // Sync Desktop & iPhone navigation button states
  const atStart = state.pageIdx === 0;
  const atEnd = state.pageIdx === lastIdx;
  document.getElementById('prevSpreadBtn').disabled = atStart;
  document.getElementById('nextSpreadBtn').disabled = atEnd;
  document.getElementById('phonePrevBtn').disabled = atStart;
  document.getElementById('phoneNextBtn').disabled = atEnd;

  const phonePlayBtn = document.getElementById('phonePlayBtn');
  const isStorySpread = state.pageIdx > 0 && state.pageIdx < lastIdx;
  phonePlayBtn.disabled = !isStorySpread;
  phonePlayBtn.style.opacity = isStorySpread ? '1' : '0.45';

  renderThumbStrip();
}

function renderThumbStrip() {
  const story = state.currentStory;
  if (!story) return;
  const strip = document.getElementById('ipadThumbStrip');
  strip.innerHTML = '';
  const total = totalPagesCount();

  for (let i = 0; i < total; i++) {
    const btn = document.createElement('button');
    btn.className = 'thumb-page-btn' + (i === state.pageIdx ? ' active' : '');
    if (i === 0) {
      btn.innerHTML = `<img src="${story.cover_image}" alt="Cover" /><span class="thumb-num-badge">P1</span>`;
    } else if (i === total - 1) {
      btn.innerHTML = `<span>★</span><span class="thumb-num-badge">P24</span>`;
    } else {
      const sp = story.spreads[i - 1];
      if (sp.preview_art) {
        btn.innerHTML = `<img src="${sp.preview_art.primary}" alt="Spread ${sp.spread_number}" /><span class="thumb-num-badge">${sp.spread_number}</span>`;
      } else if (sp.spread_number === 11) {
        btn.innerHTML = `<span>🔍</span><span class="thumb-num-badge">11</span>`;
      } else {
        btn.innerHTML = `<span>${story.ornament}</span><span class="thumb-num-badge">${sp.spread_number}</span>`;
      }
    }
    btn.addEventListener('click', () => goToPage(i, i < state.pageIdx ? 'prev' : 'next'));
    strip.appendChild(btn);
  }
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
  }
  if (propAnchor) {
    const x = shouldMirror ? 1 - propAnchor.x : propAnchor.x;
    propSpot.style.display = 'flex';
    propSpot.style.left = `${Math.round(x * 100)}%`;
    propSpot.style.top = `${Math.round(propAnchor.y * 100)}%`;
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

const CHARACTER_VOICES = {
  remi: {
    pitch: 1.32, rate: 1.04, sfx: [523, 659, 784],
    lines: {
      fr: 'Coucou ! C’est moi Rémi, prêt pour l’aventure !',
      en: 'Hi there! I’m Rémi, ready for an adventure!',
      ar: 'مَرْحَبًا! أَنَا رِيمِي، مُسْتَعِدٌّ لِلْمُغَامَرَةِ!'
    }
  },
  coco: {
    pitch: 0.84, rate: 0.92, sfx: [240, 320, 440],
    lines: {
      fr: 'Plouf ! Moi c’est Coco, j’adore les éclaboussures !',
      en: 'Splash! I’m Coco, I love big puddles!',
      ar: 'طَشْ! أَنَا كُوكُو، أُحِبُّ اللَّعِبَ بِالْمَاءِ!'
    }
  },
  hippo_bop: {
    pitch: 0.78, rate: 0.86, sfx: [180, 260, 520],
    lines: {
      fr: 'Bloup ! Hippo-Bop fait de grosses bulles toutes douces…',
      en: 'Bloop! Hippo-Bop loves blowing giant soft bubbles…',
      ar: 'بْلُوبْ! هِيبُو بُوبْ يُحِبُّ الْفُقَّاعَاتِ النَّاعِمَةَ…'
    }
  },
  bao: {
    pitch: 1.12, rate: 0.92, sfx: [392, 440, 523],
    lines: {
      fr: 'Miam ! Bao a toujours envie d’un croissant chaud !',
      en: 'Yum! Bao is always looking for a warm croissant!',
      ar: 'يَمْ! بَاوْ يُحِبُّ الْكُرُوَاسَانَ الدَّافِئَ!'
    }
  },
  gaston: {
    pitch: 1.46, rate: 1.12, sfx: [620, 740, 620],
    lines: {
      fr: 'Roucoucou ! Où est passé mon joli chapeau ?',
      en: 'Coo-coo! Where did my cozy hat fly off to?',
      ar: 'كُوكُو! أَيْنَ طَارَتْ قُبَّعَتِي الْجَمِيلَةُ؟'
    }
  },
  pipo: {
    pitch: 1.58, rate: 1.15, sfx: [880, 1175, 1318],
    lines: {
      fr: 'Tchip-tchip ! J’adore tout ce qui brille sur les toits !',
      en: 'Chirp-chirp! I love shiny treasures on the rooftops!',
      ar: 'تْشِيبْ! أُحِبُّ الْأَشْيَاءَ اللَّامِعَةَ فَوْقَ الْأَسْطُحِ!'
    }
  },
  gigi: {
    pitch: 1.24, rate: 0.94, sfx: [523, 784, 1046],
    lines: {
      fr: 'Hihi ! De tout en haut, je peux toucher les nuages !',
      en: 'Hee-hee! Way up high, I can touch the soft clouds!',
      ar: 'هِي-هِي! مِنَ الْأَعْلَى أَسْتَطِيعُ لَمْسَ السَّحَابِ!'
    }
  }
};

function detectCharacterId(spread, kind) {
  const sfx = (spread?.layers?.character?.tap_interaction?.sfx || '').toLowerCase();
  const txt = `${spread?.localization?.fr?.text || ''} ${spread?.localization?.en?.text || ''}`.toLowerCase();
  const haystack = kind === 'hero' ? `${sfx} ${txt} ${state.currentStory?.story_id || ''}` : '';
  if (haystack.includes('gigi') || haystack.includes('story_07')) return 'gigi';
  if (haystack.includes('gaston') || haystack.includes('story_04')) return 'gaston';
  if (haystack.includes('pipo')) return 'pipo';
  if (haystack.includes('hippo') || haystack.includes('story_02')) return 'hippo_bop';
  if (haystack.includes('coco')) return 'coco';
  if (haystack.includes('bao') || haystack.includes('story_03')) return 'bao';
  return 'remi';
}

function playCharacterSfx(charId) {
  const ctx = ensureAudio();
  if (!ctx) return;
  const profile = CHARACTER_VOICES[charId] || CHARACTER_VOICES.remi;
  profile.sfx.forEach((freq, idx) => {
    try {
      const o = ctx.createOscillator();
      const g = ctx.createGain();
      o.type = idx === 1 ? 'triangle' : 'sine';
      const t0 = ctx.currentTime + idx * 0.085;
      o.frequency.setValueAtTime(freq, t0);
      o.frequency.exponentialRampToValueAtTime(freq * 1.18, t0 + 0.14);
      g.gain.setValueAtTime(0.085, t0);
      g.gain.exponentialRampToValueAtTime(0.001, t0 + 0.16);
      o.connect(g);
      g.connect(ctx.destination);
      o.start(t0);
      o.stop(t0 + 0.18);
    } catch (_) {}
  });
}

function speakLine(text, charId = 'remi') {
  if (!state.soundEnabled || !('speechSynthesis' in window)) return;
  const profile = CHARACTER_VOICES[charId] || CHARACTER_VOICES.remi;
  const targetLang = state.lang === 'fr' ? 'fr' : state.lang === 'ar' ? 'ar' : 'en';
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = targetLang === 'fr' ? 'fr-FR' : targetLang === 'ar' ? 'ar-SA' : 'en-US';
  utter.pitch = profile.pitch;
  utter.rate = profile.rate;
  const voices = window.speechSynthesis.getVoices ? window.speechSynthesis.getVoices() : [];
  const match = voices.find((v) => v.lang && v.lang.toLowerCase().startsWith(targetLang));
  if (match) utter.voice = match;
  window.speechSynthesis.cancel();
  window.speechSynthesis.speak(utter);
}

function showVoiceToast(text, duration = 2400) {
  const toast = document.getElementById('tapToast');
  if (!toast) return;
  toast.textContent = text;
  toast.classList.add('visible', 'voice-line');
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => {
    toast.classList.remove('visible', 'voice-line');
  }, duration);
}

function triggerHotspot(kind) {
  if (!state.currentStory || state.pageIdx < 1 || state.pageIdx > state.currentStory.spreads.length) return;
  const spread = state.currentStory.spreads[state.pageIdx - 1];
  const layer = kind === 'hero' ? spread.layers?.character : spread.layers?.interactive_prop;
  const anim = layer?.tap_interaction?.animation || 'bounce';

  if (kind === 'hero') {
    const charId = detectCharacterId(spread, 'hero');
    const profile = CHARACTER_VOICES[charId] || CHARACTER_VOICES.remi;
    playCharacterSfx(charId);
    const line = profile.lines[state.lang] || profile.lines.fr;
    speakLine(line, charId);
    showVoiceToast(`💬 ${line}`, 2600);
  } else {
    playTone('prop');
    const locText = spread.localization?.[state.lang]?.text || '';
    speakLine(locText, 'remi');
    showVoiceToast(`✨ ${anim.replace(/_/g, ' ')}`, 1500);
  }

  const artFrame = document.getElementById('artFrame');
  const img = document.getElementById('spreadImage');
  const portrait = document.getElementById('briefPortrait');
  if (artFrame.style.display !== 'none') {
    img.classList.remove('bounce-pop');
    void img.offsetWidth;
    img.classList.add('bounce-pop');
  } else {
    portrait.classList.remove('wiggle-hit');
    void portrait.offsetWidth;
    portrait.classList.add('wiggle-hit');
  }
}

function syncPlayButtons(playing) {
  const t = UI_TEXT[state.lang];
  const btn = document.getElementById('playReadAlongBtn');
  const pBtn = document.getElementById('phonePlayBtn');
  if (btn) {
    btn.classList.toggle('playing', playing);
    document.getElementById('playIcon').textContent = playing ? '■' : '▶';
    document.getElementById('playBtnLabel').textContent = playing ? t.stopReadAlong : t.readAlong;
  }
  if (pBtn) {
    pBtn.classList.toggle('playing', playing);
    document.getElementById('phonePlayIcon').textContent = playing ? '■' : '▶';
    document.getElementById('phonePlayLabel').textContent = playing ? t.stopReadAlong : t.listenShort;
  }
}

function stopReadAlong() {
  state.readingTimers.forEach((id) => clearTimeout(id));
  state.readingTimers = [];
  state.isPlaying = false;
  if ('speechSynthesis' in window) window.speechSynthesis.cancel();
  document.querySelectorAll('.word-span').forEach((s) => s.classList.remove('active'));
  syncPlayButtons(false);
}

function startReadAlong() {
  if (state.isPlaying) {
    stopReadAlong();
    return;
  }
  if (!state.currentStory || state.pageIdx < 1 || state.pageIdx > state.currentStory.spreads.length) return;
  const spread = state.currentStory.spreads[state.pageIdx - 1];
  const loc = spread.localization[state.lang];
  const timings = loc.word_timings_ms || [];

  state.isPlaying = true;
  syncPlayButtons(true);

  if (state.soundEnabled && 'speechSynthesis' in window) {
    const utter = new SpeechSynthesisUtterance(loc.text);
    utter.lang = state.lang === 'fr' ? 'fr-FR' : state.lang === 'ar' ? 'ar-SA' : 'en-US';
    utter.rate = 0.86; // Toddler 120-130 WPM gentle cadence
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

  state.readingTimers.push(setTimeout(() => stopReadAlong(), maxEnd + 420));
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
      const profile = CHARACTER_VOICES[char.id] || CHARACTER_VOICES.remi;
      playCharacterSfx(char.id);
      speakLine(profile.lines[state.lang] || profile.lines.fr, char.id);
      card.classList.remove('bouncing', 'speaking');
      void card.offsetWidth;
      card.classList.add('bouncing', 'speaking');
      clearTimeout(card._spTimer);
      card._spTimer = setTimeout(() => card.classList.remove('speaking'), 2000);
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
    <p><strong>Print-on-Demand & Digital Specification:</strong> 8.5" × 8.5" Square (216 × 216 mm), 24 interior pages (Page 1 Half-Title + 11 Spreads + Page 24 Colophon), 0.125" bleed, zero baked-in text on watercolor layers.</p>
    <table class="isbn-table">
      <thead>
        <tr><th>Story</th><th>ISBN FR (LTR)</th><th>ISBN EN (LTR)</th><th>ISBN AR (RTL)</th></tr>
      </thead>
      <tbody>${rows}</tbody>
    </table>
    <p style="font-size:0.86rem;color:#5E554E;"><strong>Device Modes:</strong> Open Hardcover Double-Page Spread on iPad/Tablet, and One-Handed Vertical Lift-the-Flap Board Book on iPhone. Arabic RTL automatically flips page order, swipe direction, spine binding, and horizontal artwork composition.</p>
  `;
  document.getElementById('studioModal').classList.add('open');
}

// 3-Second Hold Parental Gate (Apple Kids Category & Google Play Families compliant)
function setupParentalGate() {
  const btn = document.getElementById('parentGateBtn');
  const ring = document.getElementById('gateRing');
  let timer = null;
  let start = 0;
  const HOLD_MS = 3000;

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
  const [storiesRes, castRes] = await Promise.all([fetch('./data/stories.json'), fetch('./data/cast.json')]);
  const storiesPayload = await storiesRes.json();
  state.stories = storiesPayload.stories;
  state.upcoming = storiesPayload.upcoming;
  state.castData = await castRes.json();

  setDeviceMode(state.device);

  document.querySelectorAll('.device-btn').forEach((btn) => {
    btn.addEventListener('click', () => setDeviceMode(btn.dataset.device));
  });

  document.querySelectorAll('.lang-btn').forEach((btn) => {
    btn.addEventListener('click', () => applyLanguage(btn.dataset.lang));
  });

  document.querySelectorAll('.tab-btn').forEach((btn) => {
    btn.addEventListener('click', () => switchView(btn.dataset.view));
  });

  document.getElementById('homeBtn').addEventListener('click', () => switchView('bookshelf'));
  document.getElementById('startStory01Btn').addEventListener('click', () => openStory('story_01'));
  document.getElementById('heroBookCard').addEventListener('click', () => openStory('story_01'));
  document.getElementById('openCastBtn').addEventListener('click', () => switchView('cast'));
  document.getElementById('backToShelfBtn').addEventListener('click', () => switchView('bookshelf'));

  document.getElementById('prevSpreadBtn').addEventListener('click', () => goToPage(state.pageIdx - 1, 'prev'));
  document.getElementById('nextSpreadBtn').addEventListener('click', () => goToPage(state.pageIdx + 1, 'next'));
  document.getElementById('phonePrevBtn').addEventListener('click', () => goToPage(state.pageIdx - 1, 'prev'));
  document.getElementById('phoneNextBtn').addEventListener('click', () => goToPage(state.pageIdx + 1, 'next'));

  document.getElementById('coverOpenBtn').addEventListener('click', () => goToPage(1, 'next'));
  document.getElementById('rereadBtn').addEventListener('click', () => goToPage(0, 'prev'));

  document.getElementById('artStyleToggle').addEventListener('click', () => {
    state.artVariant = state.artVariant === 'primary' ? 'alt' : 'primary';
    renderPage();
  });

  document.getElementById('podGuideToggle').addEventListener('click', (e) => {
    state.showPodGuides = !state.showPodGuides;
    e.currentTarget.classList.toggle('active', state.showPodGuides);
    renderPage();
  });

  document.getElementById('soundToggleBtn').addEventListener('click', (e) => {
    state.soundEnabled = !state.soundEnabled;
    e.currentTarget.textContent = state.soundEnabled ? '🔊' : '🔇';
    e.currentTarget.setAttribute('aria-pressed', String(state.soundEnabled));
  });

  const fsBtn = document.getElementById('fullscreenToggleBtn');
  if (fsBtn) fsBtn.addEventListener('click', toggleReaderFullscreen);
  document.addEventListener('fullscreenchange', syncFullscreenButton);

  document.getElementById('hotspotHero').addEventListener('click', () => triggerHotspot('hero'));
  document.getElementById('hotspotProp').addEventListener('click', () => triggerHotspot('prop'));
  document.getElementById('playReadAlongBtn').addEventListener('click', startReadAlong);
  document.getElementById('phonePlayBtn').addEventListener('click', startReadAlong);

  document.getElementById('closeStudioBtn').addEventListener('click', () => {
    document.getElementById('studioModal').classList.remove('open');
  });
  document.getElementById('studioModal').addEventListener('click', (e) => {
    if (e.target.id === 'studioModal') {
      document.getElementById('studioModal').classList.remove('open');
    }
  });

  // Keyboard navigation respects Arabic RTL
  window.addEventListener('keydown', (e) => {
    if (state.view !== 'reader' || !state.currentStory) return;
    const isRtl = state.lang === 'ar';
    const goNext = isRtl ? e.key === 'ArrowLeft' : e.key === 'ArrowRight';
    const goPrev = isRtl ? e.key === 'ArrowRight' : e.key === 'ArrowLeft';
    if (goNext) goToPage(state.pageIdx + 1, 'next');
    else if (goPrev) goToPage(state.pageIdx - 1, 'prev');
  });

  // Touch swipe page turn respects Arabic RTL
  let touchStartX = 0;
  const bookEl = document.getElementById('physicalBook');
  bookEl.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].clientX;
  }, { passive: true });
  bookEl.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - touchStartX;
    if (Math.abs(dx) < 42 || !state.currentStory) return;
    const isRtl = state.lang === 'ar';
    const swipedNext = isRtl ? dx > 0 : dx < 0;
    if (swipedNext) goToPage(state.pageIdx + 1, 'next');
    else goToPage(state.pageIdx - 1, 'prev');
  });

  setupParentalGate();
  applyLanguage(state.lang);
}

init();
