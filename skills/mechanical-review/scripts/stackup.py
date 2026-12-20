"""Bound one linear signed dimension chain under independent interval extremes."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path


def number(value):
    try:
        n = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"Invalid dimension {value!r}") from exc
    if not n.is_finite():
        raise ValueError("Dimensions must be finite")
    return n


def stack(rows, minimum=None, maximum=None):
    minimum = number(minimum) if minimum is not None else None
    maximum = number(maximum) if maximum is not None else None
    if minimum is not None and maximum is not None and minimum > maximum:
        raise ValueError("Reversed acceptance limits")
    lo = nominal = hi = Decimal(0)
    seen = set()
    contributions = []
    for row in rows:
        name = (row.get("id") or "").strip()
        if not name or name in seen or row.get("sign") not in ("+", "-"):
            raise ValueError("Every term needs a unique ID and a + or - sign")
        seen.add(name)
        a, center, b = (number(row.get(k)) for k in ("min_mm", "nominal_mm", "max_mm"))
        if not a <= center <= b:
            raise ValueError("Inconsistent limits for " + name)
        if row["sign"] == "-":
            a, center, b = -b, -center, -a
        lo, nominal, hi = lo+a, nominal+center, hi+b
        contributions.append({"id": name, "signed_min_mm": str(a), "signed_max_mm": str(b)})
    if not seen:
        raise ValueError("Empty dimension chain")
    margins = {}
    if minimum is not None:
        margins["lower"] = lo - minimum
    if maximum is not None:
        margins["upper"] = maximum - hi
    return {"min_mm": str(lo), "nominal_mm": str(nominal), "max_mm": str(hi),
            "margin_mm": {k: str(v) for k, v in margins.items()},
            "outside_limits": any(v < 0 for v in margins.values()) if margins else None,
            "terms": contributions}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--min-mm")
    parser.add_argument("--max-mm")
    args = parser.parse_args()
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as fh:
            result = stack(csv.DictReader(fh), args.min_mm, args.max_mm)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    if result["outside_limits"]:
        raise SystemExit(1)
