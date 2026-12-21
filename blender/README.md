# Blender → glTF 2.0 Binary (`.glb`) Asset Pipeline

This script builds runtime `.glb` models matching `.agent/rules.md` (**`+Y Up`**, **Apply Modifiers**, **locked hex palette**, **baked NLA animations**):
- `remi_fox.glb` with animations: `idle`, `walk`, `tail_wag_bounce`, `sniff`
- `story_planets_pack.glb` with the 6 stylized story planet cores

## Run Locally (macOS / Windows / Linux)

```bash
blender --background --python blender/build_remi_assets.py
```

Outputs are written directly to:
- `public/games/assets/models/remi_fox.glb`
- `public/games/assets/models/story_planets_pack.glb`

Once committed and pushed to `main`, the 3D planet game (`public/games/planets-3d/`) automatically loads `remi_fox.glb` (and seamlessly falls back to the articulated procedural Three.js Rémi when `.glb` files are not yet built).
