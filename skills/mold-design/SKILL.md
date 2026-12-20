---
name: mold-design
description: Develop injection mold tooling concepts and CAD layouts for cores, cavities, parting surfaces, inserts, slides, gates, runners, vents, cooling and ejection. Use for the mold itself and its cycle, including tooling feasibility and toolmaker review.
---

# Mold Design

Identify the product revision that controls the tooling study. Keep the customer part and tool geometry separate. A concept can resolve a split or side action before detailed tooling inputs exist.

## Gather inputs

Reuse the part model, DFM findings, draw direction, resin grade and conditioning, shrinkage convention, surface requirements, target volume, tool life, cavity count and press constraints. Ask only for decisions that affect the requested work. If the request concerns changing a plastic part for moldability, use `injection-molding` when available.

## Lay out the tool

1. Read [references/tool-layout.md](references/tool-layout.md). Compare at least the practical split alternatives when direction is undecided. Explain which side retains the part, where marks can land and how every undercut clears.
2. In Fusion 360 derive or copy the controlled part into a separate tool design. Keep named components for the reference, compensated master, A and B inserts and moving elements. Use surface patches, Split Body and Combine with tools retained when appropriate. In another modeler use equivalent parting surfaces and boolean operations. Preserve the part coordinate frame and document any mold-frame transform.
3. For requested geometry, construct and inspect both halves, shutoffs, action envelopes and functional sections. Record gaps, overlaps, thin steel and release risks. Lay out a compatible feed, vent, thermal and ejection plan. Reserve space for fasteners, guides, fittings, service and removal.
4. Check motion in the actual assembly. Evaluate closed, opening, action withdrawal, ejection, return and reset configurations. Record sweep coverage, timing dependencies and unresolved collisions. Update the part design only when requested.

## Check a proposed sequence

Adapt [assets/cycle.json](assets/cycle.json) for discrete independent slides and run from this skill directory.

```bash
python3 scripts/check_motion.py assets/cycle.json
```

The standard-library helper checks declared event order and projected linear withdrawal against engagement plus allowance. Exit 1 flags a conflict and exit 2 invalid input. Use [the tool layout guide](references/tool-layout.md) to determine applicability. A sequence check cannot establish physical clearance or validate a machine program.

## Animate the tool in Blender

For a motion review, give each mold half, slide, lifter, pin group and molded part its own identity. Preserve the closed pose, origin, axes, stops and actual strokes. Key each event using the checked cycle and inspect the transitions at shutoffs, return and re-engagement. Use `engineering-visualization` for camera setup and delivery when available.

The generic exploded preset moves parts together. Use a custom timeline for a sequenced mold cycle. Distinguish explanatory timing from machine timing and return any suspected contact to the CAD motion or swept-volume check.

## Deliver to engineering

Use [assets/report-template.md](assets/report-template.md) for the tooling study. Include actual split and section views, a component and action register, revisioned CAD when built, cycle checks, toolmaker questions and trial acceptance criteria. Mark assumptions, unsupported press limits and any analysis pending. For formal reviews embed annotated views in an inspected PDF with editable source. Carry quote scope to `manufacturing-rfq` if requested. Keep steel release and press operation outside a concept study.
