"""One tray recipe, two CAD hosts. Run from Fusion or call the CadQuery CLI."""
import argparse
import json
import math
import re
from pathlib import Path


def read_recipe(path):
    recipe = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(recipe, dict) or recipe.get("units") != "mm":
        raise ValueError("Expected a tray recipe in mm")
    for key in ("part", "revision"):
        token = recipe.get(key)
        if not isinstance(token, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", token):
            raise ValueError("Use a simple identifier for " + key)
    dims = recipe.get("parameters")
    keys = ("trayLength", "trayWidth", "trayHeight", "wallSize", "baseSize")
    if not isinstance(dims, dict) or set(dims) != set(keys):
        raise ValueError("Expected " + ", ".join(keys))
    for key, value in dims.items():
        if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
            raise ValueError("Invalid positive dimension for " + key)
    length, width, height, wall, base = (dims[key] for key in keys)
    if min(length, width) <= 2 * wall or height <= base:
        raise ValueError("Walls or floor consume the cavity")
    return recipe["part"] + "-" + recipe["revision"], dims


def check_geometry(dims, bounds, volume):
    length, width, height = (dims["tray" + n] for n in ("Length", "Width", "Height"))
    wall, base = dims["wallSize"], dims["baseSize"]
    expected = length * width * height - (length-2*wall) * (width-2*wall) * (height-base)
    target = (0, 0, 0, length, width, height)
    if len(bounds) != 6 or not all(math.isclose(x, y, abs_tol=1e-5) for x, y in zip(bounds, target)):
        raise ValueError("Unexpected tray bounds (mm): " + repr(bounds))
    if not math.isclose(volume, expected, rel_tol=1e-5):
        raise ValueError("Unexpected tray volume (mm^3): " + str(volume))
    return {"bounds_mm": bounds, "volume_mm3": volume, "expected_volume_mm3": expected}


def solid_check(model, dims):
    solids = model.solids().vals()
    if len(solids) != 1 or not solids[0].isValid():
        raise ValueError("Expected one valid solid")
    box = solids[0].BoundingBox()
    bounds = [box.xmin, box.ymin, box.zmin, box.xmax, box.ymax, box.zmax]
    return check_geometry(dims, bounds, solids[0].Volume())


def build_cadquery(path, out):
    import cadquery as cq

    part, dims = read_recipe(path)
    length, width, height = (dims["tray" + n] for n in ("Length", "Width", "Height"))
    wall, base = dims["wallSize"], dims["baseSize"]
    block = cq.Workplane("XY").box(length, width, height, centered=False)
    cutter = cq.Workplane("XY", origin=(wall, wall, base)).box(
        length - 2*wall, width - 2*wall, height, centered=False
    )
    tray = block.cut(cutter)
    checks = {"id": part, "parameters_mm": dims, "cadquery": cq.__version__,
              "source": solid_check(tray, dims)}
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    step = out / (part + ".step")
    cq.exporters.export(tray, str(step))
    checks["step_readback"] = solid_check(cq.importers.importStep(str(step)), dims)
    cq.exporters.export(tray, str(out / (part + ".stl")))
    checks["stl"] = "mm, exported only"
    (out / "Verification.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
    return checks


def build_fusion(app, path):
    import adsk.core as core
    import adsk.fusion as fusion

    part, dims = read_recipe(path)
    doc = app.documents.add(core.DocumentTypes.FusionDesignDocumentType)
    if not doc or doc != app.activeDocument:
        raise RuntimeError("New document is not active")
    design = fusion.Design.cast(app.activeProduct)
    if not design or design.designType != fusion.DesignTypes.ParametricDesignType:
        raise RuntimeError("Use a new parametric design with solid modeling enabled")
    root = design.rootComponent
    if root.bRepBodies.count or root.occurrences.count or design.timeline.count:
        raise RuntimeError("Expected an empty design")
    value = core.ValueInput.createByString
    point = core.Point3D.create
    for name, amount in dims.items():
        design.userParameters.add(name, value(f"{amount} mm"), "mm", part)

    def rectangle(plane, inset):
        # Seed sketch coordinates are in cm. Driving dimensions use named expressions.
        sketch = root.sketches.add(plane)
        edge = dims["wallSize"] / 10 if inset else 0
        x, y = dims["trayLength"] / 10 - edge, dims["trayWidth"] / 10 - edge
        start = point(edge, edge, 0) if inset else sketch.originPoint
        lines = sketch.sketchCurves.sketchLines.addTwoPointRectangle(start, point(x, y, 0))
        horiz = fusion.DimensionOrientations.HorizontalDimensionOrientation
        vert = fusion.DimensionOrientations.VerticalDimensionOrientation
        add = sketch.sketchDimensions.addDistanceDimension
        if not lines or lines.count != 4:
            raise RuntimeError("Could not construct the rectangle")
        if inset:
            corners = [p for line in lines for p in (line.startSketchPoint, line.endSketchPoint)]
            corner = min(corners, key=lambda p: p.geometry.x + p.geometry.y)
            add(sketch.originPoint, corner, horiz, point(edge/2, -1, 0)).parameter.expression = "wallSize"
            add(sketch.originPoint, corner, vert, point(-1, edge/2, 0)).parameter.expression = "wallSize"
        constrained = set()
        for line in lines:
            a, b = line.startSketchPoint, line.endSketchPoint
            along_x = abs(a.geometry.x - b.geometry.x) > abs(a.geometry.y - b.geometry.y)
            if along_x in constrained:
                continue
            constrained.add(along_x)
            axis, label = (horiz, point(x/2, y+1, 0)) if along_x else (vert, point(x+1, y/2, 0))
            expr = "trayLength" if along_x else "trayWidth"
            add(a, b, axis, label).parameter.expression = expr + (" - 2 * wallSize" if inset else "")
        if sketch.profiles.count != 1 or not sketch.isFullyConstrained:
            raise RuntimeError("Expected one fully constrained rectangular profile")
        return sketch.profiles.item(0)

    extrudes = root.features.extrudeFeatures
    op = fusion.FeatureOperations
    outer = rectangle(root.xYConstructionPlane, False)
    extrudes.addSimple(outer, value("trayHeight"), op.NewBodyFeatureOperation)
    plane_input = root.constructionPlanes.createInput()
    if not plane_input.setByOffset(root.xYConstructionPlane, value("baseSize")):
        raise RuntimeError("Could not define floor plane")
    inner = rectangle(root.constructionPlanes.add(plane_input), True)
    extrudes.addSimple(inner, value("trayHeight"), op.CutFeatureOperation)
    if not design.computeAll() or root.bRepBodies.count != 1:
        raise RuntimeError("Expected one recomputed tray")
    for i in range(design.timeline.count):
        item = design.timeline.item(i)
        if item.healthState != fusion.FeatureHealthStates.HealthyFeatureHealthState:
            raise RuntimeError(f"Inspect timeline item {i} before export")
    body = root.bRepBodies.item(0)
    body.name = part
    box = body.preciseBoundingBox
    bounds = [v * 10 for p in (box.minPoint, box.maxPoint) for v in p.asArray()]
    return check_geometry(dims, bounds, body.volume * 1000)


def run(context):
    import adsk.core as core

    app = core.Application.get()
    ui = app.userInterface
    dialog = ui.createFileDialog()
    dialog.title = "Choose a tray recipe to build in a NEW unsaved design"
    dialog.filter = "Tray recipe (*.json);;All files (*.*)"
    if dialog.showOpen() == core.DialogResults.DialogOK:
        try:
            result = build_fusion(app, dialog.filename)
        except Exception as exc:
            ui.messageBox(f"Tray incomplete. Inspect any new unsaved tab.\n{exc}")
            raise
        ui.messageBox("New unsaved tray. Check the model before saving.\n" + json.dumps(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build an open tray with CadQuery, in mm")
    parser.add_argument("recipe", type=Path)
    parser.add_argument("new_directory", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(build_cadquery(args.recipe, args.new_directory), indent=2))
    except (OSError, ValueError, ImportError) as exc:
        parser.error(str(exc))
