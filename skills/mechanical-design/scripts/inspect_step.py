"""Reopen a local STEP file via CadQuery and report individual solid measurements."""
import argparse
import json
from pathlib import Path


def inspect_step(path):
    import cadquery as cq

    model = cq.importers.importStep(str(path))
    records = []
    for index, solid in enumerate(model.solids().vals(), 1):
        box = solid.BoundingBox()
        records.append({
            "index": index, "valid": solid.isValid(), "volume_mm3": solid.Volume(),
            "bounds_mm": [box.xmin, box.ymin, box.zmin, box.xmax, box.ymax, box.zmax],
        })
    return {"file": path.name, "cadquery": cq.__version__, "solid_count": len(records),
            "solids": records, "scope": "Imported solids only, no BOM or timeline"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", type=Path)
    args = parser.parse_args()
    result = inspect_step(args.step)
    print(json.dumps(result, indent=2, allow_nan=False))
    if not result["solids"] or any(not s["valid"] or s["volume_mm3"] <= 0 for s in result["solids"]):
        raise SystemExit(1)
