"""
Blender 4.0+ -> glTF 2.0 Binary (.glb) High-Craft Character Builder: Rémi
Les Petites Aventures de Rémi à Paris

Upgrades over v1:
  - Proper IEC sRGB -> Linear RGB conversion so locked hex colors (#D96B27,
    #6E352C, #3B7A8C, #FAF6EE, #2E2925) export accurately to glTF/Three.js.
  - True Armature vertex-group skinning (zero detached bone-tail offset bugs!).
  - Full picture-book character anatomy: sculpted rounded fox ears with cream
    inner tufts, bright eyes with dual catchlights, rosy cheeks, curved smile,
    tailored symmetric Parisian burgundy coat with collar, lapels, coattail
    split & brass buttons, centered teal bow tie, articulated arms with cream
    cuffs & cocoa paws, connected legs & boots, and lush multi-segment fluffy
    white-tipped tail visible cleanly from third-person chase camera.
  - Smooth 24-keyframe organic NLA animation loops:
      idle, walk, tail_wag_bounce, sniff

Usage:
  blender --background --python-exit-code 1 --python blender/build_remi_assets.py
"""
import math
import os
import sys

try:
    import bpy
except ImportError:
    print("Run inside Blender: blender --background --python blender/build_remi_assets.py")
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


PALETTE = {
    "remi_fur": hex_rgba("#D96B27"),
    "remi_fur_dark": hex_rgba("#B85218"),
    "remi_coat": hex_rgba("#6E352C"),
    "remi_coat_trim": hex_rgba("#874439"),
    "remi_bowtie": hex_rgba("#3B7A8C"),
    "paper_cream": hex_rgba("#FAF6EE"),
    "ink_cocoa": hex_rgba("#2E2925"),
    "gold": hex_rgba("#F7C948"),
    "coco_green": hex_rgba("#5B9A68"),
    "hippo_lilac": hex_rgba("#9B86B8"),
    "gaston_coral": hex_rgba("#E6534B"),
    "blush": hex_rgba("#EE7B73"),
}


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_mat(name, rgba, roughness=0.68, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
    return mat


def add_part(parts_list, bone_name, obj):
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    bpy.ops.object.shade_smooth()
    parts_list.append((obj, bone_name))
    return obj


def part_sphere(parts, bone, name, loc, scale, mat, rot=(0, 0, 0), seg=28, ring=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, radius=1.0, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    return add_part(parts, bone, obj)


def part_cone(parts, bone, name, loc, r1, r2, depth, mat, rot=(0, 0, 0), verts=24):
    bpy.ops.mesh.primitive_cone_add(
        vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot
    )
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    return add_part(parts, bone, obj)


def part_cyl(parts, bone, name, loc, r, depth, mat, rot=(0, 0, 0), verts=22):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    obj.data.materials.append(mat)
    return add_part(parts, bone, obj)


def part_torus(parts, bone, name, loc, major_r, minor_r, mat, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(
        major_radius=major_r, minor_radius=minor_r, major_segments=28, minor_segments=14, location=loc, rotation=rot
    )
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(mat)
    return add_part(parts, bone, obj)


def skin_parts_to_armature(parts, arm_obj, mesh_name="CharacterMesh"):
    """
    Assigns 100% rigid-clean vertex weights per part to its target bone and joins
    into a single seamless skinned mesh bound via Armature modifier.
    """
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
    joined.name = mesh_name
    joined.parent = arm_obj
    mod = joined.modifiers.new(name="Armature", type="ARMATURE")
    mod.object = arm_obj
    return joined


def build_remi_fox():
    reset_scene()
    m_fur = make_mat("RemiFur", PALETTE["remi_fur"], 0.64)
    m_coat = make_mat("RemiCoat", PALETTE["remi_coat"], 0.74)
    m_coat_trim = make_mat("RemiCoatTrim", PALETTE["remi_coat_trim"], 0.70)
    m_tie = make_mat("RemiBowTie", PALETTE["remi_bowtie"], 0.48)
    m_cream = make_mat("RemiCream", PALETTE["paper_cream"], 0.72)
    m_ink = make_mat("RemiInk", PALETTE["ink_cocoa"], 0.22)
    m_shine = make_mat("EyeShine", PALETTE["paper_cream"], 0.08)
    m_gold = make_mat("CoatGold", PALETTE["gold"], 0.32, metallic=0.35)
    m_blush = make_mat("RemiBlush", PALETTE["blush"], 0.75)

    # Build clean hierarchical Armature
    bpy.ops.object.armature_add(enter_editmode=True, location=(0, 0, 0))
    arm_obj = bpy.context.active_object
    arm_obj.name = "RemiRig"
    arm_data = arm_obj.data
    root = arm_data.edit_bones[0]
    root.name = "Root"
    root.head = (0, 0, 0)
    root.tail = (0, 0, 0.35)

    def add_bone(name, head, tail, parent):
        b = arm_data.edit_bones.new(name)
        b.head = head
        b.tail = tail
        b.parent = parent
        return b

    b_body = add_bone("Body", (0, 0, 0.36), (0, 0, 1.02), root)
    add_bone("Head", (0, 0, 1.02), (0, 0, 1.65), b_body)
    add_bone("Tail", (0, 0.24, 0.48), (0, 0.92, 0.86), b_body)
    add_bone("ArmL", (-0.30, -0.02, 0.92), (-0.46, -0.06, 0.50), b_body)
    add_bone("ArmR", (0.30, -0.02, 0.92), (0.46, -0.06, 0.50), b_body)
    add_bone("LegL", (-0.16, 0, 0.42), (-0.16, 0, 0.02), root)
    add_bone("LegR", (0.16, 0, 0.42), (0.16, 0, 0.02), root)
    bpy.ops.object.mode_set(mode="OBJECT")

    parts = []

    # --- Torso & Tailored Parisian Burgundy Coat ---
    part_sphere(parts, "Body", "CoatTorso", (0, 0.01, 0.68), (0.36, 0.31, 0.38), m_coat)
    # Coat flared skirt / peplum hem (looks great from behind in 3rd-person camera!)
    part_cone(parts, "Body", "CoatSkirt", (0, 0.02, 0.47), 0.39, 0.29, 0.30, m_coat)
    # Collar ring (visible from back & front)
    part_torus(parts, "Body", "CoatCollar", (0, 0.0, 0.99), 0.24, 0.055, m_coat_trim, scale=(1.05, 0.95, 0.85))
    # Cream waistcoat / chest plastron
    part_sphere(parts, "Body", "CreamPlastron", (0, -0.22, 0.71), (0.21, 0.13, 0.28), m_cream)
    # Symmetric lapels & brass buttons (front + back coat-tail buttons!)
    for sx in (-1, 1):
        part_sphere(parts, "Body", f"Lapel_{sx}", (sx * 0.16, -0.25, 0.80), (0.07, 0.05, 0.18), m_coat_trim, rot=(0, sx * 0.26, 0))
        part_sphere(parts, "Body", f"BackButton_{sx}", (sx * 0.08, 0.31, 0.56), (0.032, 0.024, 0.032), m_gold)
    for bz in (0.68, 0.56):
        part_sphere(parts, "Body", f"FrontButton_{bz}", (0, -0.33, bz), (0.032, 0.025, 0.032), m_gold)

    # Centered Teal Bow Tie (#3B7A8C)
    part_sphere(parts, "Body", "BowCenter", (0, -0.30, 0.97), (0.055, 0.048, 0.055), m_tie)
    for sx in (-1, 1):
        part_cone(
            parts, "Body", f"BowWing_{sx}",
            (sx * 0.11, -0.29, 0.97), 0.085, 0.025, 0.15, m_tie,
            rot=(0, -sx * math.pi / 2, 0)
        )

    # --- Articulated Arms with Burgundy Sleeves, Cream Cuffs & Cocoa Paws ---
    for sx, bname in ((-1, "ArmL"), (1, "ArmR")):
        part_sphere(parts, bname, f"Sleeve_{bname}", (sx * 0.37, -0.03, 0.74), (0.11, 0.11, 0.21), m_coat, rot=(0, -sx * 0.28, 0))
        part_torus(parts, bname, f"Cuff_{bname}", (sx * 0.43, -0.05, 0.57), 0.078, 0.026, m_cream, rot=(0, -sx * 0.28, 0))
        part_sphere(parts, bname, f"Paw_{bname}", (sx * 0.45, -0.06, 0.50), (0.085, 0.09, 0.085), m_ink)

    # --- Connected Legs & Parisian Little Boots (reaching Z=0.0 cleanly!) ---
    for sx, bname in ((-1, "LegL"), (1, "LegR")):
        # Upper orange fox thigh overlapping into coat hem at Z=0.42 (zero gap!)
        part_cyl(parts, bname, f"Thigh_{bname}", (sx * 0.16, 0.0, 0.30), 0.095, 0.26, m_fur)
        # Cocoa boot shaft & rounded toe resting right on Z=0
        part_cyl(parts, bname, f"BootShaft_{bname}", (sx * 0.16, 0.0, 0.13), 0.098, 0.18, m_ink)
        part_sphere(parts, bname, f"BootToe_{bname}", (sx * 0.16, -0.045, 0.065), (0.108, 0.145, 0.072), m_ink)

    # --- Expressive Storybook Fox Head ---
    part_sphere(parts, "Head", "HeadMain", (0, -0.01, 1.32), (0.42, 0.37, 0.35), m_fur)
    # Fluffy fox cheek ruffs (symmetric, iconic silhouette from front & back!)
    for sx in (-1, 1):
        part_sphere(parts, "Head", f"CheekRuff_{sx}", (sx * 0.28, -0.14, 1.23), (0.20, 0.17, 0.15), m_cream, rot=(0, 0, -sx * 0.2))
        part_sphere(parts, "Head", f"CheekTuft_{sx}", (sx * 0.41, -0.08, 1.23), (0.09, 0.07, 0.06), m_cream)
        part_sphere(parts, "Head", f"Blush_{sx}", (sx * 0.24, -0.30, 1.25), (0.065, 0.03, 0.045), m_blush)

    # Muzzle, bridge & glossy cocoa nose
    part_sphere(parts, "Head", "MuzzleCream", (0, -0.29, 1.22), (0.19, 0.18, 0.135), m_cream)
    part_sphere(parts, "Head", "SnoutBridge", (0, -0.28, 1.29), (0.12, 0.16, 0.085), m_fur)
    part_sphere(parts, "Head", "FoxNose", (0, -0.46, 1.26), (0.062, 0.052, 0.048), m_ink)
    # Gentle happy smile arc under nose
    part_torus(parts, "Head", "Smile", (0, -0.40, 1.18), 0.065, 0.014, m_ink, rot=(math.pi / 2 + 0.25, 0, 0))

    # Big expressive eyes + dual white catchlights + warm eyebrows
    for sx in (-1, 1):
        part_sphere(parts, "Head", f"Eye_{sx}", (sx * 0.165, -0.34, 1.36), (0.062, 0.045, 0.068), m_ink)
        part_sphere(parts, "Head", f"EyeCatch_{sx}", (sx * 0.145, -0.382, 1.385), (0.022, 0.015, 0.022), m_shine)
        part_sphere(parts, "Head", f"Brow_{sx}", (sx * 0.17, -0.33, 1.46), (0.065, 0.028, 0.022), m_coat, rot=(0, sx * 0.18, 0))

    # Sculpted High-Poly Rounded Fox Ears with Cream Inner Hollows & Cocoa Tips
    for sx in (-1, 1):
        part_cone(
            parts, "Head", f"EarOuter_{sx}",
            (sx * 0.26, 0.0, 1.69), 0.155, 0.028, 0.38, m_fur,
            rot=(-0.06, sx * 0.24, 0), verts=28
        )
        part_cone(
            parts, "Head", f"EarTip_{sx}",
            (sx * 0.30, -0.01, 1.84), 0.062, 0.018, 0.12, m_ink,
            rot=(-0.06, sx * 0.24, 0), verts=20
        )
        part_cone(
            parts, "Head", f"EarInner_{sx}",
            (sx * 0.255, -0.046, 1.62), 0.088, 0.012, 0.23, m_cream,
            rot=(-0.06, sx * 0.24, 0), verts=24
        )

    # --- Lush Multi-Segment Fluffy White-Tipped Fox Tail (Hero feature from 3rd-person camera!) ---
    part_sphere(parts, "Tail", "TailBase", (0, 0.34, 0.52), (0.15, 0.20, 0.15), m_fur, rot=(0.45, 0, 0))
    part_sphere(parts, "Tail", "TailMid", (0, 0.56, 0.65), (0.21, 0.30, 0.21), m_fur, rot=(0.55, 0, 0))
    part_sphere(parts, "Tail", "TailTipCream", (0, 0.82, 0.81), (0.17, 0.22, 0.17), m_cream, rot=(0.62, 0, 0))
    part_cone(parts, "Tail", "TailTuftEnd", (0, 0.97, 0.92), 0.11, 0.015, 0.18, m_cream, rot=(-0.95, 0, 0))

    skin_parts_to_armature(parts, arm_obj, "RemiMesh")

    # --- Bake 4 Silky-Smooth NLA Animation Tracks (every 2 frames) ---
    arm_obj.animation_data_create()
    pb = arm_obj.pose.bones
    bone_names = ("Body", "Head", "Tail", "ArmL", "ArmR", "LegL", "LegR")
    for b in pb:
        b.rotation_mode = "XYZ"

    def make_action(name, frame_end, keyframer):
        act = bpy.data.actions.new(name=name)
        arm_obj.animation_data.action = act
        frames = list(range(1, frame_end, 2)) + [frame_end]
        for f in frames:
            bpy.context.scene.frame_set(f)
            for bn in bone_names:
                pb[bn].location = (0, 0, 0)
                pb[bn].rotation_euler = (0, 0, 0)
            keyframer(f, frame_end)
            for bn in bone_names:
                pb[bn].keyframe_insert(data_path="rotation_euler", frame=f)
                pb[bn].keyframe_insert(data_path="location", frame=f)
        track = arm_obj.animation_data.nla_tracks.new()
        track.name = name
        track.strips.new(name, 1, act)
        arm_obj.animation_data.action = None

    def anim_idle(f, end):
        ph = (f - 1) / max(1, end - 1) * math.tau
        s = math.sin(ph)
        c = math.cos(ph)
        pb["Body"].location = (0, 0, 0.022 * s)
        pb["Body"].rotation_euler = (0, 0, 0.025 * c)
        pb["Head"].rotation_euler = (0.04 * s, 0.03 * c, 0.04 * s)
        pb["Tail"].rotation_euler = (0.06 * c, 0, 0.22 * s)
        pb["ArmL"].rotation_euler = (0.06 * s, 0, 0.04 * (1 + s))
        pb["ArmR"].rotation_euler = (-0.06 * s, 0, -0.04 * (1 + s))

    def anim_walk(f, end):
        ph = (f - 1) / max(1, end - 1) * math.tau
        s = math.sin(ph)
        b = abs(math.sin(ph))
        pb["Body"].location = (0, 0, 0.055 * b)
        pb["Body"].rotation_euler = (0.07, 0.05 * s, -0.06 * s)
        pb["Head"].rotation_euler = (-0.05 + 0.05 * b, 0, 0.06 * s)
        pb["Tail"].rotation_euler = (-0.10 * b, 0, 0.34 * s)
        pb["LegL"].rotation_euler = (0.55 * s, 0, 0)
        pb["LegR"].rotation_euler = (-0.55 * s, 0, 0)
        pb["ArmL"].rotation_euler = (-0.48 * s, 0, 0)
        pb["ArmR"].rotation_euler = (0.48 * s, 0, 0)

    def anim_tail_wag(f, end):
        ph = (f - 1) / max(1, end - 1) * math.tau
        s = math.sin(ph)
        s2 = math.sin(ph * 2)
        b = abs(s)
        pb["Body"].location = (0, 0, 0.13 * b)
        pb["Head"].rotation_euler = (-0.10 * b, 0, 0.10 * s)
        pb["Tail"].rotation_euler = (0.14 * b, 0, 0.62 * s2)
        pb["ArmL"].rotation_euler = (-0.35 * b, 0, 0.45 * b)
        pb["ArmR"].rotation_euler = (-0.35 * b, 0, -0.45 * b)
        pb["LegL"].rotation_euler = (-0.15 * b, 0, 0)
        pb["LegR"].rotation_euler = (-0.15 * b, 0, 0)

    def anim_sniff(f, end):
        ph = (f - 1) / max(1, end - 1) * math.tau
        s = math.sin(ph)
        s3 = math.sin(ph * 3)
        pb["Body"].location = (0, 0, -0.035 * abs(s))
        pb["Body"].rotation_euler = (0.14 * abs(s), 0, 0)
        pb["Head"].rotation_euler = (0.28 + 0.07 * s3, 0, 0.08 * s)
        pb["Tail"].rotation_euler = (0.08, 0, 0.20 * s)

    make_action("idle", 37, anim_idle)
    make_action("walk", 25, anim_walk)
    make_action("tail_wag_bounce", 25, anim_tail_wag)
    make_action("sniff", 33, anim_sniff)

    out_path = os.path.join(OUT_DIR, "remi_fox.glb")
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_yup=True,
        export_apply=True,
        export_nla_strips=True,
    )
    print(f"[OK] Exported {out_path}")


def build_planets_pack():
    reset_scene()
    colors = [
        ("Planet_Story01_Bakery", (0, 0, 0), PALETTE["remi_fur"]),
        ("Planet_Story02_Bubbles", (5.5, 0, 0), PALETTE["hippo_lilac"]),
        ("Planet_Story03_ParcMonceau", (11.0, 0, 0), PALETTE["coco_green"]),
        ("Planet_Story04_PontDesArts", (16.5, 0, 0), PALETTE["gaston_coral"]),
        ("Planet_Story05_StarryRoofs", (22.0, 0, 0), PALETTE["remi_bowtie"]),
        ("Planet_Story07_GigiClouds", (27.5, 0, 0), PALETTE["gold"]),
    ]
    for name, loc, rgba in colors:
        mat = make_mat(name + "_Mat", rgba, 0.78)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=2.0, location=loc)
        obj = bpy.context.active_object
        obj.name = name
        bpy.ops.object.shade_smooth()
        obj.data.materials.append(mat)

    out_path = os.path.join(OUT_DIR, "story_planets_pack.glb")
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_yup=True,
        export_apply=True,
    )
    print(f"[OK] Exported {out_path}")


if __name__ == "__main__":
    build_remi_fox()
    build_planets_pack()
    print("Done! High-craft remi_fox.glb & story_planets_pack.glb exported.")
