---
name: blender-modeling
description: Create and revise editable Blender product models, procedural shapes and organic surfaces, or bring CAD meshes into a scale-checked scene. Use for .blend files, Blender Python, modifiers, mesh inspection and design studies that preserve mechanical references.
---

# Blender Modeling

Use Blender for shape development, mesh work and visual models. Choose the tool that owns each feature. Keep precise interfaces tied to the original CAD or drawing when it controls manufacture. Honor an existing Blender master or a mesh-only prototype request.

## Intake and setup

Identify the target revision, editable source, units, axes, variant, protected surfaces and output. Check for a Blender integration or local executable. Use an independent working file. When an imported model is involved, read [references/cad-exchange.md](references/cad-exchange.md) before transforming geometry.

## Build or revise

1. For a new concept, establish the main volumes, silhouette, control centers and part boundaries. For a CAD study, retain the source mesh and create a separate variant. For an existing scene preserve object names, origins, local axes, parenting, constraints, materials, animation and unmodified collections.
2. Keep separate objects for parts that move, change finish or need a distinct ID. Use curves and section profiles for organic sweeps, a clean control cage with subdivision for sculpted forms, or Geometry Nodes for repeated detail. Expose the dimensions that should remain editable. Keep destructive cleanup on a copy.
3. Check the evaluated mesh after modifiers, including the effect of object scale. Compare reference landmarks and the silhouette before and after. Inspect normals and intersections and distinguish deliberate open surfaces from faults. Keep visual rounds and textures separate from functional wall, seal and fastener changes.
4. Save a revisioned `.blend`, reopen it and verify the active variant, scale, required assets and part IDs. For requested manufacturing edits, rebuild critical geometry in the selected CAD system and repeat the fit checks. For a mesh deliverable, check its actual exported file.

## Run the included Blender example

Run [scripts/product_scene.py](scripts/product_scene.py) from this skill folder with Blender 4.5. On macOS substitute `/Applications/Blender.app/Contents/MacOS/Blender` for `blender` when needed. Use new output directories.

To check recipe fields without opening Blender, run `python3 scripts/product_scene.py --check assets/field-dial.json`. Check actual part geometry and file references separately.

```bash
blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python scripts/product_scene.py -- --build assets/field-dial.json --out study
blender -b --factory-startup --disable-autoexec study/product.blend --python-exit-code 1 --python scripts/product_scene.py -- --inspect --mm-per-unit 1 --out reopened
```

[Field dial](assets/field-dial.json) builds an original appearance model from editable rounded slabs, discs and materials. [CAD import](assets/cad-import.json) instead accepts individual, pre-positioned millimetre STL files. Copy the recipe beside the referenced STL and replace the expected bounds with measurements from that revision. The script checks world bounds and reports edge diagnostics. It creates neither a solid CAD feature history nor a complete print audit.

## Deliver

Use [assets/report-template.md](assets/report-template.md) for a model handoff. Include the editable source, recipe or build script when applicable, relevant inspection data and requested exchange files. For studio renders or motion, pass the scene, frame, exact part IDs and scale to `engineering-visualization` when available. If Blender is unavailable, deliver the supported source or alternate model and identify anything unbuilt or unverified.
