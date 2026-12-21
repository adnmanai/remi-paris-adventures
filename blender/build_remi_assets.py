"""
Blender -> glTF 2.0 Binary (.glb) Asset Builder
Les Petites Aventures de Rémi à Paris

Exports runtime 3D assets directly into public/games/assets/models/
conforming to .agent/rules.md:
  - Format: glTF 2.0 Binary (.glb)
  - Up Axis: +Y Up
  - Modifiers: Applied
  - Baked NLA Animations for remi_fox.glb:
      idle, walk, tail_wag_bounce, sniff

Usage (run on your local machine with Blender 3.6+ or 4.x):
  blender --background --python blender/build_remi_assets.py
"""
import math
import os
import sys

try:
    import bpy
    from mathutils import Vector, Euler
except ImportError:
    print("This script must be run inside Blender:")
    print("  blender --background --python blender/build_remi_assets.py")
    sys.exit(1)

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT_DIR = os.path.join(ROOT_DIR, "public", "games", "assets", "models")
os.makedirs(OUT_DIR, exist_ok=True)

# Master locked palette (.agent/rules.md)
PALETTE = {
    "remi_fur": (0.851, 0.420, 0.153, 1.0),      # #D96B27
    "remi_coat": (0.431, 0.208, 0.173, 1.0),     # #6E352C
    "remi_bowtie": (0.231, 0.478, 0.549, 1.0),   # #3B7A8C
    "paper_cream": (0.980, 0.965, 0.933, 1.0),   # #FAF6EE
    "ink_cocoa": (0.180, 0.161, 0.145, 1.0),     # #2E2925
    "gold": (0.969, 0.788, 0.282, 1.0),          # #F7C948
    "coco_green": (0.357, 0.604, 0.408, 1.0),    # #5B9A68
    "hippo_lilac": (0.608, 0.525, 0.722, 1.0),   # #9B86B8
    "gaston_coral": (0.902, 0.325, 0.294, 1.0),  # #E6534B
    "slate_blue": (0.424, 0.518, 0.604, 1.0),    # #6C849A
}


def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_mat(name, rgba, roughness=0.72):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = roughness
    return mat


def add_sphere(name, location, scale, mat, segments=24, rings=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=rings, radius=1.0, location=location)
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(mat)
    return obj


def add_cone(name, location, radius1, radius2, depth, mat, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(
        vertices=18, radius1=radius1, radius2=radius2, depth=depth, location=location, rotation=rotation
    )
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.shade_smooth()
    obj.data.materials.append(mat)
    return obj


def build_remi_fox():
    reset_scene()
    m_fur = make_mat("RemiFur", PALETTE["remi_fur"], 0.78)
    m_coat = make_mat("RemiCoat", PALETTE["remi_coat"], 0.85)
    m_tie = make_mat("RemiBowTie", PALETTE["remi_bowtie"], 0.55)
    m_cream = make_mat("RemiCream", PALETTE["paper_cream"], 0.80)
    m_ink = make_mat("RemiInk", PALETTE["ink_cocoa"], 0.35)

    # Create simple armature so NLA actions export cleanly to glTF/GLB
    bpy.ops.object.armature_add(enter_editmode=True, location=(0, 0, 0))
    arm_obj = bpy.context.active_object
    arm_obj.name = "RemiRig"
    arm_data = arm_obj.data
    root_bone = arm_data.edit_bones[0]
    root_bone.name = "Root"
    root_bone.head = (0, 0, 0)
    root_bone.tail = (0, 0, 0.5)

    def add_bone(name, head, tail, parent):
        b = arm_data.edit_bones.new(name)
        b.head = head
        b.tail = tail
        b.parent = parent
        return b

    b_body = add_bone("Body", (0, 0, 0.45), (0, 0, 1.05), root_bone)
    b_head = add_bone("Head", (0, 0, 1.05), (0, 0, 1.65), b_body)
    b_tail = add_bone("Tail", (0, 0.28, 0.52), (0, 0.95, 0.88), b_body)
    b_leg_l = add_bone("LegL", (-0.18, 0, 0.42), (-0.18, 0, 0.02), root_bone)
    b_leg_r = add_bone("LegR", (0.18, 0, 0.42), (0.18, 0, 0.02), root_bone)
    bpy.ops.object.mode_set(mode="OBJECT")

    def parent_to_bone(obj, bone_name):
        obj.parent = arm_obj
        obj.parent_type = "BONE"
        obj.parent_bone = bone_name
        obj.matrix_parent_inverse = arm_obj.pose.bones[bone_name].matrix.inverted()

    # Body & symmetric Parisian burgundy coat
    coat = add_sphere("RemiCoatBody", (0, 0, 0.72), (0.40, 0.34, 0.42), m_coat)
    parent_to_bone(coat, "Body")
    belly = add_sphere("RemiBelly", (0, -0.24, 0.68), (0.24, 0.16, 0.30), m_cream)
    parent_to_bone(belly, "Body")

    # Centered teal bow tie
    tie_c = add_sphere("BowTieCenter", (0, -0.34, 0.98), (0.06, 0.05, 0.06), m_tie)
    tie_l = add_sphere("BowTieLeft", (-0.10, -0.34, 0.98), (0.09, 0.04, 0.06), m_tie)
    tie_r = add_sphere("BowTieRight", (0.10, -0.34, 0.98), (0.09, 0.04, 0.06), m_tie)
    for t in (tie_c, tie_l, tie_r):
        parent_to_bone(t, "Body")

    # Head, cheeks, snout, nose, eyes, ears
    head = add_sphere("RemiHead", (0, 0, 1.32), (0.42, 0.38, 0.36), m_fur)
    cheek_l = add_sphere("CheekL", (-0.24, -0.20, 1.24), (0.18, 0.16, 0.14), m_cream)
    cheek_r = add_sphere("CheekR", (0.24, -0.20, 1.24), (0.18, 0.16, 0.14), m_cream)
    snout = add_sphere("Snout", (0, -0.34, 1.24), (0.16, 0.16, 0.12), m_cream)
    nose = add_sphere("Nose", (0, -0.49, 1.26), (0.06, 0.05, 0.05), m_ink)
    eye_l = add_sphere("EyeL", (-0.16, -0.35, 1.38), (0.055, 0.04, 0.055), m_ink)
    eye_r = add_sphere("EyeR", (0.16, -0.35, 1.38), (0.055, 0.04, 0.055), m_ink)
    ear_l = add_cone("EarL", (-0.28, -0.02, 1.72), 0.14, 0.02, 0.34, m_fur, (0, 0.18, 0))
    ear_r = add_cone("EarR", (0.28, -0.02, 1.72), 0.14, 0.02, 0.34, m_fur, (0, -0.18, 0))
    ear_il = add_cone("EarInnerL", (-0.28, -0.05, 1.70), 0.075, 0.01, 0.24, m_cream, (0, 0.18, 0))
    ear_ir = add_cone("EarInnerR", (0.28, -0.05, 1.70), 0.075, 0.01, 0.24, m_cream, (0, -0.18, 0))
    for h in (head, cheek_l, cheek_r, snout, nose, eye_l, eye_r, ear_l, ear_r, ear_il, ear_ir):
        parent_to_bone(h, "Head")

    # Fluffy white-tipped tail
    tail = add_sphere("TailMain", (0, 0.56, 0.68), (0.20, 0.36, 0.22), m_fur)
    tail_tip = add_sphere("TailTip", (0, 0.86, 0.78), (0.14, 0.16, 0.14), m_cream)
    for tl in (tail, tail_tip):
        parent_to_bone(tl, "Tail")

    # Legs
    leg_l = add_sphere("LegLMesh", (-0.18, 0, 0.22), (0.11, 0.12, 0.22), m_ink)
    leg_r = add_sphere("LegRMesh", (0.18, 0, 0.22), (0.11, 0.12, 0.22), m_ink)
    parent_to_bone(leg_l, "LegL")
    parent_to_bone(leg_r, "LegR")

    # Bake 4 required NLA animation tracks: idle, walk, tail_wag_bounce, sniff
    arm_obj.animation_data_create()
    pb = arm_obj.pose.bones
    for b in pb:
        b.rotation_mode = "XYZ"

    def make_action(name, frame_end, keyframer):
        act = bpy.data.actions.new(name=name)
        arm_obj.animation_data.action = act
        for f in (1, frame_end // 2, frame_end):
            bpy.context.scene.frame_set(f)
            keyframer(f, frame_end)
            for bn in ("Body", "Head", "Tail", "LegL", "LegR"):
                pb[bn].keyframe_insert(data_path="rotation_euler", frame=f)
                pb[bn].keyframe_insert(data_path="location", frame=f)
        track = arm_obj.animation_data.nla_tracks.new()
        track.name = name
        track.strips.new(name, 1, act)
        arm_obj.animation_data.action = None

    def anim_idle(f, end):
        s = math.sin((f - 1) / max(1, end - 1) * math.tau)
        pb["Body"].location = (0, 0, 0.02 * s)
        pb["Head"].rotation_euler = (0.04 * s, 0, 0)
        pb["Tail"].rotation_euler = (0, 0, 0.18 * s)
        pb["LegL"].rotation_euler = (0, 0, 0)
        pb["LegR"].rotation_euler = (0, 0, 0)

    def anim_walk(f, end):
        s = math.sin((f - 1) / max(1, end - 1) * math.tau)
        pb["Body"].location = (0, 0, abs(s) * 0.05)
        pb["Head"].rotation_euler = (0.06 * s, 0, 0)
        pb["Tail"].rotation_euler = (0, 0, 0.28 * s)
        pb["LegL"].rotation_euler = (0.45 * s, 0, 0)
        pb["LegR"].rotation_euler = (-0.45 * s, 0, 0)

    def anim_tail_wag(f, end):
        s = math.sin((f - 1) / max(1, end - 1) * math.tau)
        pb["Body"].location = (0, 0, abs(s) * 0.10)
        pb["Head"].rotation_euler = (0, 0, 0.08 * s)
        pb["Tail"].rotation_euler = (0.12 * abs(s), 0, 0.55 * s)
        pb["LegL"].rotation_euler = (0, 0, 0)
        pb["LegR"].rotation_euler = (0, 0, 0)

    def anim_sniff(f, end):
        s = math.sin((f - 1) / max(1, end - 1) * math.tau)
        pb["Body"].location = (0, 0, -0.04 * abs(s))
        pb["Head"].rotation_euler = (0.35 + 0.08 * s, 0, 0)
        pb["Tail"].rotation_euler = (0, 0, 0.15 * s)
        pb["LegL"].rotation_euler = (0, 0, 0)
        pb["LegR"].rotation_euler = (0, 0, 0)

    make_action("idle", 31, anim_idle)
    make_action("walk", 25, anim_walk)
    make_action("tail_wag_bounce", 21, anim_tail_wag)
    make_action("sniff", 29, anim_sniff)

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
        add_sphere(name, loc, (2.0, 2.0, 2.0), mat, segments=32, rings=24)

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
    print("Done! Drop into public/games/assets/models/ and the 3D VR/AR game loads them automatically.")
