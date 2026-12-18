const fs = require('fs');
const path = require('path');

const storiesDir = path.join(__dirname, '..', 'stories');
const files = fs
  .readdirSync(storiesDir)
  .filter((f) => /^story_\d+_manifest\.json$/.test(f))
  .sort();

if (files.length === 0) {
  console.error('No story_XX_manifest.json files found in stories/');
  process.exit(1);
}

let errors = 0;

for (const file of files) {
  const fullPath = path.join(storiesDir, file);
  const data = JSON.parse(fs.readFileSync(fullPath, 'utf8'));
  const codes = (data.supported_languages || []).map((l) => l.code);

  for (const reqCode of ['fr', 'en', 'ar']) {
    if (!codes.includes(reqCode)) {
      console.error(`[FAIL] ${file}: missing language '${reqCode}'`);
      errors++;
    }
  }

  const arLang = (data.supported_languages || []).find((l) => l.code === 'ar');
  if (!arLang || arLang.direction !== 'rtl' || arLang.vocalized_tashkeel !== true) {
    console.error(`[FAIL] ${file}: Arabic config must have direction='rtl' and vocalized_tashkeel=true`);
    errors++;
  }

  if (!Array.isArray(data.spreads) || data.spreads.length < 11) {
    console.error(`[FAIL] ${file}: expected at least 11 spreads, got ${data.spreads?.length}`);
    errors++;
  }

  for (const sp of data.spreads || []) {
    for (const lang of ['fr', 'en', 'ar']) {
      const loc = sp.localization?.[lang];
      if (!loc || !loc.text || !Array.isArray(loc.word_timings_ms) || loc.word_timings_ms.length === 0) {
        console.error(`[FAIL] ${file} spread ${sp.spread_number} (${lang}): missing text or word_timings_ms`);
        errors++;
      }
    }
  }

  console.log(`[OK] ${file} — ${data.story_id} (${data.spreads.length} spreads, FR/EN/AR RTL Tashkeel valid)`);
}

if (errors > 0) {
  console.error(`Manifest validation failed with ${errors} error(s).`);
  process.exit(1);
}

console.log(`All ${files.length} story manifests passed validation.`);
