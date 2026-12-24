"""Parametric 3D artwork for Via Brevis. Run from the repository root with -m."""
import argparse
import json
import re
from pathlib import Path

import numpy as np

from . import curves, physics, surfaces


def catalog():
    entries = curves.models() + physics.models() + surfaces.models()
    by_id = {m["id"]: m for m in entries}
    if len(by_id) != len(entries) or any(not re.fullmatch(r"[a-z0-9-]+", k) for k in by_id):
        raise ValueError("Model identifiers must be unique URL-safe keys")
    return by_id


def mesh(layer):
    """Sample a bounded patch and weld coincident seams and collapsed poles."""
    nu, nv = layer.get("nu", 48), layer.get("nv", 28)
    us = np.linspace(*layer["u"], nu + 1)
    vs = np.linspace(*layer["v"], nv + 1)
    vertices = np.asarray([layer["fn"](float(u), float(v)) for u in us for v in vs], dtype=float)
    if vertices.shape != ((nu+1)*(nv+1), 3) or not np.isfinite(vertices).all():
        raise ValueError("Invalid parametric point")
    vertices, reverse = np.unique(vertices.round(8), axis=0, return_inverse=True)
    ids = reverse.reshape(nu+1,nv+1)
    a,b,c,d = (x.ravel() for x in (ids[:-1,:-1], ids[1:,:-1], ids[1:,1:], ids[:-1,1:]))
    faces = np.concatenate([np.stack([a,b,c],axis=1),np.stack([a,c,d],axis=1)])
    xyz = vertices[faces]
    area2 = np.linalg.norm(np.cross(xyz[:,1]-xyz[:,0], xyz[:,2]-xyz[:,0]),axis=1)
    faces = faces[area2 > 1e-13]
    if not len(faces):
        raise ValueError("Empty parametric patch")
    return vertices, faces


def export_model(model, directory):
    directory.mkdir(parents=True, exist_ok=True)
    key = model["id"]
    pieces = [f"mtllib {key}.mtl"]
    materials = []
    offset = 1
    for i, layer in enumerate(model["layers"]):
        vertices, faces = mesh(layer)
        name = f"layer_{i+1:03}"
        color = layer["color"].lstrip("#")
        rgb = [int(color[j:j+2],16)/255 for j in (0,2,4)]
        materials.extend([f"newmtl {name}", "Kd "+" ".join(f"{c:.5f}" for c in rgb), ""])
        pieces.extend([f"o {key}_{name}", f"usemtl {name}", "s 1"])
        pieces.extend("v %.8g %.8g %.8g"%tuple(p) for p in vertices)
        pieces.extend("f %d %d %d"%tuple(f) for f in faces+offset)
        offset += len(vertices)
    (directory/f"{key}.obj").write_text("\n".join(pieces)+"\n")
    (directory/f"{key}.mtl").write_text("\n".join(materials)+"\n")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--out", type=Path, default=Path("build/artwork3d"))
    parser.add_argument("--list", action="store_true")
    args=parser.parse_args()
    entries=catalog()
    if args.list:
        for k,m in entries.items():
            print(k, m["title"], sep="\t")
        return
    selected=args.ids or list(entries)
    if any(k not in entries for k in selected):
        parser.error("Unknown ID. Run --list for names.")
    for k in selected:
        export_model(entries[k], args.out)
    (args.out/"catalog.json").write_text(json.dumps([
        {k:v for k,v in entries[key].items() if k!="layers"} for key in selected
    ], indent=2,ensure_ascii=False)+"\n")


if __name__=="__main__":
    main()
