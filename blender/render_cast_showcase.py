"""
Builds a ready-to-open Blender studio scene (blender/remi_cast_studio.blend)
containing all 7 rigged .glb hero characters and renders two crisp Cycles
studio previews (full cast lineup + Rémi hero close-up).

Usage:
  blender --background --python-exit-code 1 --python blender/render_cast_showcase.py
"""
import math
import os
import sys
import bpy

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODELS_DIR = os.path.join(ROOT, "public", "games", "assets", "models")
OUT_BLEND = os.path.join(ROOT, "blender", "remi_cast_studio.blend")
OUT_DIR = os.path.join(ROOT, "blender", "renders")
os.makedirs(OUT_DIR, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 40
scene.cycles.use_denoising = False
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "Filmic"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0.15

# Soft warm studio backdrop world
world = bpy.data.worlds.new("StorybookWorld")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg:
    bg.inputs["Color"].default_value = (0.22, 0.20, 0.24, 1.0)
    bg.inputs["Strength"].default_value = 0.25

# Warm cream studio floor with subtle contact shadows
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0))
floor = bpy.context.active_object
floor.name = "StudioFloor"
fmat = bpy.data.materials.new("PaperFloor")
fmat.use_nodes = True
bsdf = fmat.node_tree.nodes.get("Principled BSDF")
if bsdf:
    bsdf.inputs["Base Color"].default_value = (0.86, 0.80, 0.72, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.82
floor.data.materials.append(fmat)

# Rich 3-Point Pixar/Storybook Studio Lighting
def add_light(name, ltype, loc, energy, size=3.0, rot=(0, 0, 0), color=(1.0, 0.96, 0.88)):
    ldata = bpy.data.lights.new(name=name, type=ltype)
    ldata.energy = energy
    ldata.color = color
    if ltype == "AREA":
        ldata.size = size
    lobj = bpy.data.objects.new(name=name, object_data=ldata)
    lobj.location = loc
    lobj.rotation_euler = rot
    scene.collection.objects.link(lobj)
    return lobj

add_light("KeyLight", "AREA", (5.5, -6.5, 7.0), 750, size=3.2, rot=(math.radians(48), 0, math.radians(38)), color=(1.0, 0.94, 0.84))
add_light("FillLight", "AREA", (-6.0, -4.5, 4.5), 220, size=4.8, rot=(math.radians(58), 0, math.radians(-50)), color=(0.76, 0.88, 1.0))
add_light("RimLight", "AREA", (0.0, 6.2, 5.2), 480, size=4.2, rot=(math.radians(-54), 0, 0), color=(1.0, 0.85, 0.62))

# Import all 7 GLB heroes in a clean studio lineup arc
CAST_LAYOUT = [
    ("gaston_pigeon.glb", (-3.9, 0.45, 0.0), 0.95, 0.22),
    ("coco_croc.glb",     (-2.6, 0.18, 0.0), 0.95, 0.14),
    ("hippo_bop.glb",     (-1.3, 0.05, 0.0), 0.98, 0.06),
    ("remi_fox.glb",      ( 0.0, 0.00, 0.0), 1.04, 0.00),
    ("bao_panda.glb",     ( 1.3, 0.06, 0.0), 0.95, -0.06),
    ("pipo_magpie.glb",   ( 2.5, 0.22, 0.0), 0.92, -0.16),
    ("gigi_giraffe.glb",  ( 3.7, 0.40, 0.0), 0.92, -0.22),
]

for fname, loc, sc, rot_z in CAST_LAYOUT:
    fpath = os.path.join(MODELS_DIR, fname)
    if not os.path.exists(fpath):
        continue
    before = set(scene.collection.objects)
    bpy.ops.import_scene.gltf(filepath=fpath)
    after = set(scene.collection.objects) - before
    roots = [o for o in after if o.parent is None]
    for r in roots:
        r.location = loc
        r.scale = (sc, sc, sc)
        r.rotation_euler = (0, 0, rot_z)

# Also import our new 3D Parisian Storybook Landmarks behind the cast!
landmarks_path = os.path.join(MODELS_DIR, "paris_landmarks.glb")
if os.path.exists(landmarks_path):
    before = set(scene.collection.objects)
    bpy.ops.import_scene.gltf(filepath=landmarks_path)
    after = set(scene.collection.objects) - before
    PROP_POS = {
        "Prop_Boulangerie": (-3.6, 2.5, 0.0, 0.85, 0.25),
        "Prop_Tree":        (-1.6, 2.3, 0.0, 0.95, 0.0),
        "Prop_Streetlamp":  (-0.6, 1.9, 0.0, 0.90, 0.0),
        "Prop_StoryPortal": ( 0.7, 2.0, 0.0, 0.85, -0.15),
        "Prop_Star":        ( 0.0, -0.9, 0.02, 0.55, 0.0),
        "Prop_Bathtub":     ( 2.1, 2.2, 0.0, 0.80, -0.2),
        "Prop_Haussmann":   ( 3.9, 2.6, 0.0, 0.85, -0.25),
    }
    for o in after:
        for key, (px, py, pz, psc, pr) in PROP_POS.items():
            if o.name.startswith(key):
                o.location = (px, py, pz)
                o.scale = (psc, psc, psc)
                o.rotation_euler = (0, 0, pr)
                break
        else:
            if o.parent is None:
                o.hide_render = True
                o.hide_viewport = True

# Camera helper
cam_data = bpy.data.cameras.new("StudioCam")
cam_data.lens = 42
cam_obj = bpy.data.objects.new("StudioCam", cam_data)
scene.collection.objects.link(cam_obj)
scene.camera = cam_obj

def aim_camera(pos, target):
    from mathutils import Vector
    cam_obj.location = Vector(pos)
    direction = Vector(target) - Vector(pos)
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

# Save ready-to-open .blend file for the user's local Blender!
aim_camera((0.0, -10.8, 2.55), (0.0, 0.4, 1.10))
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
if os.path.exists(OUT_BLEND + "1"):
    os.remove(OUT_BLEND + "1")
print(f"[OK] Saved {OUT_BLEND}")

# Render 1: Full 7-Hero Cast Lineup
scene.render.filepath = os.path.join(OUT_DIR, "blender_cast_lineup.png")
bpy.ops.render.render(write_still=True)
print(f"[OK] Rendered {scene.render.filepath}")

# Render 2: Rémi Hero 3/4 Full-Body Studio Portrait
aim_camera((1.65, -4.2, 1.65), (0.0, 0.0, 0.95))
scene.render.filepath = os.path.join(OUT_DIR, "blender_remi_closeup.png")
bpy.ops.render.render(write_still=True)
print(f"[OK] Rendered {scene.render.filepath}")
