"""Compare supplied design judgments while keeping feasibility separate from preferences."""
import argparse
import json
import math
from pathlib import Path


def compare(brief):
    gates, weights, concepts = brief["requirements"], brief["weights"], brief["concepts"]
    if (not isinstance(gates, list) or not gates or not all(isinstance(g, str) and g.strip() for g in gates)
            or len(set(gates)) != len(gates)):
        raise ValueError("Provide unique requirements")
    if not isinstance(weights, dict) or not weights or not all(
        k.strip() and type(v) in (int, float) and math.isfinite(v) and v > 0 for k, v in weights.items()
    ):
        raise ValueError("Expected positive weights")
    if not isinstance(concepts, list) or len(concepts) < 2:
        raise ValueError("Compare at least two supplied concepts")
    seen, rows = set(), []
    for concept in concepts:
        name, checks, ratings = concept["id"], concept["checks"], concept["ratings"]
        if not name.strip() or name in seen:
            raise ValueError("Concept IDs must be distinct")
        seen.add(name)
        if set(checks) != set(gates) or set(ratings) != set(weights):
            raise ValueError("Use the same requirements and criteria for every concept")
        failed, unknown, unrated = [], [], []
        for key in gates:
            row = checks[key]
            if not row["basis"].strip() or row["state"] not in ("pass", "fail", "open"):
                raise ValueError(f"Missing basis or invalid state for {name} / {key}")
            if row["state"] == "fail":
                failed.append(key)
            elif row["state"] == "open":
                unknown.append(key)
        total = 0
        for key, weight in weights.items():
            item = ratings[key]
            score = item["score"]
            if not item["basis"].strip():
                raise ValueError("Each rating needs a reason")
            if score is None:
                unrated.append(key)
            elif type(score) is not int or not 1 <= score <= 5:
                raise ValueError("Supply an integer from 1 to 5 or null for unknown")
            else:
                total += weight * score
        eligible = not (failed or unknown or unrated)
        rows.append({"id": name, "failed": failed, "open": unknown, "unrated": unrated,
                     "preference_out_of_5": round(total / sum(weights.values()), 3) if eligible else None})
    ranked = [r for r in rows if r["preference_out_of_5"] is not None]
    best = max((r["preference_out_of_5"] for r in ranked), default=None)
    return {"concepts": rows, "leading_ids": [r["id"] for r in ranked if r["preference_out_of_5"] == best],
            "scope": "Ranks supplied judgments only. Preserve ties and investigate open requirements."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(json.loads(args.brief.read_text(encoding="utf-8"))), indent=2))
    except (OSError, KeyError, AttributeError, ValueError, TypeError) as exc:
        parser.error(str(exc))
