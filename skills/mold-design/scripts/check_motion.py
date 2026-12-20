"""Screen a proposed discrete tool cycle and projected straight slide withdrawal."""
import argparse
import json
import math
from pathlib import Path


def number(x):
    return type(x) in (int, float) and math.isfinite(x)


def vector(v):
    if not isinstance(v, list) or len(v) != 3 or not all(number(x) for x in v):
        raise ValueError("Expected three finite XYZ components")
    return v


def check(plan):
    if not plan.get("revision") or plan.get("units") != "mm":
        raise ValueError("Expected revision and mm")
    slides, problems = [], []
    events = ["open", "eject", "return_ejectors", "close"]
    before = list(zip(events, events[1:]))
    if not isinstance(plan.get("slides"), list):
        raise ValueError("Expected a list of slides")
    for s in plan["slides"]:
        name = s["id"]
        if not isinstance(name, str) or not name.strip() or ":" in name:
            raise ValueError("Invalid slide ID")
        axis, move = vector(s["release_axis"]), vector(s["travel_mm"])
        length = math.hypot(*axis)
        if not length or not math.isfinite(length):
            raise ValueError("Release axis must be nonzero")
        travel = sum((a / length) * v for a, v in zip(axis, move))
        depth, reserve = s["engagement_mm"], s["allowance_mm"]
        if not number(depth) or depth <= 0 or not number(reserve) or reserve < 0:
            raise ValueError("Invalid engagement or allowance")
        margin = travel - (depth + reserve)
        slides.append({"id": name, "projected_mm": travel, "margin_mm": margin})
        if margin < -1e-9:
            problems.append(f"{name} has insufficient projected withdrawal")
        pull, reset = "withdraw:" + name, "reset:" + name
        if pull in events or s["clear_before"] not in ("open", "eject"):
            raise ValueError("Duplicate slide or invalid clear_before")
        events.extend([pull, reset])
        before += [(pull, s["clear_before"]), ("return_ejectors", reset), (reset, "close")]
    sequence = plan["sequence"]
    if not isinstance(sequence, list) or sorted(sequence) != sorted(events):
        raise ValueError("Sequence must contain each declared event exactly once")
    for a, b in before:
        if sequence.index(a) >= sequence.index(b):
            problems.append(f"{a} must precede {b} in this cycle model")
    return {"revision": plan["revision"], "slides": slides, "problems": problems,
            "scope": "Declared sequence and linear projection only. No collision or control validation."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.plan.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))
    if result["problems"]:
        raise SystemExit(1)
