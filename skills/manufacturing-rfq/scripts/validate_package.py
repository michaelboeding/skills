"""Check a draft RFQ folder locally. Only explicitly listed regular files are read."""
import argparse
import csv
import hashlib
import json
from pathlib import Path


def local_file(root, name):
    fields = name.split("/")
    if (any(not f or f.startswith(".") for f in fields) or "\\" in name or ":" in name
            or any(ord(c) < 32 for c in name)):
        raise ValueError(f"Use a visible relative path with forward slashes: {name!r}")
    path = root
    for entry in fields:
        path = path / entry
        if path.is_symlink():
            raise ValueError(f"Linked file or directory: {name}")
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing or empty file: {name}")
    return path


def rows(root, filename, required):
    with local_file(root, filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        headers = reader.fieldnames or []
        if not set(required).issubset(headers) or len(headers) != len(set(headers)):
            raise ValueError(f"Check headers in {filename}. Required: {', '.join(required)}")
        result = []
        for row in reader:
            if None in row or any(not (row.get(k) or "").strip() for k in required):
                raise ValueError(f"Check {filename} line {reader.line_num}")
            result.append({k: row[k].strip() for k in required})
        if not result:
            raise ValueError(f"No entries in {filename}")
        return result


def file_info(path):
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return {"bytes": path.stat().st_size, "sha256": digest.hexdigest()}


def validate(root):
    root = Path(root).resolve(strict=True)
    parts = rows(root, "parts.csv", ("part_id", "revision", "qty_per_assembly", "process", "material"))
    files = rows(root, "attachments.csv", ("part_id", "revision", "role", "file"))
    revisions = {}
    for part in parts:
        name = part["part_id"]
        qty = part["qty_per_assembly"]
        if name in revisions or not qty.isascii() or not qty.isdigit() or int(qty) < 1:
            raise ValueError("Duplicate part or invalid integer quantity: " + name)
        revisions[name] = part["revision"]
    seen, covered, inventory = set(), set(), {}
    for row in files:
        name, filename = row["part_id"], row["file"]
        if revisions.get(name) != row["revision"]:
            raise ValueError("Unknown part or revision mismatch: " + name)
        key = (name, filename)
        if key in seen:
            raise ValueError("Duplicate attachment for " + name + ": " + filename)
        seen.add(key)
        covered.add(name)
        if filename not in inventory:
            inventory[filename] = file_info(local_file(root, filename))
    missing = sorted(set(revisions) - covered)
    if missing:
        raise ValueError("No attachment listed for " + ", ".join(missing))
    return {"scope": "Draft only. Checks file presence and declared part revisions.",
            "parts": parts, "attachments": files, "files": inventory}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    try:
        result = validate(args.folder)
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
