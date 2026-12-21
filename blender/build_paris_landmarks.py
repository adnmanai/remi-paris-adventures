"""
Blender 4.0+ -> glTF 2.0 Binary (.glb) Parisian Storybook Landmarks & Props Pack
Les Petites Aventures de Rémi à Paris

Exports `public/games/assets/models/paris_landmarks.glb` containing 10 named,
origin-centered (+Y Up, base at Y=0 in glTF) high-craft 3D storybook props:
  - Prop_Boulangerie   (Haussmann bakery with mansard roof, striped awning & croissant sign)
  - Prop_Haussmann     (Parisian apartment building with zinc roof, chimneys & warm windows)
  - Prop_Streetlamp    (Ornate Parisian wrought-iron lantern post with glowing warm glass)
  - Prop_Tree          (Lush multi-canopy Parisian chestnut tree with blossoms)
  - Prop_StoryPortal   (Open 3D picture-book on golden wrought-iron lectern + arch)
  - Prop_Star          (Plump 5-pointed rounded golden star with cute storybook eyes)
  - Prop_Bathtub       (Clawfoot Parisian porcelain bathtub overflowing with foam & ducky)
  - Prop_Picnic        (Checkered Parc Monceau blanket, wicker basket & strawberries)
  - Prop_Bridge        (Arched stone Pont des Arts bridge with twin globe lamps)
  - Prop_CloudIsland   (Sculpted fluffy cloud island with Parisian red balloon)

Usage:
  blender --background --python-exit-code 1 --python blender/build_paris_landmarks.py
"""
import bmesh
import math
import os
import sys

try:
    import bpy
except ImportError:
    print("Run inside Blender: blender --background --python blender/build_paris_landmarks.py")
    sys.exit(1)

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT_DIR, "public", "games", "assets", "models")
os.makedirs(OUT_DIR, exist_ok=True)


def srgb_to_linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_rgba(hex_str, alpha=1.0):
    h = hex_str.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))
    return (srgb_to_linear(r), srgb_to_linear(g), srgb_to_linear(b), alpha)


C = {
    "paper": hex_rgba("#FAF6EE"),
    "stone": hex_rgba("#EFE4D2"),
    "stone_trim": hex_rgba("#DFCBB0"),
    "ink": hex_rgba("#2E2925"),
    "slate": hex_rgba("#586E80"),
    "slate_dark": hex_rgba("#3E5060"),
    "burgundy": hex_rgba("#6E352C"),
    "remi_orange": hex_rgba("#D96B27"),
    "teal": hex_rgba("#3B7A8C"),
    "coral": hex_rgba("#E6534B"),
    "gold": hex_rgba("#F7C948"),
    "warm_glow": hex_rgba("#FFE58F"),
    "green": hex_rgba("#5B9A68"),
    "green_light": hex_rgba("#7EB884"),
    "sage": hex_rgba("#7BA08C"),
    "lilac": hex_rgba("#9B86B8"),
    "foam": hex_rgba("#F2FAFF"),
    "wood": hex_rgba("#8C6239"),
}

MATS = {}


def get_mat(key, rough=0.7, metal=0.0, emit_hex=None, emit_strength=0.0):
    mkey = (key, rough, metal, emit_hex, emit_strength)
    if mkey in MATS:
        return MATS[mkey]
    m = bpy.data.materials.new(name=f"Mat_{key}_{len(MATS)}")
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = C[key]
        bsdf.inputs["Roughness"].default_value = rough
        bsdf.inputs["Metallic"].default_value = metal
        if emit_hex and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = hex_rgba(emit_hex)
            bsdf.inputs["Emission Strength"].default_value = emit_strength
    MATS[mkey] = m
    return m


def finalize(parts, prop_name):
    for o in parts:
        bpy.ops.object.select_all(action="DESELECT")
        o.select_set(True)
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts:
        o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    joined = bpy.context.active_object
    joined.name = prop_name
    return joined


def box(parts, loc, scale, mat, rot=(0, 0, 0), bevel=0.04):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bev = o.modifiers.new("Bevel", "BEVEL")
    bev.width = bevel
    bev.segments = 2
    bpy.ops.object.modifier_apply(modifier="Bevel")
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    parts.append(o)
    return o


def sph(parts, loc, scale, mat, rot=(0, 0, 0), seg=22, ring=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, radius=1.0, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    parts.append(o)
    return o


def cyl(parts, loc, r, depth, mat, rot=(0, 0, 0), verts=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    parts.append(o)
    return o


def cone(parts, loc, r1, r2, depth, mat, rot=(0, 0, 0), verts=20):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    parts.append(o)
    return o


def torus(parts, loc, mr, nr, mat, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(
        major_radius=mr, minor_radius=nr, major_segments=24, minor_segments=12, location=loc, rotation=rot
    )
    o = bpy.context.active_object
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(mat)
    parts.append(o)
    return o


def build_boulangerie():
    p = []
    m_stone = get_mat("stone", 0.8)
    m_trim = get_mat("stone_trim", 0.78)
    m_slate = get_mat("slate", 0.62)
    m_burg = get_mat("burgundy", 0.68)
    m_coral = get_mat("coral", 0.62)
    m_cream = get_mat("paper", 0.72)
    m_glow = get_mat("warm_glow", 0.25, emit_hex="#FFE184", emit_strength=1.4)
    m_gold = get_mat("gold", 0.35, 0.25, emit_hex="#F7C948", emit_strength=0.35)

    # Haussmann limestone facade + wood shopfront wainscot
    box(p, (0, 0, 0.85), (2.10, 1.45, 1.70), m_stone, bevel=0.05)
    box(p, (0, -0.02, 0.42), (2.16, 1.50, 0.84), m_burg, bevel=0.04)
    box(p, (0, 0, 0.88), (2.22, 1.56, 0.09), m_trim, bevel=0.02)
    # Mansard zinc roof + cornice + chimney
    cone(p, (0, 0, 2.02), 1.42, 0.96, 0.68, m_slate, rot=(0, 0, math.pi / 4), verts=4)
    box(p, (0, 0, 2.38), (1.30, 0.88, 0.08), m_slate, bevel=0.02)
    box(p, (0.52, 0.22, 2.58), (0.24, 0.24, 0.42), m_coral, bevel=0.03)
    # Glowing bakery windows & upper French windows
    box(p, (-0.52, -0.73, 0.46), (0.64, 0.08, 0.48), m_glow, bevel=0.02)
    box(p, (0.52, -0.73, 0.46), (0.64, 0.08, 0.48), m_glow, bevel=0.02)
    box(p, (0, -0.73, 0.38), (0.34, 0.08, 0.68), m_glow, bevel=0.02)
    for wx in (-0.58, 0.0, 0.58):
        box(p, (wx, -0.71, 1.28), (0.34, 0.08, 0.46), m_glow, bevel=0.02)
    # Striped Parisian Coral & Cream Awning
    for i in range(7):
        sx = -0.90 + i * 0.30
        m_str = m_coral if i % 2 == 0 else m_cream
        box(p, (sx, -0.88, 0.84), (0.30, 0.42, 0.09), m_str, rot=(0.35, 0, 0), bevel=0.02)
    # Sculpted Golden Croissant Sign on Roof!
    for a, r in ((-0.7, 0.10), (-0.35, 0.13), (0.0, 0.15), (0.35, 0.13), (0.7, 0.10)):
        cx = math.sin(a) * 0.28
        cz = 2.66 + math.cos(a) * 0.14
        sph(p, (cx, -0.35, cz), (r, r * 0.75, r * 0.85), m_gold)
    return finalize(p, "Prop_Boulangerie")


def build_haussmann():
    p = []
    m_stone = get_mat("stone", 0.8)
    m_slate = get_mat("slate_dark", 0.62)
    m_iron = get_mat("ink", 0.4, 0.3)
    m_glow = get_mat("warm_glow", 0.25, emit_hex="#FFE184", emit_strength=1.3)
    m_terra = get_mat("remi_orange", 0.72)

    box(p, (0, 0, 1.05), (1.65, 1.35, 2.10), m_stone, bevel=0.05)
    cone(p, (0, 0, 2.42), 1.15, 0.78, 0.68, m_slate, rot=(0, 0, math.pi / 4), verts=4)
    for cx in (-0.36, 0.36):
        cyl(p, (cx, 0.15, 2.86), 0.08, 0.28, m_terra)
    for wz in (0.62, 1.42):
        for wx in (-0.44, 0.44):
            box(p, (wx, -0.66, wz), (0.34, 0.08, 0.48), m_glow, bevel=0.02)
            box(p, (wx, -0.71, wz - 0.20), (0.42, 0.10, 0.08), m_iron, bevel=0.01)
    return finalize(p, "Prop_Haussmann")


def build_streetlamp():
    p = []
    m_iron = get_mat("ink", 0.35, 0.4)
    m_glow = get_mat("warm_glow", 0.18, emit_hex="#FFE380", emit_strength=2.2)
    m_gold = get_mat("gold", 0.35, 0.4)

    cyl(p, (0, 0, 0.14), 0.18, 0.28, m_iron, verts=8)
    cone(p, (0, 0, 0.38), 0.16, 0.09, 0.24, m_iron, verts=12)
    cyl(p, (0, 0, 1.15), 0.055, 1.35, m_iron, verts=14)
    torus(p, (0, 0, 1.78), 0.09, 0.028, m_gold)
    # Ornate hexagonal Parisian lantern head
    cone(p, (0, 0, 1.88), 0.09, 0.20, 0.16, m_iron, verts=6)
    cone(p, (0, 0, 2.08), 0.20, 0.23, 0.28, m_glow, verts=6)
    cone(p, (0, 0, 2.32), 0.25, 0.04, 0.22, m_iron, verts=6)
    sph(p, (0, 0, 2.45), (0.045, 0.045, 0.06), m_gold)
    return finalize(p, "Prop_Streetlamp")


def build_tree():
    p = []
    m_wood = get_mat("wood", 0.82)
    m_g1 = get_mat("green", 0.72)
    m_g2 = get_mat("green_light", 0.74)
    m_pink = get_mat("coral", 0.65)
    m_cream = get_mat("paper", 0.7)

    cone(p, (0, 0, 0.55), 0.24, 0.13, 1.10, m_wood, verts=14)
    cyl(p, (-0.16, 0, 0.98), 0.07, 0.45, m_wood, rot=(0, -0.45, 0))
    cyl(p, (0.16, 0.04, 1.02), 0.07, 0.45, m_wood, rot=(0.1, 0.45, 0))
    # Lush multi-puff watercolor tree canopy
    sph(p, (0, 0, 1.52), (0.68, 0.65, 0.58), m_g1)
    sph(p, (-0.42, -0.14, 1.32), (0.46, 0.44, 0.42), m_g2)
    sph(p, (0.42, 0.12, 1.35), (0.48, 0.45, 0.42), m_g2)
    sph(p, (0.04, -0.36, 1.34), (0.44, 0.40, 0.38), m_g1)
    sph(p, (-0.06, 0.36, 1.38), (0.44, 0.42, 0.40), m_g2)
    # Little chestnut candle blossoms!
    for bx, by, bz in ((-0.36, -0.42, 1.44), (0.38, -0.32, 1.48), (0.0, -0.56, 1.58), (0.24, 0.44, 1.56)):
        cone(p, (bx, by, bz), 0.055, 0.015, 0.14, m_cream)
        sph(p, (bx, by, bz - 0.04), (0.04, 0.04, 0.04), m_pink)
    return finalize(p, "Prop_Tree")


def build_story_portal():
    p = []
    m_gold = get_mat("gold", 0.32, 0.35, emit_hex="#F7C948", emit_strength=0.45)
    m_teal = get_mat("teal", 0.48)
    m_burg = get_mat("burgundy", 0.65)
    m_page = get_mat("paper", 0.65, emit_hex="#FAF6EE", emit_strength=0.35)
    m_glow = get_mat("warm_glow", 0.2, emit_hex="#FFE380", emit_strength=1.8)

    # Ornate pedestal + open 3D picture book + enchanted arch!
    cyl(p, (0, 0, 0.10), 0.55, 0.20, m_teal, verts=24)
    cyl(p, (0, 0, 0.24), 0.44, 0.10, m_gold, verts=24)
    cyl(p, (0, 0, 0.64), 0.12, 0.72, m_teal, verts=16)
    # Open book cover & curved cream pages tilted toward viewer
    box(p, (0, -0.04, 1.04), (0.86, 0.58, 0.07), m_burg, rot=(0.42, 0, 0), bevel=0.02)
    box(p, (-0.20, -0.05, 1.09), (0.38, 0.52, 0.07), m_page, rot=(0.42, -0.14, 0), bevel=0.02)
    box(p, (0.20, -0.05, 1.09), (0.38, 0.52, 0.07), m_page, rot=(0.42, 0.14, 0), bevel=0.02)
    # Glowing golden archway framing the lectern
    for sx in (-0.52, 0.52):
        cyl(p, (sx, 0.08, 0.92), 0.055, 1.55, m_gold, verts=14)
    torus(p, (0, 0.08, 1.68), 0.52, 0.055, m_gold, rot=(math.pi / 2, 0, 0))
    sph(p, (0, 0.08, 2.28), (0.15, 0.15, 0.15), m_glow)
    return finalize(p, "Prop_StoryPortal")


def build_star():
    """Plump rounded 5-pointed Super Mario Luma-style star with cute storybook eyes!"""
    m_gold = get_mat("gold", 0.28, 0.15, emit_hex="#F7C948", emit_strength=0.75)
    m_ink = get_mat("ink", 0.18)

    mesh = bpy.data.meshes.new("StarMeshData")
    bm = bmesh.new()
    outer_r = 0.46
    inner_r = 0.23
    ring_verts = []
    for i in range(10):
        ang = -math.pi / 2 + i * (math.pi / 5)
        r = outer_r if i % 2 == 0 else inner_r
        x = math.cos(ang) * r
        z = 0.48 + math.sin(ang) * r
        ring_verts.append(bm.verts.new((x, 0.0, z)))
    v_front = bm.verts.new((0.0, -0.17, 0.48))
    v_back = bm.verts.new((0.0, 0.17, 0.48))
    for i in range(10):
        v1 = ring_verts[i]
        v2 = ring_verts[(i + 1) % 10]
        bm.faces.new((v_front, v2, v1))
        bm.faces.new((v_back, v1, v2))
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()

    star_obj = bpy.data.objects.new("StarBody", mesh)
    bpy.context.collection.objects.link(star_obj)
    bpy.context.view_layer.objects.active = star_obj
    star_obj.select_set(True)
    sub = star_obj.modifiers.new("Subsurf", "SUBSURF")
    sub.levels = 2
    bpy.ops.object.modifier_apply(modifier="Subsurf")
    bpy.ops.object.shade_smooth()
    star_obj.data.materials.append(m_gold)

    parts = [star_obj]
    for sx in (-0.09, 0.09):
        sph(parts, (sx, -0.155, 0.50), (0.032, 0.022, 0.055), m_ink)
    return finalize(parts, "Prop_Star")


def build_bathtub():
    p = []
    m_tub = get_mat("paper", 0.35)
    m_gold = get_mat("gold", 0.3, 0.5)
    m_foam = get_mat("foam", 0.45, emit_hex="#E8F7FF", emit_strength=0.25)
    m_coral = get_mat("coral", 0.5)

    sph(p, (0, 0, 0.48), (1.05, 0.68, 0.44), m_tub)
    torus(p, (0, 0, 0.72), 0.88, 0.09, m_tub, scale=(1.15, 0.75, 0.8))
    for sx in (-0.65, 0.65):
        for sy in (-0.38, 0.38):
            sph(p, (sx, sy, 0.10), (0.11, 0.11, 0.10), m_gold)
    # Overflowing bubble bath foam + cute rubber ducky!
    for fx, fy, fz, fr in (
        (0, 0, 0.78, 0.42), (-0.48, -0.12, 0.80, 0.32), (0.46, 0.10, 0.82, 0.34),
        (-0.18, 0.24, 0.88, 0.28), (0.20, -0.22, 0.86, 0.26), (0.68, -0.18, 0.76, 0.22)
    ):
        sph(p, (fx, fy, fz), (fr * 1.2, fr, fr * 0.85), m_foam)
    sph(p, (-0.32, -0.18, 1.04), (0.15, 0.18, 0.13), m_gold)
    sph(p, (-0.32, -0.29, 1.18), (0.11, 0.11, 0.11), m_gold)
    cone(p, (-0.32, -0.41, 1.17), 0.045, 0.01, 0.09, m_coral, rot=(-math.pi / 2, 0, 0))
    return finalize(p, "Prop_Bathtub")


def build_picnic():
    p = []
    m_red = get_mat("coral", 0.85)
    m_cream = get_mat("paper", 0.85)
    m_wood = get_mat("wood", 0.78)
    m_green = get_mat("green", 0.7)

    # Checkered picnic blanket + wicker basket + giant strawberries
    for ix in range(-2, 2):
        for iy in range(-2, 2):
            mc = m_red if (ix + iy) % 2 == 0 else m_cream
            box(p, (ix * 0.48 + 0.24, iy * 0.48 + 0.24, 0.04), (0.48, 0.48, 0.08), mc, bevel=0.015)
    box(p, (-0.28, 0.18, 0.28), (0.58, 0.42, 0.38), m_wood, bevel=0.04)
    torus(p, (-0.28, 0.18, 0.50), 0.24, 0.035, m_wood, rot=(math.pi / 2, 0, 0))
    for sx, sy in ((0.35, -0.22), (0.52, 0.06), (0.18, -0.42)):
        cone(p, (sx, sy, 0.18), 0.12, 0.03, 0.22, m_red, rot=(math.pi, 0, 0))
        sph(p, (sx, sy, 0.29), (0.09, 0.09, 0.03), m_green)
    return finalize(p, "Prop_Picnic")


def build_bridge():
    p = []
    m_stone = get_mat("stone", 0.78)
    m_trim = get_mat("stone_trim", 0.75)
    m_iron = get_mat("ink", 0.4, 0.3)
    m_glow = get_mat("warm_glow", 0.2, emit_hex="#FFE380", emit_strength=1.8)

    # Arched Pont des Arts bridge deck + twin Parisian lamps
    for i in range(-4, 5):
        ang = i * 0.11
        bx = i * 0.28
        bz = 0.28 + math.cos(i * 0.32) * 0.26
        box(p, (bx, 0, bz), (0.32, 1.05, 0.14), m_stone, rot=(0, -ang * 0.5, 0), bevel=0.02)
        for sy in (-0.48, 0.48):
            box(p, (bx, sy, bz + 0.18), (0.30, 0.08, 0.22), m_trim, rot=(0, -ang * 0.5, 0), bevel=0.015)
    for sx in (-0.85, 0.85):
        for sy in (-0.48, 0.48):
            cyl(p, (sx, sy, 0.85), 0.035, 0.75, m_iron)
            sph(p, (sx, sy, 1.26), (0.11, 0.11, 0.11), m_glow)
    return finalize(p, "Prop_Bridge")


def build_cloud_island():
    p = []
    m_cloud = get_mat("paper", 0.65, emit_hex="#FAF6EE", emit_strength=0.18)
    m_coral = get_mat("coral", 0.45)
    m_gold = get_mat("gold", 0.4)
    m_wood = get_mat("wood", 0.78)

    for cx, cy, cz, rx, ry, rz in (
        (0, 0, 0.35, 0.95, 0.75, 0.42),
        (-0.65, -0.15, 0.32, 0.58, 0.52, 0.36),
        (0.68, 0.12, 0.34, 0.62, 0.54, 0.38),
        (0.12, 0.42, 0.44, 0.55, 0.48, 0.36),
    ):
        sph(p, (cx, cy, cz), (rx, ry, rz), m_cloud)
    # Parisian Montgolfière Hot-Air Balloon floating above cloud!
    sph(p, (0, 0, 1.85), (0.58, 0.58, 0.68), m_coral)
    torus(p, (0, 0, 1.85), 0.585, 0.045, m_gold)
    box(p, (0, 0, 0.96), (0.26, 0.26, 0.22), m_wood, bevel=0.02)
    return finalize(p, "Prop_CloudIsland")


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    build_boulangerie()
    build_haussmann()
    build_streetlamp()
    build_tree()
    build_story_portal()
    build_star()
    build_bathtub()
    build_picnic()
    build_bridge()
    build_cloud_island()

    out_path = os.path.join(OUT_DIR, "paris_landmarks.glb")
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_yup=True,
        export_apply=True,
    )
    print(f"[OK] Exported 10 Parisian 3D props -> {out_path}")


if __name__ == "__main__":
    main()
