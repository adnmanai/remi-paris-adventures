const express = require('express');
const path = require('path');
const {
  loadManifests,
  buildStoriesIndexPayload,
  buildCastPayload
} = require('./lib/collection');

const app = express();
const PORT = process.env.PORT || 8080;
const HOST = '0.0.0.0';
const PUBLIC_DIR = path.join(__dirname, 'public');

app.use(express.static(PUBLIC_DIR, { maxAge: '1h' }));

app.get('/healthz', (_req, res) => {
  res.json({ status: 'ok', service: 'remi-paris-adventures' });
});

function sendStoriesIndex(_req, res) {
  res.json(buildStoriesIndexPayload());
}

function sendStoryById(req, res) {
  const story = loadManifests().find((m) => m.story_id === req.params.id);
  if (!story) {
    return res.status(404).json({ error: 'Story not found' });
  }
  return res.json(story);
}

function sendCast(_req, res) {
  res.json(buildCastPayload());
}

// API routes (backward compatible)
app.get('/api/stories', sendStoriesIndex);
app.get('/api/stories/:id', sendStoryById);
app.get('/api/cast', sendCast);

// Static JSON routes (identical to GitHub Pages build in dist/data/)
app.get('/data/stories.json', sendStoriesIndex);
app.get('/data/stories/:id.json', sendStoryById);
app.get('/data/cast.json', sendCast);

app.get('*', (_req, res) => {
  res.sendFile(path.join(PUBLIC_DIR, 'index.html'));
});

app.listen(PORT, HOST, () => {
  console.log(`Rémi Digital Book listening on http://${HOST}:${PORT}`);
});
