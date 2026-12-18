const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = Number(process.env.PORT) || 8080;
const HOST = process.env.K_SERVICE ? '0.0.0.0' : '127.0.0.1';

const STORIES_DIR = path.join(__dirname, 'stories');
const PUBLIC_DIR = path.join(__dirname, 'public');

// Master color palette & recurring cast from .agent/rules.md and character_bible_remi_paris.md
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
    portrait: '/assets/cast/remi.jpg',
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
    portrait: '/assets/cast/coco.jpg',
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
    portrait: '/assets/cast/hippo_bop.jpg',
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
    portrait: '/assets/cast/bao.jpg',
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
    portrait: '/assets/covers/story_04_cover.jpg',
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
    portrait: '/assets/story_01/spread_07.jpg',
    palette: ['#2E2925', '#FAF6EE'],
    animation: 'wing_flutter',
    sfxLabel: 'pipo_chirp.mp3'
  }
];

const UPCOMING_STORIES = [
  {
    story_id: 'story_04',
    month: 4,
    status: 'scripted',
    cover: '/assets/covers/story_04_cover.jpg',
    spine_color: '#E6534B',
    accent: '#E6534B',
    ornament: '🎩',
    titles: {
      fr: 'Le Chapeau Volant de Gaston',
      en: "Gaston's Flying Hat",
      ar: 'قُبَّعَةُ غَاسْتُونُ الطَّائِرَةُ'
    },
    theme: {
      fr: 'Pont des Arts & bords de Seine',
      en: 'Pont des Arts & Seine riverbanks',
      ar: 'جِسْرُ الْفُنُونِ وَضِفَافُ نَهْرِ السَّيْنِ'
    }
  },
  {
    story_id: 'story_05',
    month: 5,
    status: 'scripted',
    cover: '/assets/covers/story_05_cover.jpg',
    spine_color: '#3B7A8C',
    accent: '#3B7A8C',
    ornament: '🌙',
    titles: {
      fr: 'Bonne Nuit sur les Toits de Paris',
      en: 'Goodnight Over Parisian Rooftops',
      ar: 'تُصْبِحُونَ عَلَى خَيْرٍ فَوْقَ أَسْطُحِ بَارِيسَ'
    },
    theme: {
      fr: 'Berceuse crépusculaire sur les toits en zinc',
      en: 'Twilight lullaby over Parisian zinc rooftops',
      ar: 'تَهْوِيدَةٌ هَادِئَةٌ فَوْقَ أَسْطُحِ بَارِيسَ'
    }
  }
];

const STORY_VISUAL_META = {
  story_01: {
    cover: '/assets/story_01/spread_01.jpg',
    spine: '#6E352C',
    accent: '#D96B27',
    ornament: '🥐',
    artMap: {
      1: { primary: '/assets/story_01/spread_01.jpg', alt: '/assets/story_01/alt/spread_01.jpg' },
      2: { primary: '/assets/story_01/spread_02.jpg', alt: '/assets/story_01/alt/spread_02.jpg' },
      3: { primary: '/assets/story_01/spread_03.jpg', alt: '/assets/story_01/alt/spread_03.jpg' },
      4: { primary: '/assets/story_01/spread_04.jpg', alt: '/assets/story_01/alt/spread_04.jpg' },
      5: { primary: '/assets/story_01/spread_05.jpg', alt: '/assets/story_01/alt/spread_05.jpg' },
      6: { primary: '/assets/story_01/spread_06.jpg', alt: '/assets/story_01/alt/spread_06.jpg' },
      7: { primary: '/assets/story_01/spread_07.jpg', alt: '/assets/story_01/spread_07.jpg' },
      8: { primary: '/assets/story_01/spread_08.jpg', alt: '/assets/story_01/spread_08.jpg' },
      9: { primary: '/assets/story_01/spread_09.jpg', alt: '/assets/story_01/spread_09.jpg' },
      10: { primary: '/assets/story_01/spread_10.jpg', alt: '/assets/story_01/spread_10.jpg' }
    }
  },
  story_02: {
    cover: '/assets/story_02/spread_01.jpg',
    spine: '#6C849A',
    accent: '#9B86B8',
    ornament: '🫧',
    artMap: {
      1: { primary: '/assets/story_02/spread_01.jpg', alt: '/assets/story_02/spread_01.jpg' },
      2: { primary: '/assets/story_02/spread_02.jpg', alt: '/assets/story_02/spread_02.jpg' },
      3: { primary: '/assets/story_02/spread_03.jpg', alt: '/assets/story_02/spread_03.jpg' },
      4: { primary: '/assets/story_02/spread_04.jpg', alt: '/assets/story_02/spread_04.jpg' }
    },
    fallbackPortraits: {
      5: '/assets/covers/story_04_cover.jpg',
      6: '/assets/cast/remi.jpg',
      7: '/assets/cast/bao.jpg',
      8: '/assets/cast_lineup_remi_coco_hippo_bao.jpg',
      9: '/assets/cast/hippo_bop.jpg',
      10: '/assets/covers/story_05_cover.jpg'
    }
  },
  story_03: {
    cover: '/assets/cast/bao.jpg',
    spine: '#5B9A68',
    accent: '#7BA08C',
    ornament: '🍓',
    artMap: {},
    fallbackPortraits: {
      1: '/assets/cast_lineup_remi_coco_hippo_bao.jpg',
      2: '/assets/cast/bao.jpg',
      3: '/assets/cast/coco.jpg',
      4: '/assets/cast/hippo_bop.jpg',
      5: '/assets/story_01/spread_07.jpg',
      6: '/assets/covers/story_04_cover.jpg',
      7: '/assets/cast/remi.jpg',
      8: '/assets/story_01/spread_09.jpg',
      9: '/assets/cast_lineup_remi_coco_hippo_bao.jpg',
      10: '/assets/covers/story_05_cover.jpg'
    }
  }
};

function loadManifests() {
  if (!fs.existsSync(STORIES_DIR)) return [];
  const files = fs
    .readdirSync(STORIES_DIR)
    .filter((f) => /^story_\d+_manifest\.json$/.test(f))
    .sort();

  return files.map((file) => {
    const raw = fs.readFileSync(path.join(STORIES_DIR, file), 'utf8');
    const data = JSON.parse(raw);
    const id = data.story_id;
    const meta = STORY_VISUAL_META[id] || {
      cover: '/assets/cast/remi_front.jpg',
      spine: '#6E352C',
      accent: '#D96B27',
      ornament: '✨',
      artMap: {},
      fallbackPortraits: {}
    };

    let illustratedCount = 0;
    const spreads = (data.spreads || []).map((sp) => {
      const enriched = { ...sp };
      if (meta.artMap && meta.artMap[sp.spread_number]) {
        enriched.preview_art = meta.artMap[sp.spread_number];
        illustratedCount++;
      } else if (meta.fallbackPortraits && meta.fallbackPortraits[sp.spread_number]) {
        enriched.storyboard_portrait = meta.fallbackPortraits[sp.spread_number];
      }
      return enriched;
    });

    return {
      ...data,
      cover_image: meta.cover,
      spine_color: meta.spine,
      accent_color: meta.accent,
      ornament: meta.ornament,
      illustrated_count: illustratedCount,
      total_story_spreads: 10,
      has_illustrated_panels: illustratedCount > 0,
      spreads
    };
  });
}

app.use(express.static(PUBLIC_DIR, { maxAge: '1h' }));

app.get('/healthz', (_req, res) => {
  res.json({ status: 'ok', service: 'remi-paris-adventures' });
});

app.get('/api/stories', (_req, res) => {
  const manifests = loadManifests();
  const summaries = manifests.map((m, idx) => ({
    story_id: m.story_id,
    series_id: m.series_id,
    month: idx + 1,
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
  res.json({
    series: {
      fr: 'Les Petites Aventures de Rémi à Paris',
      en: "Rémi's Little Parisian Adventures",
      ar: 'مُغَامَرَاتُ رِيمِي الصَّغِيرَةُ فِي بَارِيسَ'
    },
    stories: summaries,
    upcoming: UPCOMING_STORIES
  });
});

app.get('/api/stories/:id', (req, res) => {
  const manifests = loadManifests();
  const story = manifests.find((m) => m.story_id === req.params.id);
  if (!story) {
    return res.status(404).json({ error: 'Story manifest not found' });
  }
  return res.json(story);
});

app.get('/api/cast', (_req, res) => {
  res.json({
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
      gaston_collar: '#E6534B'
    },
    sheets: [
      { title: 'Series Cast Lineup', src: '/assets/cast_lineup_remi_coco_hippo_bao.jpg' },
      { title: 'Rémi Turnaround & Expressions', src: '/assets/remi_fox_turnaround_sheet.jpg' },
      { title: 'Story 01 — Spread 7 (Pipo & Golden Croissant)', src: '/assets/story_01/spread_07.jpg' },
      { title: 'Story 01 — Spread 10 (Parisian Bedtime)', src: '/assets/story_01/spread_10.jpg' },
      { title: 'Story 02 — Spread 1 (Seine Bathtub)', src: '/assets/story_02/spread_01.jpg' },
      { title: 'Story 02 — Spread 3 (Giant Balcony Bubble)', src: '/assets/story_02/spread_03.jpg' },
      { title: 'Story 04 — Cover (Gaston’s Flying Hat)', src: '/assets/covers/story_04_cover.jpg' },
      { title: 'Story 05 — Cover (Goodnight Rooftops)', src: '/assets/covers/story_05_cover.jpg' }
    ],
    cast: CAST
  });
});

app.get('*', (_req, res) => {
  res.sendFile(path.join(PUBLIC_DIR, 'index.html'));
});

app.listen(PORT, HOST, () => {
  console.log(`Les Petites Aventures de Rémi à Paris running at http://localhost:${PORT}`);
});
