# Master Plan — Rémi à Paris: Two-Game Interactive Universe

> **Series:** *Les Petites Aventures de Rémi à Paris* (FR LTR • EN LTR • AR RTL 100% Tashkeel)  
> **Palette Lock (from `.agent/rules.md`):**  
> Rémi `#D96B27` / `#6E352C` / `#3B7A8C` • Coco `#5B9A68` / `#F7C948` • Hippo-Bop `#9B86B8` / `#6C849A` • Bao `#FAF6EE` / `#2E2925` / `#7BA08C` • Gaston `#8A9BA8` / `#E6534B` • Gigi `#F7C948` / `#8C6239` / `#E6534B` • Paper `#FAF6EE` • Ink `#2E2925`

---

## 1. Vision & Architecture Overview

Both games are built directly inside `public/games/` so they run seamlessly on:
- **GitHub Pages** (`https://adnmanai.github.io/remi-paris-adventures/games/`)
- **Cloud Run / Express** (`http://localhost:8080/games/`)
- **iPad, iPhone, Desktop, and WebXR VR/AR Headsets**

They consume the **exact same single source of truth** as the digital book reader:
- `data/stories.json` (collection index)
- `data/stories/<story_id>.json` (11 trilingual spreads with Tashkeel, art URLs, and interactive props)
- `assets/story_XX/spread_YY.jpg` (existing watercolor illustrations)
- `assets/models/*.glb` (optional locally-baked Blender glTF 2.0 Binary models)

---

## 2. Game 1 — *Rémi: La Poursuite sur les Toits* (2D Rayman / Prince of Persia Platformer)

**Location:** `public/games/rayman-2d/index.html`

### Pillars
1. **Flow & Acrobatics (Rayman Legends + Prince of Persia: The Lost Crown):**
   - Responsive acceleration/deceleration curve with snappy air control
   - **Coyote time** (`110 ms`) & **jump buffering** (`130 ms`)
   - **Variable jump height** (release early for short hop)
   - **Double jump + tail-spin glide** (hold Jump mid-air)
   - **Air dash / swoosh** (`Shift` / `X` / `K` / Dash button) with golden ribbon afterimages
   - **Wall slide & wall jump** on chimney/gable faces with puff particles
   - **Bouncy bakery awnings & giant iridescent soap bubbles**
2. **Hand-Painted Parisian Watercolor Presentation:**
   - Multi-layer parallax sky, Eiffel Tower silhouette, Haussmann facades, chimneys, zinc roofs, trees, and subtle paper grain overlay
   - Articulated procedural Rémi fox with ears, burgundy coat, fluttering teal bow tie, blinking eyes, squash-and-stretch on jump/land/dash, and dynamic tail curve
3. **Three Playable Story Acts:**
   - **Acte I — *Le Croissant Volé*** (Morning bakery rooftops — chase Pipo & collect golden croissants)
   - **Acte II — *Le Bain Géant*** (Bubble balconies — bounce across giant soap bubbles over the Seine)
   - **Acte III — *Le Chapeau Volant*** (Windy Pont des Arts — wall-jump chimneys & dash through autumn leaves to rescue Gaston's hat)
4. **Audio, Accessibility & Trilingual Support:**
   - Synthesized Web Audio foley (jumps, wall-slide, bouncy boings, ascending pentatonic croissant chimes, dash whoosh, victory chord)
   - Full keyboard + iPad/iPhone touch controls
   - Live FR / EN / AR language switcher with RTL layout flip

---

## 3. Game 2 — *Les Planètes de Rémi* (3D Super Mario Galaxy-Style VR/AR Story World)

**Location:** `public/games/planets-3d/index.html`

### Pillars
1. **Solar-System Story Overview ("See All the Planets & What's Happening"):**
   - Default galaxy view orbits **all 6 live story planets** around a glowing golden Parisian Sun (beacon spire + floating stars):
     - **`story_01` — Planète Boulangerie** (`#D96B27`): orbiting croissants & warm bakery glow
     - **`story_02` — Planète Bulles** (`#9B86B8` / `#6C849A`): drifting iridescent soap bubbles
     - **`story_03` — Planète Parc Monceau** (`#5B9A68`): miniature trees & orbiting strawberries
     - **`story_04` — Planète Pont des Arts** (`#E6534B`): swirling autumn leaves & Gaston's orbiting hat
     - **`story_05` — Planète Toits Étoilés** (`#3B7A8C`): twinkling streetlamps & floating gold stars
     - **`story_07` — Planète Nuages de Gigi** (`#F7C948`): puffy orbiting cloud rings & red balloon
2. **True Spherical Gravity (Super Mario Galaxy Feel):**
   - Click/tap any planet (or select from the bottom dock) to fly seamlessly onto its curved surface.
   - Rémi walks & jumps around **360° of the sphere**, continuously aligned to the outward surface normal via quaternion slerp.
3. **Interactive Book-to-Game Integration:**
   - Each planet places **story-beat lantern beacons** around its surface.
   - Walking near a beacon (or clicking it) opens the **actual illustrated trilingual book spread** loaded directly from `data/stories/<story_id>.json` (FR / EN / AR RTL Tashkeel).
   - Collecting stars & unlocking story beats updates planet completion rings visible right from the Galaxy Map!
4. **WebXR VR & AR Ready:**
   - Built-in **VR mode** (`immersive-vr`) & **AR passthrough mode** (`immersive-ar`) detection using `navigator.xr`.
   - Automatic graceful fallback to smooth Orbit/Drag/Touch + Planet Camera on devices without XR hardware.
5. **Blender glTF/GLB Asset Support:**
   - Attempts to load `../assets/models/remi_fox.glb` if exported locally via Blender.
   - Seamlessly uses a high-craft articulated procedural Three.js Rémi (exact hex palette, animated legs & tail) when the `.glb` is not yet present.

---

## 4. Blender Asset Pipeline (`glTF 2.0 Binary / .glb`)

**Files:** `blender/build_remi_assets.py` & `blender/README.md`

Run locally on macOS/Windows/Linux with Blender installed:
```bash
blender --background --python blender/build_remi_assets.py
```

Outputs to `public/games/assets/models/`:
- `remi_fox.glb` — `+Y Up`, applied modifiers, baked NLA tracks: `idle`, `walk`, `tail_wag_bounce`, `sniff`
- `story_planets_pack.glb` — stylized low-poly planet cores & beacon props using the locked hex palette

---

## 5. Production Roadmap

| Phase | Deliverable | Status |
| --- | --- | --- |
| Phase 1 | Master Plan & Arcade Hub (`/games/`) | Complete |
| Phase 2 | Game 1: 2D Rayman/PoP Platformer (3 Story Acts) | Complete |
| Phase 3 | Game 2: 3D Spherical-Planet VR/AR Story World (6 Story Planets) | Complete |
| Phase 4 | Blender → glTF/GLB Procedural Build Script | Complete |
| Phase 5 | Run Blender locally to bake custom sculpted `remi_fox.glb` + add voiceover `.mp3` clips | Ready for local run |
