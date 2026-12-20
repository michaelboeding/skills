---
name: injection-molding
description: Review or adapt plastic part geometry for injection molding and overmolding. Use for part DFM, draw direction, draft, wall thickness, ribs, bosses, side holes, undercuts, sink and warpage risks before committing to tooling.
---

# Injection Molding

Assess how the part fills, cools and releases while preserving its function. Keep part-level decisions separate from tool construction. For a request to design the actual core, cavity or moving steel use `mold-design` when available.

## Intake

Reuse the part revision, process, resin grade and fillers, material data, texture, volume, cosmetic surfaces, shutoff restrictions, datums, critical dimensions and supplier guidance. Identify the molded state versus secondary operations. With unknown resin or missing solids give a provisional review and identify the limits that need confirmation. Do not infer a molding rule from a print profile.

## Review the part

1. Read [references/part-dfm.md](references/part-dfm.md). Map the parting line and candidate pull vector in the part frame. Mark core and cavity faces, keep-off zones, visible seams and surfaces that must hold size. Compare another split if the first creates costly actions or a witness line on a seal.
2. In Fusion 360 use Inspect → Draft Analysis with the selected direction and threshold. Use section views through deep walls, rib roots, ports, snap hooks and boss clusters. In other tools use signed normal analysis, sections and release-path checks. Record evidence by location and view.
3. Check thickness transitions, draft at depth, trapped regions, tool access, knit lines, air traps, cooling asymmetry, ejection and material compatibility. Tie a proposed change to the dimension held fixed and its effect on fit. Keep supplier-dependent predictions conditional.
4. For requested edits, create a revision. Recheck inside clearance, outside envelope, seating, fastener alignment and pull after draft and radii. For a review alone preserve the input.

## Screen a STEP file

Run [scripts/draft_screen.py](scripts/draft_screen.py) from this directory. The first command uses CadQuery on one solid. The second uses only Python. Replace the example angles with limits for the chosen material and tool.

```bash
python3 scripts/draft_screen.py step /path/to/part.step --pull 0 0 1 --limit-deg 1
python3 scripts/draft_screen.py offset --height-mm 15.5 --from-deg 0 --to-deg 1
```

The screen returns face centroids and planar angles. A negative sign may simply indicate the opposite mold half. Curved faces are unassessed and a passing magnitude can still hide an undercut. The offset is for one wall relative to a fixed neutral plane. See the guide for interpretation.

## Show molding risks in Blender

For a requested review image, transfer the identified surfaces, split, pull axes and no-mark regions to a registered display mesh. Use `engineering-visualization` when available. For a draft overlay, use geometric face normals in the same frame as the pull vector. For a thickness map, use actual sampled section distances. Include units, legend, method and unassessed areas. Remap changed face IDs by verified geometry after tessellation.

Use Blender views to explain the risk. Confirm the critical faces, undercut withdrawal, thickness and required draft on the source model. Shading normals and artistic gradients cannot supply those measurements.

## Deliver the review

Use [assets/report-template.md](assets/report-template.md). For a full DFM report include annotated views, a feature register, material and supplier references, open decisions, the measured JSON and any changed CAD. Provide an illustrated PDF and editable source for a formal review, inspecting the rendered pages. Separate confirmed geometry issues from process hypotheses. Pass the selected revision, pull axes, proposed split, mark restrictions and remaining actions into tooling work.
