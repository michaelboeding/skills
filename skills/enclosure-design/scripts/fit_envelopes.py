"""Compare worst-case axis-aligned component extents to rectangular usable space in mm."""
import argparse
import json
import math
from pathlib import Path


def vector(row, key):
    values = row.get(key)
    if not isinstance(values, list) or len(values) != 3 or not all(
        type(v) in (int, float) and math.isfinite(v) for v in values
    ):
        raise ValueError(f"Expected three finite coordinates for {key}")
    return values


def check(data):
    if data.get("units") != "mm" or not data.get("revision") or not data.get("items"):
        raise ValueError("Expected revision, mm and at least one item")
    low, high = vector(data, "inside_min"), vector(data, "inside_max")
    if any(a >= b for a, b in zip(low, high)):
        raise ValueError("Empty usable space")
    seen, results = set(), []
    for item in data["items"]:
        name = item.get("id")
        if not isinstance(name, str) or not name.strip() or name in seen:
            raise ValueError("Expected unique IDs")
        seen.add(name)
        lo, hi = vector(item, "extent_min"), vector(item, "extent_max")
        required_lo, required_hi = vector(item, "need_min"), vector(item, "need_max")
        if any(a >= b for a, b in zip(lo, hi)) or min(required_lo + required_hi) < 0:
            raise ValueError("Invalid extents or negative allowance for " + name)
        for axis in range(3):
            for side, gap, need in [("-", lo[axis]-low[axis], required_lo[axis]),
                                    ("+", high[axis]-hi[axis], required_hi[axis])]:
                margin = round(gap - need, 9)
                results.append({"id": name, "face": side + "XYZ"[axis],
                                "gap_mm": round(gap, 9), "required_mm": need,
                                "margin_mm": margin, "below_limit": margin < 0})
    return {"revision": data["revision"], "scope": "items vs box only",
            "faces": sorted(results, key=lambda r: r["margin_mm"])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(encoding="utf-8")))
    except (ValueError, TypeError, AttributeError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))
    if any(row["below_limit"] for row in result["faces"]):
        raise SystemExit(1)
