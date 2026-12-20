"""Inspect the active Fusion design in its current state, without recompute or save."""
import json
from pathlib import Path


def describe(path, body):
    box = body.preciseBoundingBox
    return {
        "occurrence": path,
        "body": body.name,
        "solid": body.isSolid,
        "visible": body.isVisible,
        "bounds_mm": [10 * v for p in (box.minPoint, box.maxPoint) for v in p.asArray()],
        "volume_mm3": 1000 * body.volume if body.isSolid else None,
    }


def inventory(design, document_name):
    root = design.rootComponent
    bodies = [describe("(root)", b) for b in root.bRepBodies]
    for occ in root.allOccurrences:
        # Use occurrence proxies, already transformed into root coordinates.
        bodies.extend(describe(occ.fullPathName, b) for b in occ.bRepBodies)
    timeline = design.timeline
    states = {0: "healthy", 1: "warning", 2: "error", 3: "suppressed",
              4: "rolled_back", 5: "unknown"}
    exceptions = []
    for i in range(timeline.count if timeline else 0):
        item = timeline.item(i)
        state = states.get(item.healthState, "unknown")
        if state != "healthy":
            exceptions.append({"index": i, "name": item.name, "state": state,
                               "message": item.errorOrWarningMessage})
    return {
        "document": document_name,
        "scope": "Current B-Rep bodies including hidden references, root frame, no recompute",
        "bodies": bodies,
        "solid_count": sum(b["solid"] for b in bodies),
        "parameters": [{"name": p.name, "expression": p.expression, "unit": p.unit}
                       for p in design.userParameters],
        "timeline_count": timeline.count if timeline else None,
        "timeline_exceptions": exceptions,
    }


def run(context):
    import adsk.core as core
    import adsk.fusion as fusion

    app = core.Application.get()
    ui = app.userInterface
    design = fusion.Design.cast(app.activeProduct)
    if not design:
        ui.messageBox("Activate the intended design in the Design workspace.")
        return
    doc = app.activeDocument
    dialog = ui.createFileDialog()
    dialog.title = f"Inspect '{doc.name}' and save a NEW local JSON inventory"
    dialog.filter = "JSON (*.json)"
    dialog.initialFilename = "Fusion verification.json"
    if dialog.showSave() != core.DialogResults.DialogOK:
        return
    if app.activeDocument != doc:
        raise RuntimeError("The active document changed. Reselect the target.")
    report = inventory(design, doc.name)
    path = Path(dialog.filename)
    if path.suffix.lower() != ".json":
        raise ValueError("Choose a .json filename")
    with path.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2, allow_nan=False)
        stream.write("\n")
    ui.messageBox(f"Wrote {len(report['bodies'])} B-Rep records to {path}")
