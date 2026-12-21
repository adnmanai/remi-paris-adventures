"""
Blender 4.0+ -> glTF 2.0 Binary (.glb) High-Craft Cast Builder (Friends 2..7)
Les Petites Aventures de Rémi à Paris

Upgrades over v1:
  - Proper IEC sRGB -> Linear RGB color conversion for true picture-book vibrancy.
  - True Armature vertex-group skinning (zero detached bone-tail offset bugs!).
  - Full expressive character anatomy: eye catchlights, rosy cheeks, smiles,
    arms/wings, dorsal scales, nostrils, tailored knit scarves/berets/vests/collars,
    prominent giraffe spots & mane for Gigi, and smooth multi-sample NLA tracks:
      idle, happy_bounce

Usage:
  blender --background --python-exit-code 1 --python blender/build_cast_glbs.py
"""
import math
import os
import sys

try:
    import bpy
except ImportError:
    print("Run inside Blender: blender --background --python blender/build_cast_glbs.py")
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


P = {
    "paper": hex_rgba("#FAF6EE"),
    "ink": hex_rgba("#2E2925"),
    "coco_green": hex_rgba("#5B9A68"),
    "coco_dark": hex_rgba("#3E764B"),
    "coco_belly": hex_rgba("#DCE8B8"),
    "mustard": hex_rgba("#F7C948"),
    "hippo_lilac": hex_rgba("#9B86B8"),
    "hippo_belly": hex_rgba("#CABCE0"),
    "beret": hex_rgba("#6C849A"),
    "bao_vest": hex_rgba("#7BA08C"),
    "bao_trim": hex_rgba("#5D826E"),
    "gaston_grey": hex_rgba("#8A9BA8"),
    "gaston_wing": hex_rgba("#6B7D8C"),
    "coral": hex_rgba("#E6534B"),
    "gigi_spot": hex_rgba("#8C6239"),
    "gigi_cream": hex_rgba("#FBE5A2"),
    "blush": hex_rgba("#EE7B73"),
}


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(name, rgba, rough=0.68):
    m = bpy.data.materials.new(name=name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = rough
    return m


def add_p(parts, bone, obj):
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.shade_smooth()
    parts.append((obj, bone))
    return obj


def sphere(parts, bone, name, loc, scale, material, rot=(0, 0, 0), seg=26, ring=18):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, radius=1.0, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return add_p(parts, bone, o)


def cone(parts, bone, name, loc, r1, r2, depth, material, rot=(0, 0, 0), verts=20):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return add_p(parts, bone, o)


def cyl(parts, bone, name, loc, r, depth, material, rot=(0, 0, 0), verts=20):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return add_p(parts, bone, o)


def torus(parts, bone, name, loc, mr, nr, material, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(
        major_radius=mr, minor_radius=nr, major_segments=26, minor_segments=12, location=loc, rotation=rot
    )
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    o.data.materials.append(material)
    return add_p(parts, bone, o)


def make_rig_and_export(filename, head_z, build_parts_fn):
    reset()
    bpy.ops.object.armature_add(enter_editmode=True, location=(0, 0, 0))
    arm = bpy.context.active_object
    arm.name = "HeroRig"
    root = arm.data.edit_bones[0]
    root.name = "Root"
    root.head = (0, 0, 0)
    root.tail = (0, 0, 0.35)

    body = arm.data.edit_bones.new("Body")
    body.head = (0, 0, 0.35)
    body.tail = (0, 0, head_z)
    body.parent = root

    head = arm.data.edit_bones.new("Head")
    head.head = (0, 0, head_z)
    head.tail = (0, 0, head_z + 0.55)
    head.parent = body
    bpy.ops.object.mode_set(mode="OBJECT")

    parts = []
    build_parts_fn(parts)

    for obj, bone_name in parts:
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        vg = obj.vertex_groups.new(name=bone_name)
        vg.add([v.index for v in obj.data.vertices], 1.0, "REPLACE")

    bpy.ops.object.select_all(action="DESELECT")
    for obj, _ in parts:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = parts[0][0]
    bpy.ops.object.join()
    joined = bpy.context.active_object
    joined.name = "CompanionMesh"
    joined.parent = arm
    mod = joined.modifiers.new(name="Armature", type="ARMATURE")
    mod.object = arm

    # Bake 2 smooth NLA tracks: idle and happy_bounce
    arm.animation_data_create()
    pb = arm.pose.bones
    for b in pb:
        b.rotation_mode = "XYZ"

    def bake(name, end_f, fn):
        act = bpy.data.actions.new(name=name)
        arm.animation_data.action = act
        frames = list(range(1, end_f, 2)) + [end_f]
        for f in frames:
            bpy.context.scene.frame_set(f)
            for bn in ("Body", "Head"):
                pb[bn].location = (0, 0, 0)
                pb[bn].rotation_euler = (0, 0, 0)
            fn(f, end_f)
            for bn in ("Body", "Head"):
                pb[bn].keyframe_insert(data_path="location", frame=f)
                pb[bn].keyframe_insert(data_path="rotation_euler", frame=f)
        tr = arm.animation_data.nla_tracks.new()
        tr.name = name
        tr.strips.new(name, 1, act)
        arm.animation_data.action = None

    def anim_idle(f, end_f):
        ph = (f - 1) / max(1, end_f - 1) * math.tau
        s = math.sin(ph)
        c = math.cos(ph)
        pb["Body"].location = (0, 0, 0.024 * s)
        pb["Body"].rotation_euler = (0, 0.025 * c, 0.045 * s)
        pb["Head"].rotation_euler = (0.04 * s, 0.03 * c, 0.06 * s)

    def anim_happy(f, end_f):
        ph = (f - 1) / max(1, end_f - 1) * math.tau
        s = math.sin(ph)
        b = abs(s)
        pb["Body"].location = (0, 0, b * 0.20)
        pb["Body"].rotation_euler = (0, 0.06 * s, 0.14 * s)
        pb["Head"].rotation_euler = (-0.11 * b, 0, 0.16 * s)

    bake("idle", 37, anim_idle)
    bake("happy_bounce", 23, anim_happy)

    out_path = os.path.join(OUT_DIR, filename)
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_yup=True,
        export_apply=True,
        export_nla_strips=True,
    )
    print(f"[OK] Exported {out_path}")


def build_coco(parts):
    m_skin = mat("CocoSkin", P["coco_green"], 0.65)
    m_dark = mat("CocoScales", P["coco_dark"], 0.68)
    m_belly = mat("CocoBelly", P["coco_belly"], 0.72)
    m_scarf = mat("CocoScarf", P["mustard"], 0.80)
    m_ink = mat("Ink", P["ink"], 0.22)
    m_shine = mat("Shine", P["paper"], 0.08)
    m_blush = mat("Blush", P["blush"], 0.75)

    sphere(parts, "Body", "Body", (0, 0.02, 0.56), (0.40, 0.35, 0.44), m_skin)
    sphere(parts, "Body", "Belly", (0, -0.22, 0.55), (0.28, 0.17, 0.34), m_belly)
    # Knit mustard scarf (#F7C948) with hanging center tails
    torus(parts, "Body", "ScarfRing", (0, -0.02, 0.94), 0.28, 0.085, m_scarf, scale=(1.08, 0.98, 0.9))
    sphere(parts, "Body", "ScarfKnot", (0, -0.30, 0.88), (0.09, 0.07, 0.08), m_scarf)
    sphere(parts, "Body", "ScarfTailL", (-0.06, -0.32, 0.72), (0.07, 0.045, 0.16), m_scarf, rot=(0, 0.12, 0))
    sphere(parts, "Body", "ScarfTailR", (0.06, -0.32, 0.74), (0.07, 0.045, 0.14), m_scarf, rot=(0, -0.12, 0))
    # Cute arms & chubby feet resting on Z=0
    for sx in (-1, 1):
        sphere(parts, "Body", f"Arm_{sx}", (sx * 0.41, -0.06, 0.66), (0.11, 0.12, 0.20), m_skin, rot=(0, -sx * 0.35, 0))
        cyl(parts, "Body", f"Leg_{sx}", (sx * 0.20, 0.0, 0.16), 0.11, 0.24, m_skin)
        sphere(parts, "Body", f"Foot_{sx}", (sx * 0.20, -0.06, 0.07), (0.13, 0.17, 0.075), m_skin)
    # Crocodile tail & soft dorsal crest scales
    cone(parts, "Body", "Tail", (0, 0.56, 0.32), 0.22, 0.04, 0.62, m_skin, rot=(-1.25, 0, 0))
    for i, (ty, tz) in enumerate(((0.35, 0.74), (0.37, 0.56), (0.44, 0.40), (0.60, 0.30))):
        sphere(parts, "Body", f"Scale_{i}", (0, ty, tz), (0.05, 0.07, 0.06), m_dark)

    # Expressive Crocodile Head + Rounded Snout + Nostrils + Big Smile
    sphere(parts, "Head", "Head", (0, 0.0, 1.22), (0.34, 0.31, 0.27), m_skin)
    sphere(parts, "Head", "Snout", (0, -0.30, 1.15), (0.24, 0.28, 0.15), m_skin)
    sphere(parts, "Head", "JawLower", (0, -0.26, 1.06), (0.20, 0.23, 0.09), m_belly)
    torus(parts, "Head", "Smile", (0, -0.44, 1.12), 0.12, 0.016, m_ink, rot=(math.pi / 2 + 0.18, 0, 0))
    for sx in (-1, 1):
        sphere(parts, "Head", f"NostrilBump_{sx}", (sx * 0.09, -0.50, 1.23), (0.045, 0.045, 0.04), m_dark)
        sphere(parts, "Head", f"EyeBump_{sx}", (sx * 0.15, -0.14, 1.42), (0.10, 0.09, 0.10), m_skin)
        sphere(parts, "Head", f"Eye_{sx}", (sx * 0.15, -0.21, 1.43), (0.058, 0.042, 0.062), m_ink)
        sphere(parts, "Head", f"Catch_{sx}", (sx * 0.135, -0.245, 1.455), (0.02, 0.014, 0.02), m_shine)
        sphere(parts, "Head", f"Blush_{sx}", (sx * 0.23, -0.26, 1.19), (0.055, 0.03, 0.04), m_blush)


def build_hippo(parts):
    m_skin = mat("HippoSkin", P["hippo_lilac"], 0.66)
    m_belly = mat("HippoBelly", P["hippo_belly"], 0.72)
    m_beret = mat("HippoBeret", P["beret"], 0.80)
    m_ink = mat("Ink", P["ink"], 0.22)
    m_shine = mat("Shine", P["paper"], 0.08)
    m_blush = mat("Blush", P["blush"], 0.75)

    sphere(parts, "Body", "Body", (0, 0.0, 0.60), (0.50, 0.45, 0.48), m_skin)
    sphere(parts, "Body", "Belly", (0, -0.28, 0.58), (0.35, 0.22, 0.36), m_belly)
    sphere(parts, "Body", "LittleTail", (0, 0.46, 0.42), (0.06, 0.09, 0.06), m_skin)
    for sx in (-1, 1):
        sphere(parts, "Body", f"Arm_{sx}", (sx * 0.50, -0.06, 0.68), (0.13, 0.13, 0.21), m_skin, rot=(0, -sx * 0.32, 0))
        cyl(parts, "Body", f"Leg_{sx}", (sx * 0.24, 0.0, 0.15), 0.135, 0.24, m_skin)
        sphere(parts, "Body", f"Foot_{sx}", (sx * 0.24, -0.05, 0.075), (0.15, 0.18, 0.08), m_skin)

    # Plump Hippo Head + Wide Soft Muzzle + Centered Parisian Beret (#6C849A)
    sphere(parts, "Head", "Head", (0, 0.0, 1.26), (0.41, 0.38, 0.34), m_skin)
    sphere(parts, "Head", "Muzzle", (0, -0.28, 1.17), (0.33, 0.23, 0.20), m_belly)
    torus(parts, "Head", "Smile", (0, -0.46, 1.12), 0.09, 0.015, m_ink, rot=(math.pi / 2 + 0.2, 0, 0))
    # Parisian Beret + little top stem ("cabillou")
    sphere(parts, "Head", "BeretCrown", (0, 0.01, 1.59), (0.33, 0.31, 0.10), m_beret)
    cyl(parts, "Head", "BeretBand", (0, 0.01, 1.53), 0.25, 0.05, m_beret)
    cyl(parts, "Head", "BeretStem", (0, 0.01, 1.70), 0.018, 0.06, m_beret)
    for sx in (-1, 1):
        sphere(parts, "Head", f"Ear_{sx}", (sx * 0.31, 0.04, 1.52), (0.085, 0.06, 0.095), m_skin)
        sphere(parts, "Head", f"EarIn_{sx}", (sx * 0.31, 0.01, 1.52), (0.048, 0.03, 0.055), m_belly)
        sphere(parts, "Head", f"Nostril_{sx}", (sx * 0.11, -0.48, 1.23), (0.035, 0.025, 0.035), m_ink)
        sphere(parts, "Head", f"Eye_{sx}", (sx * 0.16, -0.32, 1.35), (0.056, 0.04, 0.06), m_ink)
        sphere(parts, "Head", f"Catch_{sx}", (sx * 0.145, -0.355, 1.375), (0.019, 0.014, 0.019), m_shine)
        sphere(parts, "Head", f"Blush_{sx}", (sx * 0.26, -0.36, 1.19), (0.06, 0.03, 0.045), m_blush)


def build_bao(parts):
    m_white = mat("BaoWhite", P["paper"], 0.72)
    m_ink = mat("BaoBlack", P["ink"], 0.45)
    m_vest = mat("BaoVest", P["bao_vest"], 0.76)
    m_trim = mat("BaoVestTrim", P["bao_trim"], 0.74)
    m_shine = mat("Shine", P["paper"], 0.08)
    m_blush = mat("Blush", P["blush"], 0.75)

    # Chubby cream panda body + tailored sage-green vest (#7BA08C) with clean lapels
    sphere(parts, "Body", "Body", (0, 0.0, 0.58), (0.43, 0.39, 0.44), m_white)
    sphere(parts, "Body", "VestBack", (0, 0.07, 0.62), (0.445, 0.36, 0.39), m_vest)
    torus(parts, "Body", "VestCollar", (0, 0.03, 0.89), 0.26, 0.045, m_trim)
    sphere(parts, "Body", "PandaTail", (0, 0.43, 0.38), (0.085, 0.085, 0.085), m_white)
    for sx in (-1, 1):
        sphere(parts, "Body", f"VestSide_{sx}", (sx * 0.27, -0.10, 0.63), (0.185, 0.24, 0.33), m_vest, rot=(0, 0, -sx * 0.18))
        sphere(parts, "Body", f"Arm_{sx}", (sx * 0.45, -0.05, 0.66), (0.125, 0.125, 0.22), m_ink, rot=(0, -sx * 0.32, 0))
        cyl(parts, "Body", f"Leg_{sx}", (sx * 0.20, 0.0, 0.15), 0.13, 0.22, m_ink)
        sphere(parts, "Body", f"Foot_{sx}", (sx * 0.20, -0.05, 0.075), (0.14, 0.17, 0.075), m_ink)

    # Round Panda Head + Eye Patches + Catchlights + Cute Smile
    sphere(parts, "Head", "Head", (0, 0.0, 1.22), (0.41, 0.37, 0.35), m_white)
    sphere(parts, "Head", "Muzzle", (0, -0.30, 1.14), (0.17, 0.14, 0.12), m_white)
    sphere(parts, "Head", "Nose", (0, -0.43, 1.17), (0.062, 0.046, 0.046), m_ink)
    torus(parts, "Head", "Smile", (0, -0.39, 1.10), 0.065, 0.014, m_ink, rot=(math.pi / 2 + 0.22, 0, 0))
    for sx in (-1, 1):
        sphere(parts, "Head", f"Ear_{sx}", (sx * 0.30, 0.02, 1.53), (0.13, 0.09, 0.13), m_ink)
        sphere(parts, "Head", f"Patch_{sx}", (sx * 0.165, -0.31, 1.26), (0.115, 0.055, 0.10), m_ink, rot=(0, sx * 0.28, 0))
        sphere(parts, "Head", f"Eye_{sx}", (sx * 0.155, -0.362, 1.27), (0.042, 0.025, 0.045), m_ink)
        sphere(parts, "Head", f"Catch_{sx}", (sx * 0.142, -0.382, 1.29), (0.022, 0.014, 0.022), m_shine)
        sphere(parts, "Head", f"Blush_{sx}", (sx * 0.25, -0.31, 1.15), (0.06, 0.03, 0.042), m_blush)


def build_gaston(parts):
    m_grey = mat("GastonGrey", P["gaston_grey"], 0.65)
    m_wing = mat("GastonWing", P["gaston_wing"], 0.68)
    m_cream = mat("Cream", P["paper"], 0.72)
    m_coral = mat("GastonCollar", P["coral"], 0.78)
    m_ink = mat("Ink", P["ink"], 0.22)
    m_beak = mat("Beak", P["mustard"], 0.45)

    # Plump Parisian Pigeon Body + Folded Wings + Fan Tail + Red Wool Collar (#E6534B)
    sphere(parts, "Body", "Body", (0, 0.02, 0.50), (0.35, 0.41, 0.34), m_grey)
    sphere(parts, "Body", "Breast", (0, -0.14, 0.54), (0.28, 0.28, 0.26), m_cream)
    torus(parts, "Body", "WoolCollar", (0, -0.05, 0.79), 0.21, 0.065, m_coral)
    cone(parts, "Body", "TailFan", (0, 0.48, 0.44), 0.19, 0.05, 0.36, m_wing, rot=(1.35, 0, 0))
    for sx in (-1, 1):
        sphere(parts, "Body", f"Wing_{sx}", (sx * 0.33, 0.04, 0.52), (0.09, 0.28, 0.20), m_wing, rot=(0.15, 0, -sx * 0.15))
        cyl(parts, "Body", f"Leg_{sx}", (sx * 0.11, -0.02, 0.12), 0.032, 0.22, m_coral)
        sphere(parts, "Body", f"Foot_{sx}", (sx * 0.11, -0.07, 0.03), (0.065, 0.11, 0.03), m_coral)

    sphere(parts, "Head", "Head", (0, -0.05, 1.01), (0.24, 0.24, 0.25), m_grey)
    cone(parts, "Head", "Beak", (0, -0.31, 0.99), 0.062, 0.012, 0.16, m_beak, rot=(-math.pi / 2, 0, 0))
    sphere(parts, "Head", "Cere", (0, -0.25, 1.03), (0.045, 0.035, 0.03), m_cream)
    for sx in (-1, 1):
        sphere(parts, "Head", f"EyeRing_{sx}", (sx * 0.14, -0.19, 1.05), (0.055, 0.035, 0.055), m_cream)
        sphere(parts, "Head", f"Eye_{sx}", (sx * 0.15, -0.21, 1.05), (0.038, 0.028, 0.038), m_ink)


def build_pipo(parts):
    m_ink = mat("PipoBlack", P["ink"], 0.38)
    m_white = mat("PipoWhite", P["paper"], 0.70)
    m_beak = mat("Beak", P["mustard"], 0.42)

    # Sleek Mischievous Parisian Magpie (#2E2925 & #FAF6EE)
    sphere(parts, "Body", "Body", (0, 0.02, 0.48), (0.28, 0.35, 0.30), m_ink)
    sphere(parts, "Body", "WhiteBelly", (0, -0.11, 0.45), (0.22, 0.23, 0.23), m_white)
    cone(parts, "Body", "LongTail", (0, 0.54, 0.52), 0.11, 0.025, 0.62, m_ink, rot=(1.18, 0, 0))
    for sx in (-1, 1):
        sphere(parts, "Body", f"WingWhite_{sx}", (sx * 0.26, 0.02, 0.52), (0.085, 0.23, 0.16), m_white, rot=(0.15, 0, -sx * 0.12))
        sphere(parts, "Body", f"WingTip_{sx}", (sx * 0.27, 0.14, 0.47), (0.065, 0.15, 0.11), m_ink, rot=(0.2, 0, -sx * 0.1))
        cyl(parts, "Body", f"Leg_{sx}", (sx * 0.095, -0.02, 0.11), 0.028, 0.20, m_ink)
        sphere(parts, "Body", f"Foot_{sx}", (sx * 0.095, -0.065, 0.028), (0.055, 0.10, 0.026), m_ink)

    sphere(parts, "Head", "Head", (0, -0.06, 0.92), (0.22, 0.23, 0.22), m_ink)
    cone(parts, "Head", "HeadCrest", (0, 0.08, 1.12), 0.06, 0.01, 0.14, m_ink, rot=(0.55, 0, 0))
    cone(parts, "Head", "Beak", (0, -0.31, 0.90), 0.058, 0.01, 0.18, m_beak, rot=(-math.pi / 2, 0, 0))
    for sx in (-1, 1):
        sphere(parts, "Head", f"EyeWhite_{sx}", (sx * 0.13, -0.19, 0.96), (0.052, 0.036, 0.052), m_white)
        sphere(parts, "Head", f"Pupil_{sx}", (sx * 0.14, -0.215, 0.96), (0.032, 0.024, 0.032), m_ink)
        sphere(parts, "Head", f"Catch_{sx}", (sx * 0.132, -0.232, 0.975), (0.012, 0.01, 0.012), m_white)


def build_gigi(parts):
    m_coat = mat("GigiYellow", P["mustard"], 0.66)
    m_cream = mat("GigiCream", P["gigi_cream"], 0.72)
    m_spot = mat("GigiSpot", P["gigi_spot"], 0.70)
    m_bow = mat("GigiBow", P["coral"], 0.52)
    m_ink = mat("Ink", P["ink"], 0.22)
    m_shine = mat("Shine", P["paper"], 0.08)
    m_blush = mat("Blush", P["blush"], 0.75)

    # Gentle Parisian Giraffe (#F7C948 coat, #8C6239 warm brown spots, #E6534B coral bow tie)
    sphere(parts, "Body", "Body", (0, 0.02, 0.64), (0.36, 0.40, 0.38), m_coat)
    sphere(parts, "Body", "Belly", (0, -0.21, 0.62), (0.24, 0.16, 0.29), m_cream)
    # Graceful tapered giraffe neck + brown dorsal mane tufts
    cone(parts, "Body", "Neck", (0, -0.04, 1.32), 0.165, 0.125, 0.92, m_coat)
    for mz in (1.05, 1.22, 1.39, 1.56):
        sphere(parts, "Body", f"Mane_{mz}", (0, 0.11, mz), (0.035, 0.065, 0.065), m_spot)
    # Centered Coral-Red Bow Tie (#E6534B)
    sphere(parts, "Body", "BowC", (0, -0.21, 0.98), (0.058, 0.05, 0.058), m_bow)
    for sx in (-1, 1):
        cone(parts, "Body", f"BowWing_{sx}", (sx * 0.115, -0.20, 0.98), 0.088, 0.025, 0.15, m_bow, rot=(0, -sx * math.pi / 2, 0))
        sphere(parts, "Body", f"Arm_{sx}", (sx * 0.35, -0.06, 0.68), (0.09, 0.095, 0.20), m_coat, rot=(0, -sx * 0.26, 0))
        sphere(parts, "Body", f"ArmHoof_{sx}", (sx * 0.40, -0.06, 0.49), (0.075, 0.08, 0.06), m_spot)
        cyl(parts, "Body", f"Leg_{sx}", (sx * 0.17, 0.0, 0.22), 0.082, 0.36, m_coat)
        cyl(parts, "Body", f"Hoof_{sx}", (sx * 0.17, -0.01, 0.045), 0.088, 0.09, m_spot)

    # Prominent Symmetric Brown Giraffe Spots on Body & Neck!
    spot_specs = [
        (0.24, -0.14, 0.74, 0.085),
        (0.30, 0.08, 0.62, 0.095),
        (0.20, 0.28, 0.72, 0.085),
        (0.11, -0.10, 1.18, 0.068),
        (0.10, 0.02, 1.42, 0.065),
        (0.09, -0.09, 1.60, 0.058),
    ]
    for i, (px, py, pz, pr) in enumerate(spot_specs):
        for sx in (-1, 1):
            sphere(parts, "Body", f"Spot_{i}_{sx}", (sx * px, py, pz), (pr, pr, pr * 1.1), m_spot)
    # Cute tasseled giraffe tail
    cyl(parts, "Body", "TailCord", (0, 0.42, 0.50), 0.028, 0.28, m_coat, rot=(0.55, 0, 0))
    sphere(parts, "Body", "TailTuft", (0, 0.50, 0.37), (0.055, 0.055, 0.08), m_spot)

    # Sweet Giraffe Head + Cream Muzzle + Ossicones + Leafy Ears
    sphere(parts, "Head", "Head", (0, -0.07, 1.88), (0.26, 0.29, 0.24), m_coat)
    sphere(parts, "Head", "Muzzle", (0, -0.29, 1.80), (0.18, 0.17, 0.14), m_cream)
    torus(parts, "Head", "Smile", (0, -0.41, 1.75), 0.07, 0.013, m_ink, rot=(math.pi / 2 + 0.2, 0, 0))
    for sx in (-1, 1):
        cyl(parts, "Head", f"Horn_{sx}", (sx * 0.095, -0.03, 2.15), 0.028, 0.18, m_coat)
        sphere(parts, "Head", f"HornTip_{sx}", (sx * 0.095, -0.03, 2.25), (0.055, 0.055, 0.055), m_spot)
        sphere(parts, "Head", f"Ear_{sx}", (sx * 0.28, -0.02, 1.94), (0.11, 0.045, 0.065), m_coat, rot=(0, -sx * 0.35, 0))
        sphere(parts, "Head", f"Nostril_{sx}", (sx * 0.07, -0.44, 1.83), (0.024, 0.02, 0.024), m_spot)
        sphere(parts, "Head", f"Eye_{sx}", (sx * 0.15, -0.28, 1.92), (0.048, 0.036, 0.052), m_ink)
        sphere(parts, "Head", f"Catch_{sx}", (sx * 0.138, -0.312, 1.942), (0.017, 0.012, 0.017), m_shine)
        sphere(parts, "Head", f"Blush_{sx}", (sx * 0.20, -0.29, 1.82), (0.05, 0.025, 0.038), m_blush)


if __name__ == "__main__":
    make_rig_and_export("coco_croc.glb", 1.00, build_coco)
    make_rig_and_export("hippo_bop.glb", 1.02, build_hippo)
    make_rig_and_export("bao_panda.glb", 0.98, build_bao)
    make_rig_and_export("gaston_pigeon.glb", 0.84, build_gaston)
    make_rig_and_export("pipo_magpie.glb", 0.76, build_pipo)
    make_rig_and_export("gigi_giraffe.glb", 1.72, build_gigi)
    print("All 6 high-craft companion hero GLBs exported cleanly!")
