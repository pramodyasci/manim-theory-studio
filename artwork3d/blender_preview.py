"""blender -b -P artwork3d/blender_preview.py -- OBJ_DIRECTORY PREVIEW_DIRECTORY [ORBIT_ID]"""
import json
import math
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

src, out, *orbit = sys.argv[sys.argv.index("--")+1:]
src, out = Path(src).resolve(), Path(out).resolve()
out.mkdir(parents=True, exist_ok=True)
catalog = json.loads((src/"catalog.json").read_text())
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
shade = scene.display.shading
shade.light = "STUDIO"
shade.color_type = "MATERIAL"
shade.background_type = "WORLD"
scene.world = bpy.data.worlds.new("Midnight")
scene.world.color = (.004, .008, .018)
shade.show_shadows = True
shade.show_cavity = True
shade.cavity_type = "WORLD"
scene.display.render_aa = "FXAA"
scene.view_settings.view_transform = "Standard"
scene.render.resolution_x = 448
scene.render.resolution_y = 448
scene.render.resolution_percentage = 100
bpy.ops.object.camera_add()
cam = bpy.context.object
cam.data.type = "ORTHO"
scene.camera = cam
records = []

for entry in catalog:
    key = entry["id"]
    if orbit and key != orbit[0]:
        continue
    bpy.ops.wm.obj_import(filepath=str(src/(key+".obj")), forward_axis="NEGATIVE_Y", up_axis="Z")
    objs = [o for o in bpy.context.selected_objects if o.type=="MESH"]
    pts = []
    faces = 0
    for obj in objs:
        m = obj.data
        if m.validate() or len(m.polygons)==0:
            raise ValueError("Invalid mesh: "+key)
        for poly in m.polygons:
            poly.use_smooth = True
        faces += len(m.polygons)
        xyz=np.zeros(3*len(m.vertices),dtype=np.float32)
        m.vertices.foreach_get("co",xyz)
        mat=np.asarray(obj.matrix_world)
        pts.append(xyz.reshape(-1,3)@mat[:3,:3].T+mat[:3,3])
    xyz=np.concatenate(pts)
    if not np.isfinite(xyz).all() or np.linalg.matrix_rank(xyz-xyz.mean(axis=0),tol=1e-5)<3:
        raise ValueError("Expected finite geometry spanning three dimensions: "+key)
    center=(xyz.min(axis=0)+xyz.max(axis=0))/2
    radius=float(np.linalg.norm(xyz-center,axis=1).max())
    cam.data.ortho_scale=2.15*radius
    cam.data.clip_end=max(1000,20*radius)
    total=96 if orbit else 1
    for frame in range(total):
        angle=.65+2*math.pi*frame/total
        direction=Vector((math.cos(angle),math.sin(angle),.55)).normalized()
        cam.location=Vector(center)+direction*4*radius
        cam.rotation_euler=(-direction).to_track_quat("-Z","Y").to_euler()
        filename=f"{frame:04d}" if orbit else key
        scene.render.filepath=str(out/(filename+".png"))
        bpy.ops.render.render(write_still=True)
    records.append(dict(id=key,objects=len(objs),triangles=faces))
    for obj in objs:
        bpy.data.objects.remove(obj,do_unlink=True)
    bpy.ops.outliner.orphans_purge(do_recursive=True)

(out/"import-report.json").write_text(json.dumps(records,indent=2))
