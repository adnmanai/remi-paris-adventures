# Project Rules — Les Petites Aventures de Rémi à Paris

## 1\. Visual Identity & Master Color Palette

Always use these exact hex values in shaders, materials, and UI themes:

- **Rémi (Red Fox — Hero):** Fur `#D96B27` \| Parisian Coat `#6E352C` \| Bow Tie `#3B7A8C`  
- **Coco (Crocodile):** Skin `#5B9A68` \| Scarf `#F7C948`  
- **Hippo-Bop (Hippopotamus):** Skin `#9B86B8` \| Beret `#6C849A`  
- **Bao (Panda):** Fur `#FAF6EE` / `#2E2925` \| Vest `#7BA08C`  
- **Gaston (Pigeon):** Feathers `#8A9BA8` \| Collar `#E6534B`  
- **Pipo (Magpie):** Feathers `#2E2925` / `#FAF6EE`  
- **Background / Paper Base:** `#FAF6EE`  
- **Linework & Text:** `#2E2925`

## 2\. Trilingual & RTL Rules

- Support **French (`fr`, LTR master)**, **English (`en`, LTR)**, and **Vocalized Arabic (`ar`, RTL with 100% Tashkeel/Harakat)**.  
- Never bake text into 3D textures or 2D illustration layers.  
- Always load story text, audio paths, and interaction triggers from `stories/story_XX_manifest.json`.  
- When `locale == "ar"`, flip horizontal UI alignment and set layout direction to RTL.

## 3\. Blender Export Standard

- Export runtime 3D assets to `assets/`.  
- Format: **glTF 2.0 Binary (`.glb`)**, **\+Y Up**, **Apply Modifiers**, **Baked Animations (NLA tracks)**.  
- Required hero animations for `remi_fox.glb`: `idle`, `walk`, `tail_wag_bounce`, `sniff`.