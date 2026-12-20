---
name: 3d-printing
description: Prepare existing CAD or meshes for physical prototypes, dimensional fit tests and print plates. Use for STL or 3MF exports, orientation, support access, mesh checks, slicer setup and printer-specific test plans.
---

# 3D Printing

Choose the smallest build that answers the user's question. A trial of one case and lid can resolve a fit issue before printing every variant.

## Intake

Identify the revision, test objective, selected parts, quantity, printer, process, material, nozzle or resolution, bed and available slicer. Reuse an existing project or supplied profile when it matches. With unknown equipment prepare verified geometry and a conditional setup plan. Keep printer-specific settings open.

## Prepare and check the parts

1. Preserve the master. In Fusion 360 use [Save As Mesh](https://help.autodesk.com/view/fusion360/ENU/?contextId=MESH-SAVE-AS-MESH) for the selected bodies or components. With other tools use the native tessellator or existing mesh. Confirm units using a known physical length. Give each part a stable ID and separate revisions for manufacturing and print-only changes.
2. Follow [references/print-checks.md](references/print-checks.md) for orientation, support and machine checks. For empty housings exclude electronics, reference bodies, fasteners, gauges and soft parts unless requested. Keep related test pairs identifiable.
3. For single-shell STL files use [scripts/check_stl.py](scripts/check_stl.py) with NumPy and trimesh. Supply the expected XYZ extents in the exported orientation and a justified mesh comparison tolerance. For example, from this skill directory use the synthetic tray at its design orientation.

```bash
python3 scripts/check_stl.py /path/to/StudyTray-P1.stl --expected-mm 80 48 18 --tolerance-mm 0.01
```

The check reports edge use, disconnected shells, winding, signed volume, degenerate and duplicate triangles, and size. Exit 1 flags a problem. It joins exactly coincident vertices in memory. It cannot prove the absence of self-intersections, internal voids, unsupported geometry or printer issues. For multi-shell objects and 3MF use the slicer and an appropriate geometry checker.

## Inspect or repair a mesh in Blender

Use Blender for a mesh-first prototype, sculpted shape or local repair. With `blender-modeling` available, capture the original mesh bounds and edge counts before cleanup. On a copy, inspect face orientation, non-manifold selections, disconnected islands and self-intersections. Identify intentional openings before filling holes. Record any merge distance in physical units. Protect bores, flat seals and mating edges from remeshing.

Export the evaluated print geometry with the intended modifiers and unit conversion. Reopen it, compare XYZ and a known interface, rerun the relevant mesh checks and confirm scale in the slicer. Report which changes belong only to the print copy.

## Deliver the trial

Use [assets/report-template.md](assets/report-template.md) for print and fit notes. Include separate meshes and, when the target slicer is available and requested, numbered 3MF projects grouped by material and build sequence. Reopen each saved project in the target slicer, verify settings and inspect layers. Distinguish a geometry-only 3MF from a configured project. Identify estimates and untested steps.

Give the measurement order, acceptance targets and which parameter to change if a fit fails. Keep compensation on a prototype copy. Preparing print files leaves physical printing and machine dispatch to a separate instruction.
