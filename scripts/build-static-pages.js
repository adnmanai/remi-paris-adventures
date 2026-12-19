#!/usr/bin/env node
/**
 * Builds a static, subpath-safe GitHub Pages bundle into ./dist:
 *  - Copies ./public -> ./dist
 *  - Generates ./dist/data/stories.json, ./dist/data/stories/<id>.json, ./dist/data/cast.json
 *  - Adds .nojekyll and 404.html fallback
 */
const fs = require('fs');
const path = require('path');
const {
  loadManifests,
  buildStoriesIndexPayload,
  buildCastPayload
} = require('../lib/collection');

const ROOT = path.resolve(__dirname, '..');
const PUBLIC_DIR = path.join(ROOT, 'public');
const DIST_DIR = path.join(ROOT, 'dist');
const DATA_DIR = path.join(DIST_DIR, 'data');
const STORIES_DATA_DIR = path.join(DATA_DIR, 'stories');

function copyDir(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const srcPath = path.join(src, entry.name);
    const destPath = path.join(dest, entry.name);
    if (entry.isDirectory()) {
      copyDir(srcPath, destPath);
    } else {
      fs.copyFileSync(srcPath, destPath);
    }
  }
}

fs.rmSync(DIST_DIR, { recursive: true, force: true });
copyDir(PUBLIC_DIR, DIST_DIR);

fs.mkdirSync(STORIES_DATA_DIR, { recursive: true });

const indexPayload = buildStoriesIndexPayload();
fs.writeFileSync(path.join(DATA_DIR, 'stories.json'), JSON.stringify(indexPayload, null, 2));

const castPayload = buildCastPayload();
fs.writeFileSync(path.join(DATA_DIR, 'cast.json'), JSON.stringify(castPayload, null, 2));

const manifests = loadManifests();
for (const manifest of manifests) {
  fs.writeFileSync(
    path.join(STORIES_DATA_DIR, `${manifest.story_id}.json`),
    JSON.stringify(manifest, null, 2)
  );
}

// GitHub Pages helpers
fs.writeFileSync(path.join(DIST_DIR, '.nojekyll'), '');
fs.copyFileSync(path.join(DIST_DIR, 'index.html'), path.join(DIST_DIR, '404.html'));

console.log(`Built static GitHub Pages bundle in ./dist (${manifests.length} stories).`);
