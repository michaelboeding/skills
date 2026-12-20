"""Build an isolated Blender product study from a millimetre recipe, or inspect a scene."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import re
import sys


def positive(value):
    return type(value) in (int, float) and math.isfinite(value) and value > 0


def vector(values, n=3):
    if not isinstance(values, list) or len(values) != n or not all(
        type(v) in (int, float) and math.isfinite(v) for v in values
    ):
        raise ValueError(f"Expected {n} finite coordinates")
    return values


def validate(data):
    if (data.get("units") != "mm" or not isinstance(data.get("revision"), str)
            or not data["revision"].strip() or not isinstance(data.get("parts"), list)
            or not data["parts"]):
        raise ValueError("Provide units mm, a revision and parts")
    for name, spec in data["materials"].items():
        if not name or not re.fullmatch(r"#[0-9a-fA-F]{6}", spec["hex"]):
            raise ValueError("Expected a material name and #RRGGBB")
        for key in ("roughness", "metallic"):
            value = spec.get(key, 0)
            if type(value) not in (int, float) or not 0 <= value <= 1:
                raise ValueError("Material factors must be in [0,1]")
    seen = set()
    for p in data["parts"]:
        name = p["id"]
        if not name.strip() or len(name.encode()) > 63 or name in seen:
            raise ValueError(f"Invalid or repeated part ID {name!r}")
        seen.add(name)
        if p["material"] not in data["materials"]:
            raise ValueError(f"Unknown material for {name}")
        if p["kind"] == "stl":
            if any(k in p for k in ("size_mm", "center_mm", "scale", "rotation")):
                raise ValueError("Export STL in the assembled pose. Transforms are unsupported.")
            bounds = vector(p["bounds_mm"], 6)
            if not all(a < b for a, b in zip(bounds[:3], bounds[3:])) or not positive(p["tolerance_mm"]):
                raise ValueError(f"Check expected bounds and comparison tolerance for {name}")
            if Path(p["file"]).suffix.lower() != ".stl":
                raise ValueError("Use a millimetre STL")
            continue
        vector(p["center_mm"])
        x, y, z = vector(p["size_mm"])
        if min(x, y, z) <= 0 or p["kind"] not in ("slab", "disc"):
            raise ValueError("Provide positive XYZ sizes for a slab or disc")
        radius = x / 2 if p["kind"] == "disc" else p["radius_mm"]
        if not positive(radius) or (p["kind"] == "disc" and x != y) or (
            p["kind"] == "slab" and 2*radius >= min(x, y)
        ):
            raise ValueError(f"Check XY size and corner radius for {name}")
        edge = p.get("edge_mm", 0)
        if edge != 0 and (not positive(edge) or edge >= min(radius, z/2)):
            raise ValueError(f"Edge radius too large for {name}")


def outline(part, steps=16):
    x, y, _ = part["size_mm"]
    if part["kind"] == "disc":
        return [(x/2 * math.cos(i*math.tau/96), y/2 * math.sin(i*math.tau/96)) for i in range(96)]
    r = part["radius_mm"]
    points = []
    for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for j in range(steps + 1):
            angle = (i + j/steps) * math.pi/2
            points.append((sx*(x/2-r) + r*math.cos(angle), sy*(y/2-r) + r*math.sin(angle)))
    return points


def linear_rgb(hex_color):
    rgb = [int(hex_color[i:i+2], 16)/255 for i in (1, 3, 5)]
    return [v/12.92 if v <= 0.04045 else ((v+0.055)/1.055)**2.4 for v in rgb] + [1.0]


def material(bpy, name, spec):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    mat.diffuse_color = linear_rgb(spec["hex"])
    bsdf.inputs["Base Color"].default_value = mat.diffuse_color
    bsdf.inputs["Metallic"].default_value = spec.get("metallic", 0)
    bsdf.inputs["Roughness"].default_value = spec.get("roughness", 0.4)
    return mat


def make_part(bpy, p):
    ring = outline(p)
    n = len(ring)
    z = p["size_mm"][2] / 2
    vertices = [(x, y, h) for h in (-z, z) for x, y in ring]
    faces = [list(reversed(range(n))), list(range(n, 2*n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append([i, j, n+j, n+i])
    mesh = bpy.data.meshes.new(p["id"])
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(p["id"], mesh)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = p["center_mm"]
    for poly in mesh.polygons:
        poly.use_smooth = poly.index >= 2
    if p.get("edge_mm"):
        bevel = obj.modifiers.new("Edge round (mm)", "BEVEL")
        bevel.width = p["edge_mm"]
        bevel.segments = 6
        bevel.limit_method = "ANGLE"
        bevel.angle_limit = math.radians(30)
        bevel.harden_normals = True
        obj.modifiers.new("Face normals", "WEIGHTED_NORMAL")
    return obj


def load_stl(bpy, part, folder):
    path = (folder / part["file"]).resolve(strict=True)
    prior = set(bpy.context.scene.objects)
    bpy.ops.wm.stl_import(filepath=str(path), global_scale=1.0, use_scene_unit=False,
                          forward_axis="Y", up_axis="Z")
    added = set(bpy.context.scene.objects) - prior
    if len(added) != 1 or next(iter(added)).type != "MESH":
        raise ValueError(f"Expected one mesh object from {path.name}")
    obj = added.pop()
    obj.name = part["id"]
    obj["source_file"] = path.name
    return obj


def measure(obj, graph, mm):
    evaluated = obj.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    try:
        if not mesh or not mesh.vertices:
            raise ValueError(f"No mesh vertices for {obj.name}")
        low, high = [math.inf]*3, [-math.inf]*3
        matrix = evaluated.matrix_world
        for vertex in mesh.vertices:
            for i, coordinate in enumerate(matrix @ vertex.co):
                low[i] = min(low[i], coordinate * mm)
                high[i] = max(high[i], coordinate * mm)
        uses = Counter(loop.edge_index for loop in mesh.loops)
        return {"id": obj.name, "bounds_mm": [round(v, 6) for v in low + high],
                "faces": len(mesh.polygons), "loose_edges": len(mesh.edges) - len(uses),
                "boundary_edges": sum(n == 1 for n in uses.values()),
                "overused_edges": sum(n > 2 for n in uses.values())}
    finally:
        evaluated.to_mesh_clear()


def expected(p):
    if p["kind"] == "stl":
        return p["bounds_mm"], p["tolerance_mm"]
    return [c + sign*d/2 for sign in (-1, 1)
            for c, d in zip(p["center_mm"], p["size_mm"])], 0.001


def verify(rows, parts):
    by_name = {row["id"]: row for row in rows}
    for p in parts:
        target, tolerance = expected(p)
        actual = by_name[p["id"]]["bounds_mm"]
        if any(abs(a-b) > tolerance for a, b in zip(actual, target)):
            raise ValueError(f"{p['id']} world bounds {actual} disagree with {target} mm")


def inventory(bpy, mm):
    graph = bpy.context.evaluated_depsgraph_get()
    scene = bpy.context.scene
    rows = [measure(obj, graph, mm) for obj in bpy.context.view_layer.objects if obj.type == "MESH"]
    if not rows:
        raise ValueError("No mesh objects in the active view layer")
    return {"revision": scene.get("revision"), "frame": scene.frame_current,
            "blender": bpy.app.version_string, "mm_per_unit": mm, "parts": rows,
            "scope": "Active view layer, evaluated mesh objects only. Edge counts are diagnostics."}


def build(bpy, recipe, out):
    data = json.loads(recipe.read_text(encoding="utf-8"))
    validate(data)
    if bpy.data.filepath or not bpy.app.background:
        raise ValueError("Build in a fresh background process without an input .blend")
    if out.exists():
        raise FileExistsError(out)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = "MILLIMETERS"
    scene["revision"] = data["revision"]
    palettes = {key: material(bpy, key, spec) for key, spec in data["materials"].items()}
    for p in data["parts"]:
        obj = load_stl(bpy, p, recipe.parent) if p["kind"] == "stl" else make_part(bpy, p)
        obj["role"] = "CAD mesh reference" if p["kind"] == "stl" else "concept"
        obj["part_id"] = p["id"]
        obj.data.materials.append(palettes[p["material"]])
    bpy.context.view_layer.update()
    result = inventory(bpy, 1.0)
    verify(result["parts"], data["parts"])
    out.mkdir(parents=True, exist_ok=False)
    boxes = [row["bounds_mm"] for row in result["parts"]]
    low = [min(b[i] for b in boxes) for i in range(3)]
    high = [max(b[i+3] for b in boxes) for i in range(3)]
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            view = area.spaces.active
            view.shading.color_type = "MATERIAL"
            view.region_3d.view_location = [(x+y)/2 for x, y in zip(low, high)]
            view.region_3d.view_distance = math.dist(low, high) * 1.5
            view.clip_end = max(view.clip_end, math.dist(low, high) * 5)
    bpy.ops.wm.save_as_mainfile(filepath=str(out.resolve() / "product.blend"), check_existing=True)
    return result


def main():
    import bpy
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build", type=Path, metavar="RECIPE")
    mode.add_argument("--inspect", action="store_true")
    parser.add_argument("--mm-per-unit", type=float)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    if args.build:
        if args.mm_per_unit is not None:
            parser.error("Recipes already specify mm")
        result = build(bpy, args.build, args.out)
    else:
        if not positive(args.mm_per_unit):
            parser.error("Confirm --mm-per-unit from a known length before inspection")
        result = inventory(bpy, args.mm_per_unit)
        args.out.mkdir(parents=True, exist_ok=False)
    with (args.out / "inspection.json").open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2, allow_nan=False)


if __name__ == "__main__" and sys.argv[1:2] == ["--check"]:
    parser = argparse.ArgumentParser(description="Check JSON settings without opening any 3D files")
    parser.add_argument("--check", type=Path, required=True)
    args = parser.parse_args()
    try:
        validate(json.loads(args.check.read_text(encoding="utf-8")))
    except (ValueError, TypeError, KeyError, AttributeError, OSError) as exc:
        parser.error(str(exc))
    print("Valid recipe settings. Geometry and file references remain unchecked.")
elif __name__ == "__main__":
    main()
