"""Blender background helper for stills, turntables and rigid exploded views."""
import argparse
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory


def validate(shot):
    if not isinstance(shot.get("revision"), str) or not shot["revision"].strip():
        raise ValueError("Supply the source revision")
    kind = shot["kind"]
    if kind not in ("still", "turntable", "explode"):
        raise ValueError("Choose still, turntable or explode")
    names = shot["subjects"]
    if not isinstance(names, list) or not names or any(not isinstance(n, str) or not n for n in names):
        raise ValueError("List the mesh object names to render")
    if len(set(names)) != len(names):
        raise ValueError("Duplicate subject")
    for key in ("width", "height", "fps", "frames", "samples"):
        n = shot[key]
        if type(n) is not int or n < 1:
            raise ValueError(f"Expected a positive integer for {key}")
    if shot["width"] % 2 or shot["height"] % 2:
        raise ValueError("Choose even pixel dimensions")
    if (kind == "still") != (shot["frames"] == 1):
        raise ValueError("Use one frame for a still and multiple frames for motion")
    for key in ("azimuth_deg", "elevation_deg", "mm_per_unit"):
        if type(shot[key]) not in (int, float) or not math.isfinite(shot[key]):
            raise ValueError(f"Non-finite {key}")
    if not 0 < shot["elevation_deg"] < 90 or shot["mm_per_unit"] <= 0:
        raise ValueError("Use a positive scale and an elevation between 0 and 90 degrees")
    offsets = shot.get("offsets_mm", {})
    if not isinstance(offsets, dict) or bool(offsets) != (kind == "explode"):
        raise ValueError("Supply offsets_mm only for an exploded view")
    for name, xyz in offsets.items():
        if (name not in names or not isinstance(xyz, list) or len(xyz) != 3
                or any(type(v) not in (float, int) or not math.isfinite(v) for v in xyz)):
            raise ValueError(f"Invalid world displacement for {name}")
    if offsets and not any(any(delta) for delta in offsets.values()):
        raise ValueError("Expected some movement")


def frame_size(low, high, shot):
    # Camera space extents of an axis-aligned envelope, also covering the end pose.
    x, y, z = (b-a for a, b in zip(low, high))
    a, e = map(math.radians, (shot["azimuth_deg"], shot["elevation_deg"]))
    if shot["kind"] == "turntable":
        width = depth = math.hypot(x, y)
    else:
        width = abs(x*math.cos(a)) + abs(y*math.sin(a))
        depth = abs(x*math.sin(a)) + abs(y*math.cos(a))
    height = depth * math.sin(e) + z * math.cos(e)
    aspect = shot["width"] / shot["height"]
    return 1.12 * max(width, height * aspect) / min(1.0, aspect)


def snapshot(bpy, scene, shot):
    from mathutils import Matrix, Vector
    graph = bpy.context.evaluated_depsgraph_get()
    low = Vector((math.inf,)*3)
    high = Vector((-math.inf,)*3)
    subjects = {}
    for name in shot["subjects"]:
        obj = bpy.context.view_layer.objects.get(name)
        if obj is None or obj.type != "MESH" or obj.hide_render or not obj.visible_get():
            raise ValueError(f"Expected a visible mesh in the active view layer: {name}")
        evaluated = obj.evaluated_get(graph)
        mesh = bpy.data.meshes.new_from_object(evaluated, depsgraph=graph)
        if not mesh.polygons:
            raise ValueError(f"No surface for {name}")
        for i, slot in enumerate(obj.material_slots):
            if i < len(mesh.materials) and slot.material:
                mesh.materials[i] = slot.material.original
        transform = Matrix.Scale(shot["mm_per_unit"], 4) @ evaluated.matrix_world
        mesh.transform(transform)
        if transform.determinant() < 0:
            mesh.flip_normals()
        mesh.update()
        clone = bpy.data.objects.new("View " + name, mesh)
        clone["part_id"] = name
        scene.collection.objects.link(clone)
        subjects[name] = clone
        delta = shot.get("offsets_mm", {}).get(name, [0, 0, 0])
        for v in mesh.vertices:
            for axis, value in enumerate(v.co):
                low[axis] = min(low[axis], value + min(0, delta[axis]))
                high[axis] = max(high[axis], value + max(0, delta[axis]))
    if not all(math.isfinite(v) for v in (*low, *high)) or (high-low).length < 1e-6:
        raise ValueError("Invalid geometry bounds")
    return subjects, low, high


def look(obj, target):
    obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()


def studio(bpy, scene, shot, low, high):
    from mathutils import Vector
    center = (high + low) / 2
    span = (high - low).length
    world = bpy.data.worlds.new("Soft studio")
    world.use_nodes = True
    world.node_tree.nodes.get("Background").inputs["Strength"].default_value = 0.38
    world.node_tree.nodes.get("Background").inputs["Color"].default_value = (0.75, 0.81, 0.9, 1)
    scene.world = world
    d = span * 25
    floor = bpy.data.meshes.new("Seamless")
    floor.from_pydata([(-d, -d, 0), (d, -d, 0), (d, d, 0), (-d, d, 0)], [], [[0, 1, 2, 3]])
    mat = bpy.data.materials.new("Studio floor")
    mat.use_nodes = True
    node = mat.node_tree.nodes.get("Principled BSDF")
    node.inputs["Base Color"].default_value = (0.22, 0.265, 0.295, 1)
    node.inputs["Roughness"].default_value = 0.72
    floor.materials.append(mat)
    stage = bpy.data.objects.new("Ground", floor)
    stage.location = (center.x, center.y, low.z - span*0.0001)
    scene.collection.objects.link(stage)

    def area(name, position, size, power, color):
        lamp = bpy.data.lights.new(name, "AREA")
        lamp.energy = power*span**2
        lamp.shape = "RECTANGLE"
        lamp.size, lamp.size_y = size[0]*span, size[1]*span
        lamp.color = color
        obj = bpy.data.objects.new(name, lamp)
        obj.location = center + Vector(position) * span
        look(obj, center)
        scene.collection.objects.link(obj)

    area("Softbox", (-0.95, -0.85, 1.5), (1.4, 1), 68, (1, 0.935, 0.85))
    area("Edge strip", (0.55, 1, 0.92), (1.3, 0.25), 58, (0.79, 0.9, 1))
    area("Bounce", (1.1, -0.55, 0.6), (1, 1.3), 15, (0.93, 0.96, 1))

    camera = bpy.data.cameras.new("Studio camera")
    camera.type = "ORTHO"
    camera.ortho_scale = frame_size(low, high, shot)
    camera.clip_start = span * 0.001
    camera.clip_end = span * 100
    obj = bpy.data.objects.new("Product camera", camera)
    scene.collection.objects.link(obj)
    a, e = map(math.radians, (shot["azimuth_deg"], shot["elevation_deg"]))
    obj.location = center + Vector((math.sin(a)*math.cos(e), -math.cos(a)*math.cos(e), math.sin(e))) * span*4
    look(obj, center)
    scene.camera = obj
    return center


def animate(bpy, scene, shot, subjects, center):
    from mathutils import Matrix
    if shot["kind"] == "turntable":
        pivot = bpy.data.objects.new("Turntable pivot", None)
        scene.collection.objects.link(pivot)
        pivot.location = center
        for obj in subjects.values():
            obj.parent = pivot
            obj.matrix_parent_inverse = Matrix.Translation(-center)
        pivot.keyframe_insert(data_path="rotation_euler", index=2, frame=1)
        pivot.rotation_euler.z = math.tau
        pivot.keyframe_insert(data_path="rotation_euler", index=2, frame=shot["frames"]+1)
        animation = pivot.animation_data
        strip = animation.action.layers[0].strips[0]
        for curve in strip.channelbag(animation.action_slot).fcurves:
            for key in curve.keyframe_points:
                key.interpolation = "LINEAR"
    elif shot["kind"] == "explode":
        for name, delta in shot["offsets_mm"].items():
            obj = subjects[name]
            obj.keyframe_insert(data_path="location", frame=1)
            obj.location = delta
            obj.keyframe_insert(data_path="location", frame=shot["frames"])
    scene.frame_set(1)


def run(bpy, recipe, out, setup_only):
    shot = json.loads(recipe.read_text(encoding="utf-8"))
    validate(shot)
    if out.exists() or not bpy.app.background or not bpy.data.filepath:
        raise ValueError("Open a saved .blend in background mode and supply a new output directory")
    source = bpy.context.scene
    revision = source.get("revision")
    if revision and revision != shot["revision"]:
        raise ValueError("Source and shot revisions differ")
    scene = bpy.data.scenes.new("Product studio")
    scene["revision"] = shot["revision"]
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = "MILLIMETERS"
    scene.render.engine = "CYCLES"
    scene.cycles.samples = shot["samples"]
    scene.cycles.max_bounces = 5
    scene.cycles.use_denoising = True
    scene.render.resolution_percentage = 100
    scene.render.resolution_x = shot["width"]
    scene.render.resolution_y = shot["height"]
    scene.render.fps = shot["fps"]
    scene.frame_start, scene.frame_end = 1, shot["frames"]
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.filepath = "//frames/"
    subjects, low, high = snapshot(bpy, scene, shot)
    center = studio(bpy, scene, shot, low, high)
    animate(bpy, scene, shot, subjects, center)
    out = out.resolve()
    out.mkdir(parents=True)
    info = {"source": Path(bpy.data.filepath).name, "source_frame": source.frame_current,
            "source_revision": revision, "blender": bpy.app.version_string, "shot": shot,
            "envelope_mm": [*low, *high], "frames_rendered": 0}
    # Move the studio into a clean workspace. Keep unrelated scenes and data out of the copy.
    with TemporaryDirectory() as tmp:
        library = str(Path(tmp) / "view.blend")
        label = scene.name
        bpy.data.libraries.write(library, {scene}, path_remap="ABSOLUTE")
        bpy.ops.wm.read_factory_settings(use_empty=True)
        empty = bpy.context.scene
        with bpy.data.libraries.load(library, link=False) as (_, selected):
            selected.scenes = [label]
        scene = selected.scenes[0]
        bpy.context.window.scene = scene
        bpy.data.scenes.remove(empty)
    scene.frame_set(1)
    scene.render.filepath = "//frames/"
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
            area.spaces.active.shading.color_type = "MATERIAL"
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "studio.blend"), compress=True)
    (out / "shot.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    if setup_only:
        return
    frames = out / "frames"
    frames.mkdir()
    for i in range(1, shot["frames"]+1):
        scene.frame_set(i)
        path = frames / f"{i:04d}.png"
        scene.render.filepath = str(path)
        bpy.ops.render.render(write_still=True, scene=scene.name)
        if not path.is_file() or not path.stat().st_size:
            raise RuntimeError(f"Missing rendered frame {i}")
    info["frames_rendered"] = shot["frames"]
    (out / "shot.json").write_text(json.dumps(info, indent=2), encoding="utf-8")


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
    import bpy
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("shot", type=Path)
    parser.add_argument("new_directory", type=Path)
    parser.add_argument("--setup-only", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    run(bpy, args.shot, args.new_directory, args.setup_only)
