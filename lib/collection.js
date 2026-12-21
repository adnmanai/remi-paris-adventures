const fs = require('fs');
const path = require('path');

const ROOT_DIR = path.join(__dirname, '..');
const STORIES_DIR = path.join(ROOT_DIR, 'stories');
const PUBLIC_ASSETS_DIR = path.join(ROOT_DIR, 'public', 'assets');

const CAST = [
  {
    id: 'remi',
    names: { fr: 'Rémi', en: 'Rémi', ar: 'رِيمِي' },
    species: { fr: 'Renard roux parisien', en: 'Parisian Red Fox', ar: 'ثَعْلَبٌ أَحْمَرُ بَارِيسِيٌّ' },
    role: {
      fr: 'Curieux, malin, un peu gourmand, toujours prêt à aider ses amis.',
      en: 'Curious, clever, a little peckish, always ready to help his friends.',
      ar: 'فُضُولِيٌّ، ذَكِيٌّ، يُحِبُّ الطَّعَامَ اللَّذِيذَ وَيُسَاعِدُ أَصْدِقَاءَهُ دَائِمًا.'
    },
    outfit: {
      fr: 'Manteau bordeaux symétrique & nœud papillon bleu sarcelle centré',
      en: 'Symmetric burgundy coat & centered teal bow tie',
      ar: 'مِعْطَفٌ عُنَّابِيٌّ مُتَمَاثِلٌ وَرَبْطَةُ عُنُقٍ زَرْقَاءُ فِي الْمُنْتَصَفِ'
    },
    portrait: 'assets/cast/remi.jpg',
    palette: ['#D96B27', '#6E352C', '#3B7A8C'],
    animation: 'tail_wag_bounce',
    sfxLabel: 'remi_giggle.mp3'
  },
  {
    id: 'coco',
    names: { fr: 'Coco', en: 'Coco', ar: 'كُوكُو' },
    species: { fr: 'Crocodile vert tout doux', en: 'Gentle Green Crocodile', ar: 'تِمْسَاحٌ أَخْضَرُ لَطِيفٌ' },
    role: {
      fr: 'Maladroit, grand souriant, adore les éclaboussures et les baguettes.',
      en: 'Playfully clumsy, big-smiling, loves splashes and warm baguettes.',
      ar: 'مَرِحٌ وَبَاسِمٌ دَائِمًا، يُحِبُّ رَشَّ الْمَاءِ وَالْخُبْزَ الْفَرَنْسِيَّ.'
    },
    outfit: {
      fr: 'Écharpe moutarde tricotée centrée',
      en: 'Centered mustard knit scarf',
      ar: 'وِشَاحٌ خَرْدَلِيٌّ صُوفِيٌّ فِي الْمُنْتَصَفِ'
    },
    portrait: 'assets/cast/coco.jpg',
    palette: ['#5B9A68', '#F7C948'],
    animation: 'chomp_smile',
    sfxLabel: 'coco_splash.mp3'
  },
  {
    id: 'hippo_bop',
    names: { fr: 'Hippo-Bop', en: 'Hippo-Bop', ar: 'هِيبُو بُوبْ' },
    species: { fr: 'Hippopotame dodu mauve', en: 'Plump Lilac Hippo', ar: 'فَرَسُ نَهْرٍ بَنَفْسَجِيٌّ لَطِيفٌ' },
    role: {
      fr: 'Endormi, adore faire de grosses bulles et danser doucement.',
      en: 'Sleepy, loves blowing giant soap bubbles and dancing gently.',
      ar: 'نَعْسَانُ وَهَادِئٌ، يُحِبُّ صُنْعَ الْفُقَّاعَاتِ الْعِمْلَاقَةِ وَالرَّقْصَ اللَّطِيفَ.'
    },
    outfit: {
      fr: 'Petit béret rond gris-bleu centré',
      en: 'Centered round slate-blue beret',
      ar: 'قُبَّعَةٌ بَارِيسِيَّةٌ مُسْتَدِيرَةٌ رَمَادِيَّةٌ زَرْقَاءُ'
    },
    portrait: 'assets/cast/hippo_bop.jpg',
    palette: ['#9B86B8', '#6C849A'],
    animation: 'belly_bounce',
    sfxLabel: 'hippo_snore_bubble.mp3'
  },
  {
    id: 'bao',
    names: { fr: 'Bao', en: 'Bao', ar: 'بَاوْ' },
    species: { fr: 'Panda rondouillard', en: 'Chubby Little Panda', ar: 'بَانْدَا صَغِيرٌ لَطِيفٌ' },
    role: {
      fr: 'Gourmand distrait, cherche toujours son croissant ou son bambou.',
      en: 'Sweetly absent-minded foodie, always hunting for his croissant or bamboo.',
      ar: 'يُحِبُّ الطَّعَامَ وَيَبْحَثُ دَائِمًا عَنْ كُرُوَاسَانِهِ أَوْ خَيْزُرَانِهِ.'
    },
    outfit: {
      fr: 'Gilet vert sauge symétrique',
      en: 'Symmetric sage-green vest',
      ar: 'سُتْرَةٌ خَضْرَاءُ نَاعِمَةٌ مُتَمَاثِلَةٌ'
    },
    portrait: 'assets/cast/bao.jpg',
    palette: ['#FAF6EE', '#2E2925', '#7BA08C'],
    animation: 'roly_poly_roll',
    sfxLabel: 'bao_munch.mp3'
  },
  {
    id: 'gaston',
    names: { fr: 'Gaston', en: 'Gaston', ar: 'غَاسْتُونْ' },
    species: { fr: 'Pigeon parisien rond', en: 'Round Parisian Pigeon', ar: 'حَمَامَةٌ بَارِيسِيَّةٌ لَطِيفَةٌ' },
    role: {
      fr: 'Commentateur pressé, fait « roucoucou » sur les bancs du parc.',
      en: 'Bustling park commentator, cooing helpful clues from every bench.',
      ar: 'مُرَاقِبٌ نَشِيطٌ يَهْدِلُ عَلَى مَقَاعِدِ الْحَدِيقَةِ لِيَدُلَّ أَصْدِقَاءَهُ.'
    },
    outfit: {
      fr: 'Petit col en laine rouge centré',
      en: 'Centered red wool collar',
      ar: 'طَوْقٌ صُوفِيٌّ أَحْمَرُ فِي الْمُنْتَصَفِ'
    },
    portrait: 'assets/covers/story_04_cover.jpg',
    palette: ['#8A9BA8', '#E6534B'],
    animation: 'head_bob',
    sfxLabel: 'gaston_coo.mp3'
  },
  {
    id: 'pipo',
    names: { fr: 'Pipo', en: 'Pipo', ar: 'بِيبُو' },
    species: { fr: 'Pie farceuse des toits', en: 'Playful Rooftop Magpie', ar: 'عَقْعَقٌ مَرِحٌ فَوْقَ الْأَسْطُحِ' },
    role: {
      fr: 'Chipeuse rigolote d’objets brillants, jamais méchante.',
      en: 'Mischievous collector of shiny treats, always kind at heart.',
      ar: 'يُحِبُّ الْأَشْيَاءَ اللَّامِعَةَ وَالْمَقَالِبَ اللَّطِيفَةَ بِقَلْبٍ طَيِّبٍ.'
    },
    outfit: {
      fr: 'Plumes noires et blanches symétriques',
      en: 'Symmetric black-and-white feathers',
      ar: 'رِيشٌ أَسْوَدُ وَأَبْيَضُ مُتَمَاثِلٌ'
    },
    portrait: 'assets/story_01/spread_07.jpg',
    palette: ['#2E2925', '#FAF6EE'],
    animation: 'wing_flutter',
    sfxLabel: 'pipo_chirp.mp3'
  },
  {
    id: 'gigi',
    names: { fr: 'Gigi', en: 'Gigi', ar: 'جِيجِي' },
    species: { fr: 'Girafe parisienne toute douce', en: 'Gentle Parisian Giraffe', ar: 'زَرَافَةٌ بَارِيسِيَّةٌ لَطِيفَةٌ' },
    role: {
      fr: 'Curieuse et très grande, adore attraper les objets en hauteur pour aider ses amis.',
      en: 'Curious and tall, loves reaching high branches and shelves to help her friends.',
      ar: 'فُضُولِيَّةٌ وَطَوِيلَةٌ، تُحِبُّ الْوُصُولَ إِلَى الْأَغْصَانِ الْعَالِيَةِ لِمُسَاعَدَةِ أَصْدِقَائِهَا.'
    },
    outfit: {
      fr: 'Petit nœud papillon rouge corail centré',
      en: 'Centered coral-red bow tie',
      ar: 'رَبْطَةُ عُنُقٍ حَمْرَاءُ مَرْجَانِيَّةٌ فِي الْمُنْتَصَفِ'
    },
    portrait: 'assets/cast/gigi.jpg',
    palette: ['#F7C948', '#8C6239', '#E6534B'],
    animation: 'neck_stretch_peek',
    sfxLabel: 'gigi_giggle.mp3'
  }
];

function loadCollectionMeta() {
  const metaPath = path.join(STORIES_DIR, 'collection_meta.json');
  if (!fs.existsSync(metaPath)) return { series: {}, stories: {}, upcoming: [] };
  return JSON.parse(fs.readFileSync(metaPath, 'utf8'));
}

function discoverSpreadArt(storyId, spreadNum, metaFit) {
  const pad = String(spreadNum).padStart(2, '0');
  const primaryRel = `assets/${storyId}/spread_${pad}.jpg`;
  const altRel = `assets/${storyId}/alt/spread_${pad}.jpg`;
  const primaryAbs = path.join(PUBLIC_ASSETS_DIR, storyId, `spread_${pad}.jpg`);
  const altAbs = path.join(PUBLIC_ASSETS_DIR, storyId, 'alt', `spread_${pad}.jpg`);

  if (!fs.existsSync(primaryAbs)) return null;
  // Generated Nano Banana 1:1 plates (spread_07, spread_10, story_02/*) fill cleanly;
  // vertical comic crops use 'contain' so props like the basket never clip.
  const isVerticalCrop = storyId === 'story_01' && ![7, 10].includes(spreadNum);
  return {
    primary: primaryRel,
    alt: fs.existsSync(altAbs) ? altRel : primaryRel,
    fit: isVerticalCrop ? 'contain' : (metaFit === 'contain' ? 'cover' : (metaFit || 'cover'))
  };
}

function loadManifests() {
  if (!fs.existsSync(STORIES_DIR)) return [];
  const collectionMeta = loadCollectionMeta();
  const files = fs
    .readdirSync(STORIES_DIR)
    .filter((f) => /^story_\d+_manifest\.json$/.test(f))
    .sort();

  return files.map((file, idx) => {
    const raw = fs.readFileSync(path.join(STORIES_DIR, file), 'utf8');
    const data = JSON.parse(raw);
    const id = data.story_id;
    const meta = (collectionMeta.stories && collectionMeta.stories[id]) || {};

    let illustratedCount = 0;
    const spreads = (data.spreads || []).map((sp) => {
      const enriched = { ...sp };
      const art = discoverSpreadArt(id, sp.spread_number, meta.fit);
      if (art) {
        enriched.preview_art = art;
        illustratedCount++;
      } else if (meta.fallback_portraits && meta.fallback_portraits[String(sp.spread_number)]) {
        enriched.storyboard_portrait = meta.fallback_portraits[String(sp.spread_number)];
      }
      return enriched;
    });

    const autoCover = fs.existsSync(path.join(PUBLIC_ASSETS_DIR, id, 'spread_01.jpg'))
      ? `assets/${id}/spread_01.jpg`
      : 'assets/cast/remi_front.jpg';

    return {
      ...data,
      volume: meta.volume || idx + 1,
      cover_image: meta.cover || autoCover,
      spine_color: meta.spine || '#6E352C',
      accent_color: meta.accent || '#D96B27',
      ornament: meta.ornament || '✨',
      illustrated_count: illustratedCount,
      total_story_spreads: 10,
      has_illustrated_panels: illustratedCount > 0,
      spreads
    };
  });
}

function buildStoriesIndexPayload() {
  const collectionMeta = loadCollectionMeta();
  const manifests = loadManifests();
  const summaries = manifests.map((m) => ({
    story_id: m.story_id,
    series_id: m.series_id,
    volume: m.volume,
    age_range: m.age_range,
    pod_page_count: m.pod_page_count,
    trim_size_inches: m.trim_size_inches,
    cover_image: m.cover_image,
    spine_color: m.spine_color,
    accent_color: m.accent_color,
    ornament: m.ornament,
    illustrated_count: m.illustrated_count,
    total_story_spreads: m.total_story_spreads,
    has_illustrated_panels: m.has_illustrated_panels,
    spread_count: m.spreads.length,
    supported_languages: m.supported_languages
  }));
  return {
    series: collectionMeta.series || {
      fr: 'Les Petites Aventures de Rémi à Paris',
      en: "Rémi's Little Parisian Adventures",
      ar: 'مُغَامَرَاتُ رِيمِي الصَّغِيرَةُ فِي بَارِيسَ'
    },
    stories: summaries,
    upcoming: collectionMeta.upcoming || []
  };
}

function buildCastPayload() {
  return {
    palette: {
      paper: '#FAF6EE',
      ink: '#2E2925',
      remi_fur: '#D96B27',
      remi_coat: '#6E352C',
      remi_bowtie: '#3B7A8C',
      coco_skin: '#5B9A68',
      coco_scarf: '#F7C948',
      hippo_skin: '#9B86B8',
      hippo_beret: '#6C849A',
      bao_vest: '#7BA08C',
      gaston_feathers: '#8A9BA8',
      gaston_collar: '#E6534B',
      gigi_fur: '#F7C948',
      gigi_spots: '#8C6239',
      gigi_bowtie: '#E6534B'
    },
    sheets: [
      { title: 'Series Cast Lineup', src: 'assets/cast_lineup_remi_coco_hippo_bao.jpg' },
      { title: 'Rémi Turnaround & Expressions', src: 'assets/remi_fox_turnaround_sheet.jpg' },
      { title: 'Coco Turnaround Sheet', src: 'assets/turnarounds/coco_crocodile_turnaround_sheet.jpg' },
      { title: 'Hippo-Bop Turnaround Sheet', src: 'assets/turnarounds/hippo_bop_turnaround_sheet.jpg' },
      { title: 'Bao Turnaround Sheet', src: 'assets/turnarounds/bao_panda_turnaround_sheet.jpg' },
      { title: 'Gaston Turnaround Sheet', src: 'assets/turnarounds/gaston_pigeon_turnaround_sheet.jpg' },
      { title: 'Pipo Turnaround Sheet', src: 'assets/turnarounds/pipo_magpie_turnaround_sheet.jpg' },
      { title: 'Gigi Turnaround Sheet', src: 'assets/turnarounds/gigi_giraffe_turnaround_sheet.jpg' },
      { title: 'Milo Turnaround Sheet', src: 'assets/turnarounds/milo_cat_turnaround_sheet.jpg' },
      { title: 'Story 01 — Spread 7 (Pipo & Golden Croissant)', src: 'assets/story_01/spread_07.jpg' },
      { title: 'Story 01 — Spread 10 (Parisian Bedtime)', src: 'assets/story_01/spread_10.jpg' },
      { title: 'Story 02 — Spread 1 (Seine Bathtub)', src: 'assets/story_02/spread_01.jpg' },
      { title: 'Story 02 — Spread 3 (Giant Balcony Bubble)', src: 'assets/story_02/spread_03.jpg' },
      { title: 'Story 02 — Spread 8 (Courtyard Foam Hats)', src: 'assets/story_02/spread_08.jpg' },
      { title: 'Story 02 — Spread 10 (Bubble Bedtime)', src: 'assets/story_02/spread_10.jpg' },
      { title: 'Story 03 — Spread 1 (Parc Monceau Picnic)', src: 'assets/story_03/spread_01.jpg' },
      { title: 'Story 03 — Spread 5 (Pipo’s Tickling Feather)', src: 'assets/story_03/spread_05.jpg' },
      { title: 'Story 04 — Cover (Gaston’s Flying Hat)', src: 'assets/covers/story_04_cover.jpg' },
      { title: 'Story 04 — Spread 3 (Windy Boulevard Chase)', src: 'assets/story_04/spread_03.jpg' },
      { title: 'Story 04 — Spread 8 (Gaston’s Rooftop Rescue)', src: 'assets/story_04/spread_08.jpg' },
      { title: 'Story 05 — Cover (Goodnight Rooftops)', src: 'assets/covers/story_05_cover.jpg' },
      { title: 'Story 05 — Spread 1 (Twilight Over Paris)', src: 'assets/story_05/spread_01.jpg' },
      { title: 'Story 05 — Spread 9 (Starry Goodnight)', src: 'assets/story_05/spread_09.jpg' },
      { title: 'Story 07 — Spread 1 (Gigi Touches the Clouds)', src: 'assets/story_07/spread_01.jpg' },
      { title: 'Story 07 — Spread 5 (Reaching the High Branch)', src: 'assets/story_07/spread_05.jpg' }
    ],
    cast: CAST
  };
}

module.exports = {
  loadManifests,
  buildStoriesIndexPayload,
  buildCastPayload
};
