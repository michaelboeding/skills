"""Screen planar STEP faces relative to a declared pull axis. Requires CadQuery for STEP."""
import argparse
import json
import math
from pathlib import Path


def unit(axis):
    length = math.hypot(*axis)
    if len(axis) != 3 or not math.isfinite(length) or length <= 0:
        raise ValueError("Expected a finite, nonzero XYZ vector")
    return tuple(x/length for x in axis)


def angle(normal, pull):
    cosine = sum(a*b for a, b in zip(unit(normal), unit(pull)))
    return math.degrees(math.asin(max(-1.0, min(1.0, cosine))))


def validate_limit(deg):
    if not 0 <= deg < 90:
        raise ValueError("Screening magnitude must be between 0 and 90 degrees, excluding 90")


def offset(height, old, new):
    if not math.isfinite(height) or height <= 0 or not -90 < old < 90 or not -90 < new < 90:
        raise ValueError("Expected positive height and signed angles strictly inside +/-90 degrees")
    return height * (math.tan(math.radians(new)) - math.tan(math.radians(old)))


def screen(path, pull, limit):
    import cadquery as cq

    axis = unit(pull)
    validate_limit(limit)
    solids = cq.importers.importStep(str(path)).solids().vals()
    if len(solids) != 1 or not solids[0].isValid():
        raise ValueError("Export one valid part solid per screen")
    records = []
    for index, face in enumerate(solids[0].Faces(), 1):
        row = {"index": index, "type": face.geomType(), "area_mm2": face.Area(),
               "centroid_mm": face.Center().toTuple(), "screen": "unassessed"}
        if row["type"] == "PLANE":
            signed = angle(face.normalAt().toTuple(), axis)
            row.update(normal_angle_deg=signed,
                       screen="below" if abs(signed) + 1e-9 < limit else "at_or_above")
        records.append(row)
    return {"file": path.name, "axis": axis, "threshold_deg": limit, "faces": records,
            "counts": {k: sum(r["screen"] == k for r in records)
                       for k in ("below", "at_or_above", "unassessed")},
            "limits": "Magnitude only. Assign tool sides, check occlusion and inspect curved faces separately."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    tasks = parser.add_subparsers(dest="task", required=True)
    scan = tasks.add_parser("step", help="inspect planar faces of a single-solid STEP")
    scan.add_argument("file", type=Path)
    scan.add_argument("--pull", nargs=3, type=float, required=True)
    scan.add_argument("--limit-deg", type=float, required=True)
    delta = tasks.add_parser("offset", help="calculate single-wall shift from a fixed neutral plane")
    delta.add_argument("--height-mm", type=float, required=True)
    delta.add_argument("--from-deg", type=float, required=True)
    delta.add_argument("--to-deg", type=float, required=True)
    args = parser.parse_args()
    try:
        if args.task == "step":
            report = screen(args.file, args.pull, args.limit_deg)
        else:
            report = {"shift_mm": offset(args.height_mm, args.from_deg, args.to_deg)}
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, allow_nan=False))
