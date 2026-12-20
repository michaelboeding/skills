"""Inspect one single-shell STL in its exported orientation. No repairs or writes."""
import argparse
import json
import math
from pathlib import Path

import numpy as np
import trimesh


def inspect_mesh(mesh, expected, tolerance):
    if len(expected) != 3 or not all(math.isfinite(v) and v > 0 for v in expected):
        raise ValueError("Expected three positive lengths in mm")
    if not math.isfinite(tolerance) or tolerance < 0:
        raise ValueError("Expected a nonnegative comparison tolerance in mm")
    if mesh.is_empty or not np.isfinite(mesh.vertices).all():
        raise ValueError("Empty mesh or non-finite coordinates")
    # STL repeats vertices for each facet. Weld exact coordinates without repairing faces.
    vertices, inverse = np.unique(mesh.vertices, axis=0, return_inverse=True)
    faces = inverse.reshape(-1)[mesh.faces]
    welded = trimesh.Trimesh(vertices=vertices, faces=faces, process=False)
    counts = np.bincount(welded.edges_unique_inverse.reshape(-1))
    duplicate_count = len(faces) - len(np.unique(np.sort(faces, axis=1), axis=0))
    spans = welded.extents.tolist()
    checks = {
        "boundary_edges": int(np.sum(counts == 1)),
        "overused_edges": int(np.sum(counts > 2)),
        "zero_area_faces": int(np.sum(welded.area_faces <= 0)),
        "duplicate_faces": duplicate_count,
        "consistent_winding": bool(welded.is_winding_consistent),
        "shells": len(trimesh.graph.connected_components(
            welded.face_adjacency, nodes=np.arange(len(faces)), min_len=1)),
        "signed_volume_mm3": float(welded.volume),
        "within_size_tolerance": all(abs(a-b) <= tolerance + 1e-9 for a, b in zip(spans, expected)),
    }
    problems = [k for k in ("boundary_edges", "overused_edges", "zero_area_faces", "duplicate_faces")
                if checks[k] != 0]
    problems += [k for k in ("consistent_winding", "within_size_tolerance") if not checks[k]]
    if checks["shells"] != 1:
        problems.append("shells")
    if checks["signed_volume_mm3"] <= 0:
        problems.append("signed_volume_mm3")
    return {"measured_xyz_mm": spans, "expected_xyz_mm": list(expected), "tolerance_mm": tolerance,
            "faces": len(faces), "checks": checks, "problems": problems}


def inspect_stl(path, expected, tolerance):
    if path.suffix.lower() != ".stl":
        raise ValueError("Expected STL geometry")
    mesh = trimesh.load_mesh(str(path), file_type="stl", process=False)
    return {"file": path.name, **inspect_mesh(mesh, expected, tolerance)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stl", type=Path)
    parser.add_argument("--expected-mm", nargs=3, type=float, required=True, metavar=("X", "Y", "Z"))
    parser.add_argument("--tolerance-mm", type=float, required=True)
    args = parser.parse_args()
    try:
        report = inspect_stl(args.stl, args.expected_mm, args.tolerance_mm)
    except (OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, allow_nan=False))
    if report["problems"]:
        raise SystemExit(1)
