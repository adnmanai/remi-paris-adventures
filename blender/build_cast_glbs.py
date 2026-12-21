"""
Blender 4.0+ -> glTF 2.0 Binary (.glb) Full Cast Builder (Friends 2..7)
Les Petites Aventures de Rémi à Paris

Exports all 6 companion hero characters into public/games/assets/models/:
  - coco_croc.glb      (#5B9A68 skin, #F7C948 mustard scarf)
  - hippo_bop.glb      (#9B86B8 skin, #6C849A slate-blue beret)
  - bao_panda.glb      (#FAF6EE/#2E2925 fur, #7BA08C sage vest)
  - gaston_pigeon.glb  (#8A9BA8 feathers, #E6534B red collar)
  - pipo_magpie.glb    (#2E2925/#FAF6EE feathers)
  - gigi_giraffe.glb   (#F7C948 coat, #8C6239 spots, #E6534B coral bow)

Each model is +Y Up, Apply Modifiers, symmetric RTL-safe, with baked NLA tracks:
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

P = {
    "paper": (0.980, 0.965, 0.933, 1.0),         # #FAF6EE
    "ink": (0.180, 0.161, 0.145, 1.0),           # #2E2925
    "coco_green": (0.357, 0.604, 0.408, 1.0),    # #5B9A68
    "coco_belly": (0.86, 0.91, 0.72, 1.0),
    "mustard": (0.969, 0.788, 0.282, 1.0),       # #F7C948
    "hippo_lilac": (0.608, 0.525, 0.722, 1.0),   # #9B86B8
    "hippo_belly": (0.78, 0.72, 0.85, 1.0),
    "beret": (0.424, 0.518, 0.604, 1.0),         # #6C849A
    "bao_vest": (0.482, 0.627, 0.549, 1.0),      # #7BA08C
    "gaston_grey": (0.541, 0.608, 0.659, 1.0),   # #8A9BA8
    "coral": (0.902, 0.325, 0.294, 1.0),         # #E6534B
    "gigi_spot": (0.549, 0.384, 0.224, 1.0),     # #8C6239
    "blush": (0.94, 0.56, 0.54, 1.0),
}


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(name, rgba, rough=0.74):
    m = bpy.data.materials.new(name=name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Roughness"].default_value = rough
    return m


def sphere(name, loc, scale, material, seg=22, ring=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, radius=1.0, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    return o


def cone(name, loc, r1, r2, depth, material, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    return o


def cyl(name, loc, r, depth, material, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    bpy.ops.object.shade_smooth()
    o.data.materials.append(material)
    return o


def make_rig_and_export(filename, build_parts_fn):
    reset()
    bpy.ops.object.armature_add(enter_editmode=True, location=(0, 0, 0))
    arm = bpy.context.active_object
    arm.name = "HeroRig"
    root = arm.data.edit_bones[0]
    root.name = "Root"
    root.head = (0, 0, 0)
    root.tail = (0, 0, 0.5)

    body = arm.data.edit_bones.new("Body")
    body.head = (0, 0, 0.4)
    body.tail = (0, 0, 1.1)
    body.parent = root

    head = arm.data.edit_bones.new("Head")
    head.head = (0, 0, 1.1)
    head.tail = (0, 0, 1.7)
    head.parent = body
    bpy.ops.object.mode_set(mode="OBJECT")

    def attach(obj, bone_name):
        obj.parent = arm
        obj.parent_type = "BONE"
        obj.parent_bone = bone_name
        obj.matrix_parent_inverse = arm.pose.bones[bone_name].matrix.inverted()

    build_parts_fn(attach)

    # Bake 2 NLA tracks: idle and happy_bounce
    arm.animation_data_create()
    pb = arm.pose.bones
    for b in pb:
        b.rotation_mode = "XYZ"

    def bake(name, end_f, fn):
        act = bpy.data.actions.new(name=name)
        arm.animation_data.action = act
        for f in (1, end_f // 2, end_f):
            bpy.context.scene.frame_set(f)
            fn(f, end_f)
            for bn in ("Body", "Head"):
                pb[bn].keyframe_insert(data_path="location", frame=f)
                pb[bn].keyframe_insert(data_path="rotation_euler", frame=f)
        tr = arm.animation_data.nla_tracks.new()
        tr.name = name
        tr.strips.new(name, 1, act)
        arm.animation_data.action = None

    def anim_idle(f, end_f):
        s = math.sin((f - 1) / max(1, end_f - 1) * math.tau)
        pb["Body"].location = (0, 0, 0.03 * s)
        pb["Body"].rotation_euler = (0, 0, 0.05 * s)
        pb["Head"].rotation_euler = (0.04 * s, 0, 0.06 * s)

    def anim_happy(f, end_f):
        s = math.sin((f - 1) / max(1, end_f - 1) * math.tau)
        pb["Body"].location = (0, 0, abs(s) * 0.22)
        pb["Body"].rotation_euler = (0, 0, 0.14 * s)
        pb["Head"].rotation_euler = (-0.12 * abs(s), 0, 0.18 * s)

    bake("idle", 31, anim_idle)
    bake("happy_bounce", 19, anim_happy)

    out_path = os.path.join(OUT_DIR, filename)
    bpy.ops.export_scene.gltf(
        filepath=out_path,
        export_format="GLB",
        export_yup=True,
        export_apply=True,
        export_nla_strips=True,
    )
    print(f"[OK] Exported {out_path}")


def build_coco(attach):
    m_skin = mat("CocoSkin", P["coco_green"])
    m_belly = mat("CocoBelly", P["coco_belly"])
    m_scarf = mat("CocoScarf", P["mustard"], 0.85)
    m_ink = mat("Ink", P["ink"], 0.3)

    attach(sphere("Body", (0, 0, 0.65), (0.44, 0.38, 0.48), m_skin), "Body")
    attach(sphere("Belly", (0, -0.26, 0.62), (0.30, 0.20, 0.36), m_belly), "Body")
    attach(sphere("Scarf", (0, -0.02, 1.02), (0.42, 0.36, 0.14), m_scarf), "Body")
    attach(sphere("ScarfTail", (0, -0.34, 0.82), (0.12, 0.08, 0.22), m_scarf), "Body")
    attach(sphere("Tail", (0, 0.52, 0.40), (0.20, 0.44, 0.20), m_skin), "Body")
    for sx in (-0.22, 0.22):
        attach(sphere(f"Foot{sx}", (sx, 0, 0.16), (0.14, 0.16, 0.16), m_skin), "Body")

    attach(sphere("Head", (0, 0, 1.34), (0.38, 0.34, 0.30), m_skin), "Head")
    attach(sphere("Snout", (0, -0.36, 1.28), (0.26, 0.32, 0.16), m_skin), "Head")
    for sx in (-0.16, 0.16):
        attach(sphere(f"Eye{sx}", (sx, -0.24, 1.48), (0.07, 0.06, 0.07), m_ink), "Head")


def build_hippo(attach):
    m_skin = mat("HippoSkin", P["hippo_lilac"])
    m_belly = mat("HippoBelly", P["hippo_belly"])
    m_beret = mat("HippoBeret", P["beret"], 0.85)
    m_ink = mat("Ink", P["ink"], 0.3)

    attach(sphere("Body", (0, 0, 0.70), (0.56, 0.50, 0.54), m_skin), "Body")
    attach(sphere("Belly", (0, -0.34, 0.66), (0.36, 0.24, 0.38), m_belly), "Body")
    for sx in (-0.26, 0.26):
        attach(sphere(f"Foot{sx}", (sx, 0, 0.16), (0.16, 0.18, 0.18), m_skin), "Body")

    attach(sphere("Head", (0, 0, 1.38), (0.46, 0.42, 0.38), m_skin), "Head")
    attach(sphere("Muzzle", (0, -0.34, 1.28), (0.34, 0.24, 0.22), m_belly), "Head")
    attach(sphere("Beret", (0, 0, 1.74), (0.34, 0.32, 0.11), m_beret), "Head")
    for sx in (-0.28, 0.28):
        attach(sphere(f"Ear{sx}", (sx, 0.04, 1.68), (0.10, 0.08, 0.10), m_skin), "Head")
    for sx in (-0.17, 0.17):
        attach(sphere(f"Eye{sx}", (sx, -0.36, 1.48), (0.06, 0.05, 0.06), m_ink), "Head")


def build_bao(attach):
    m_white = mat("BaoWhite", P["paper"])
    m_ink = mat("BaoBlack", P["ink"], 0.55)
    m_vest = mat("BaoVest", P["bao_vest"], 0.82)

    attach(sphere("Body", (0, 0, 0.68), (0.48, 0.42, 0.48), m_white), "Body")
    attach(sphere("VestBack", (0, 0.06, 0.72), (0.49, 0.38, 0.36), m_vest), "Body")
    attach(sphere("VestL", (-0.28, -0.18, 0.72), (0.24, 0.24, 0.34), m_vest), "Body")
    attach(sphere("VestR", (0.28, -0.18, 0.72), (0.24, 0.24, 0.34), m_vest), "Body")
    for sx in (-0.38, 0.38):
        attach(sphere(f"Arm{sx}", (sx, -0.04, 0.72), (0.14, 0.14, 0.24), m_ink), "Body")
    for sx in (-0.22, 0.22):
        attach(sphere(f"Leg{sx}", (sx, 0, 0.18), (0.15, 0.16, 0.18), m_ink), "Body")

    attach(sphere("Head", (0, 0, 1.34), (0.44, 0.40, 0.38), m_white), "Head")
    attach(sphere("Nose", (0, -0.39, 1.28), (0.08, 0.06, 0.06), m_ink), "Head")
    for sx in (-0.30, 0.30):
        attach(sphere(f"Ear{sx}", (sx, 0, 1.66), (0.13, 0.10, 0.13), m_ink), "Head")
    for sx in (-0.17, 0.17):
        attach(sphere(f"Patch{sx}", (sx, -0.34, 1.38), (0.11, 0.06, 0.10), m_ink), "Head")


def build_gaston(attach):
    m_grey = mat("GastonGrey", P["gaston_grey"])
    m_coral = mat("GastonCollar", P["coral"], 0.85)
    m_ink = mat("Ink", P["ink"], 0.3)
    m_beak = mat("Beak", P["mustard"], 0.5)

    attach(sphere("Body", (0, 0, 0.58), (0.38, 0.44, 0.36), m_grey), "Body")
    attach(sphere("Collar", (0, -0.06, 0.88), (0.30, 0.28, 0.11), m_coral), "Body")
    for sx in (-0.12, 0.12):
        attach(cyl(f"Leg{sx}", (sx, 0, 0.16), 0.035, 0.32, m_coral), "Body")

    attach(sphere("Head", (0, -0.06, 1.14), (0.26, 0.26, 0.26), m_grey), "Head")
    attach(cone("Beak", (0, -0.34, 1.12), 0.07, 0.01, 0.16, m_beak, (-math.pi / 2, 0, 0)), "Head")
    for sx in (-0.12, 0.12):
        attach(sphere(f"Eye{sx}", (sx, -0.24, 1.20), (0.045, 0.04, 0.045), m_ink), "Head")


def build_pipo(attach):
    m_ink = mat("PipoBlack", P["ink"], 0.45)
    m_white = mat("PipoWhite", P["paper"])
    m_beak = mat("Beak", P["mustard"], 0.45)

    attach(sphere("Body", (0, 0, 0.56), (0.30, 0.38, 0.32), m_ink), "Body")
    attach(sphere("Belly", (0, -0.14, 0.52), (0.24, 0.24, 0.24), m_white), "Body")
    attach(cone("Tail", (0, 0.46, 0.56), 0.10, 0.03, 0.55, m_ink, (1.2, 0, 0)), "Body")
    for sx in (-0.28, 0.28):
        attach(sphere(f"Wing{sx}", (sx, 0.04, 0.58), (0.10, 0.24, 0.18), m_white), "Body")
    for sx in (-0.10, 0.10):
        attach(cyl(f"Leg{sx}", (sx, 0, 0.14), 0.03, 0.28, m_ink), "Body")

    attach(sphere("Head", (0, -0.08, 1.04), (0.24, 0.24, 0.24), m_ink), "Head")
    attach(cone("Beak", (0, -0.34, 1.02), 0.06, 0.01, 0.18, m_beak, (-math.pi / 2, 0, 0)), "Head")
    for sx in (-0.11, 0.11):
        attach(sphere(f"Eye{sx}", (sx, -0.24, 1.10), (0.04, 0.04, 0.04), m_white), "Head")


def build_gigi(attach):
    m_coat = mat("GigiYellow", P["mustard"])
    m_spot = mat("GigiSpot", P["gigi_spot"])
    m_bow = mat("GigiBow", P["coral"], 0.6)
    m_ink = mat("Ink", P["ink"], 0.3)

    attach(sphere("Body", (0, 0, 0.68), (0.36, 0.42, 0.40), m_coat), "Body")
    attach(cyl("Neck", (0, -0.06, 1.38), 0.14, 0.92, m_coat), "Body")
    attach(sphere("BowC", (0, -0.22, 1.02), (0.07, 0.06, 0.07), m_bow), "Body")
    attach(sphere("BowL", (-0.12, -0.22, 1.02), (0.10, 0.05, 0.07), m_bow), "Body")
    attach(sphere("BowR", (0.12, -0.22, 1.02), (0.10, 0.05, 0.07), m_bow), "Body")
    for sx in (-0.18, 0.18):
        attach(cyl(f"Leg{sx}", (sx, 0, 0.24), 0.08, 0.48, m_coat), "Body")
    for sy in (1.22, 1.46):
        attach(sphere(f"Spot{sy}", (0.11, -0.06, sy), (0.06, 0.06, 0.06), m_spot), "Body")
        attach(sphere(f"SpotL{sy}", (-0.11, -0.06, sy), (0.06, 0.06, 0.06), m_spot), "Body")

    attach(sphere("Head", (0, -0.10, 1.98), (0.28, 0.32, 0.26), m_coat), "Head")
    for sx in (-0.10, 0.10):
        attach(cyl(f"Horn{sx}", (sx, -0.04, 2.28), 0.03, 0.22, m_spot), "Head")
        attach(sphere(f"HornTip{sx}", (sx, -0.04, 2.39), (0.055, 0.055, 0.055), m_spot), "Head")
        attach(sphere(f"Eye{sx}", (sx, -0.34, 2.02), (0.048, 0.04, 0.048), m_ink), "Head")


if __name__ == "__main__":
    make_rig_and_export("coco_croc.glb", build_coco)
    make_rig_and_export("hippo_bop.glb", build_hippo)
    make_rig_and_export("bao_panda.glb", build_bao)
    make_rig_and_export("gaston_pigeon.glb", build_gaston)
    make_rig_and_export("pipo_magpie.glb", build_pipo)
    make_rig_and_export("gigi_giraffe.glb", build_gigi)
    print("All 6 companion hero GLBs exported cleanly!")
