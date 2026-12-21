# Les Petites Aventures de Rémi à Paris

Trilingual (FR LTR, EN LTR, vocalized Arabic RTL with Tashkeel) interactive digital picture book for ages 0–3, designed with dedicated **iPad (open-spread book)** and **iPhone (mobile card & dock)** experiences.

## Live Previews
- **GitHub Pages (auto-updated on every push to `main`):** https://adnmanai.github.io/remi-paris-adventures/
- **Cloud Run:** https://remi-paris-adventures-4rl2v6ti5a-ey.a.run.app

## Collection Status
- **Cast:** 7 recurring hero characters (`Rémi`, `Coco`, `Hippo-Bop`, `Bao`, `Gaston`, `Pipo`, `Gigi`) + 7 synced turnaround sheets (`assets/turnarounds/`, `public/assets/turnarounds/`).
- **Published Albums (`stories/story_XX_manifest.json`):**
  - **Vol. 1 — `story_01`:** *Rémi et le Croissant Volé* — **10/10** spreads illustrated
  - **Vol. 2 — `story_02`:** *Le Bain Géant d'Hippo-Bop* — **10/10** spreads illustrated
  - **Vol. 3 — `story_03`:** *Le Pique-Nique Farfelu de Bao* — **10/10** spreads illustrated
  - **Vol. 4 — `story_04`:** *Le Chapeau Volant de Gaston* — **10/10** spreads illustrated
  - **Vol. 5 — `story_05`:** *Bonne Nuit sur les Toits de Paris* — **10/10** spreads illustrated
  - **Vol. 7 — `story_07`:** *Gigi Touche les Nuages* — **8/10** spreads illustrated (`spread_09`–`10` pending)
- **Upcoming / Scripted:** 6 origin scripts (`stories/origines/`) and editorial catalogue (`stories/catalogue/`).
- **Art Queue:** 2 pending spreads in `stories/art_queue.json` (`story_07_spread_09`, `story_07_spread_10`).

## Interactive Games (2D & 3D VR/AR)
- **Arcade Hub:** `./games/` ([public/games/index.html](public/games/index.html))
- **Game 1 — 2D Rayman / Prince of Persia Platformer:** `./games/rayman-2d/` (**6 playable story acts** covering Stories 01–05 & 07, virtual-resolution dynamic camera with look-ahead & platform-locked vertical deadzone, hand-painted Haussmann rooftops, custom illustrated collectibles, cheering companion friends, FR/EN/AR RTL)
- **Game 2 — 3D Spherical-Planet VR/AR World (Super Mario Galaxy style):** `./games/planets-3d/` (all 6 story planets with 2K seamless painterly terrains, true Super Mario Galaxy parallel-transported spherical chase camera with 360° orbit & 3 presets, Star-Spin double jump, WebXR VR/AR support, animated Blender cast `.glb` models & 3D Parisian landmarks)
- **Master Plan:** `docs/GAMES_MASTER_PLAN.md`
- **Blender 4.x → glTF 2.0 Binary (`.glb`) Pipeline:**
  ```bash
  blender --background --python blender/build_remi_assets.py
  blender --background --python blender/build_cast_glbs.py
  blender --background --python blender/build_paris_landmarks.py
  ```

## Collection Model
Stories are published continuously as **Albums / Volumes** (`stories/story_XX_manifest.json`). Adding a new manifest and its spread art under `public/assets/story_XX/spread_NN.jpg` automatically registers it on the bookshelf, reader, and static Pages build via `lib/collection.js`.

## Local Development & Build
```bash
npm install
npm start          # Express server on http://localhost:8080 (serves /api/* and /data/*.json)
npm run validate   # Validates story manifests
npm run build:pages # Builds subpath-safe static bundle into ./dist
```

## Topic-to-Published-Story Workflow (Gemini Only)
1. Provide a story topic (e.g. a funny Rémi moment, new friend, or returning cast).
2. Generate or update the cast sheet (`assets/character_bible_remi_paris.md`) with symmetric RTL-safe silhouettes and locked hex palette.
3. Author `stories/story_XX_manifest.json` (11 spreads, FR/EN/AR with Tashkeel, `word_timings` at ~125 WPM) and register metadata in `stories/collection_meta.json`.
4. Append illustration entries to `stories/art_queue.json`.
5. Generate illustrations using any supported engine:
   - **Nano Banana (in-agent / scheduled every 4h)**
   - **Gemini API:** `GEMINI_API_KEY=... python3 scripts/local_art_worker.py --engine gemini-api --limit 4`
   - **Local ComfyUI (FLUX.1-Kontext / SDXL):** `python3 scripts/local_art_worker.py --engine comfyui --url http://127.0.0.1:8188 --limit 4` (uses `scripts/comfyui_workflow_remi.json`)
6. Optimize & ingest into `public/assets/story_XX/`:
   ```bash
   python3 scripts/ingest-assets.py
   ```
7. Validate, build, and push to `main` (GitHub Actions deploys automatically to GitHub Pages):
   ```bash
   npm run validate && npm run build:pages
   git add -A && git commit -m "feat: add story XX" && git push origin main
   ```
