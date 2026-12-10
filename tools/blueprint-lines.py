"""Blender half of tools/blueprint.py: render the visible edges of a model
as white lines on a transparent ground. Run by blueprint.py, not by hand:

    Blender -b --factory-startup -P tools/blueprint-lines.py -- job.json

The job is the spec blueprint.py read, with mesh globs expanded and an
output path. Every mesh gets a holdout material, so only Freestyle's lines
reach the picture: creases and open borders thin, silhouettes and contours
thick, all with round caps. The camera looks along `direction` at `target`
(model units, millimeters for CAD exports), orthographic unless `lens` is
given, with `ortho` the width of the view.
"""

import json
import math
import os
import sys

import bpy
from mathutils import Vector

job = json.load(open(sys.argv[sys.argv.index("--") + 1]))

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 1
scene.cycles.use_denoising = False
scene.render.film_transparent = True
scene.render.resolution_x, scene.render.resolution_y = job["size"]
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.view_settings.view_transform = "Standard"

holdout = bpy.data.materials.new("holdout")
holdout.use_nodes = True
nodes = holdout.node_tree.nodes
for node in list(nodes):
    nodes.remove(node)
output = nodes.new("ShaderNodeOutputMaterial")
hold = nodes.new("ShaderNodeHoldout")
holdout.node_tree.links.new(hold.outputs[0], output.inputs[0])

direction = Vector(job["direction"]).normalized()
target = Vector(job["target"])
# Camera right, for copies set side by side.
right = (-direction).cross(Vector((0, 0, 1))).normalized()
skip = [s.lower() for s in job.get("skip", [])]

for copy in job.get("copies") or [{}]:
    pivot = bpy.data.objects.new("pivot", None)
    scene.collection.objects.link(pivot)
    pivot.rotation_euler.z = math.radians(copy.get("rotate", 0))
    pivot.location = right * copy.get("right", 0)
    names = copy.get("parts")
    for path in job["files"]:
        name = os.path.splitext(os.path.basename(path))[0]
        if any(s in name.lower() for s in skip):
            continue
        if names is not None and name not in names:
            continue
        ext = os.path.splitext(path)[1].lower()
        if ext == ".stl":
            bpy.ops.wm.stl_import(filepath=path)
        elif ext == ".obj":
            bpy.ops.wm.obj_import(filepath=path)
        elif ext in (".glb", ".gltf"):
            bpy.ops.import_scene.gltf(filepath=path)
        else:
            sys.exit(f"blueprint: can't import {path}")
        for ob in bpy.context.selected_objects:
            if ob.type == "MESH":
                ob.data.materials.clear()
                ob.data.materials.append(holdout)
            if ob.parent is None:
                ob.parent = pivot

camera_data = bpy.data.cameras.new("camera")
if job.get("lens"):
    camera_data.type = "PERSP"
    camera_data.lens = job["lens"]
else:
    camera_data.type = "ORTHO"
    camera_data.ortho_scale = job["ortho"]
camera_data.clip_start = 1
camera_data.clip_end = 100000
camera = bpy.data.objects.new("camera", camera_data)
scene.collection.objects.link(camera)
scene.camera = camera
camera.location = target + direction * job.get("distance", 2000)
camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()

scene.render.use_freestyle = True
scene.render.line_thickness_mode = "ABSOLUTE"
layer = scene.view_layers[0]
layer.use_freestyle = True
freestyle = layer.freestyle_settings
freestyle.crease_angle = math.radians(job.get("crease", 140))
freestyle.use_smoothness = True
for lineset in list(freestyle.linesets):
    freestyle.linesets.remove(lineset)

EDGES = ["silhouette", "border", "crease", "contour", "external_contour",
         "material_boundary", "suggestive_contour", "ridge_valley", "edge_mark"]


def lineset(name, kinds, thickness):
    ls = freestyle.linesets.new(name)
    ls.select_by_visibility = True
    ls.visibility = "VISIBLE"
    ls.select_by_edge_types = True
    for kind in EDGES:
        setattr(ls, "select_" + kind, kind in kinds)
    style = ls.linestyle
    style.color = (1, 1, 1)
    style.alpha = 1
    style.thickness = thickness
    style.caps = "ROUND"
    style.chaining = "PLAIN"


scale = job["size"][0] / 1920
lineset("inner", ["crease", "border"], job.get("thin", 3.6) * scale)
lineset("outer", ["silhouette", "contour", "external_contour"], job.get("thick", 5.2) * scale)

scene.render.filepath = job["out"]
bpy.ops.render.render(write_still=True)
