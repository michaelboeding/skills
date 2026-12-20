# Engineering workflow

## Pick the shortest useful path

- **New product** — Interview, five perspectives, spec and requested visuals. Continue into physical design only when it serves the brief.
- **Appearance concepts** — Start with `industrial-design`. Preserve hard points and explore meaningfully different forms. Use `blender-modeling` for an editable study and `engineering-visualization` for matched views when requested. Bring only the chosen geometry back to CAD.
- **Existing product to video** — Keep the exact revision. With a suitable Blender scene go straight to `engineering-visualization`. For a Fusion or other CAD assembly export positioned meshes, then use `blender-modeling` to check pose and scale before presentation. Choose an orbit, illustrative explosion or verified motion replay to match the question.
- **New electronics housing** — Establish component placement and keepouts with `enclosure-design`, build the shared master with `mechanical-design`, then rerun fit and service checks on that model. Avoid two competing assemblies.
- **Prototype** — Review the limiting fit before committing material. Use `3d-printing` for the selected tray and cover or test coupon. Bring measured results back into `mechanical-review`. Keep printer compensation separate from molded dimensions.
- **Production** — Feed part-level molding requirements into design early. After functional changes, repeat `injection-molding` and the affected fit checks. Use `mold-design` when the scope includes physical tooling. A tooling quotation may precede detailed mold design. An unresolved production issue belongs in the draft RFQ as an explicit exception.
- **Review or quote only** — Work from the supplied revision. Preserve the input, identify missing evidence and stop at the requested decision.

## Hand off the same revision

Reuse the brief rather than re-interviewing the user at each stage. Pass these facts inline or in an existing project record.

| Record | Minimum useful information |
|---|---|
| Identity | Product and part IDs, source revision, working revision, variant, intended decision |
| Authority | Native file or parametric source, controlled drawings, input measurements, precedence and conflicts |
| Geometry | Units, frame, pose, named parameters, protected interfaces, actual vs reference bodies |
| Evidence | Requirement, method, observed value, unit, criterion, status, source and coverage |
| Pending work | Open assumptions, blockers, next test and receiving stage |

For Fusion use [the CAD workflow](../../mechanical-design/references/cad-workflow.md) when available. Avoid multiple writers on one tab. A change to the master invalidates dependent exports, sections, print plates, calculations and quotes that used the changed geometry. Regenerate or flag each affected item. Reopen the final native and neutral files separately when possible. Retain editable code and its inputs when feature history lives outside the model.

## Keep Blender and CAD aligned

For a mesh exchange follow [the Blender guide](../../blender-modeling/references/cad-exchange.md) when available. Pass the source and visual revisions, units and axes, frame, part-to-object mapping, approved materials, protected landmarks, camera and any intentional presentation offsets. Keep the assembled baseline separate from exploded or cutaway copies.

For an approved exterior, send the critical sections and surface targets back to `mechanical-design` or `enclosure-design`. Recheck them in the authoring tool. Keep generated media and rendered effects distinct from measured results. A rendering request alone does not authorize a change to the design.

## Package a full revision

Use a named revision folder. Put the selected design first in `Start here.md`, then changes, operating limits, file map and outstanding physical or supplier tests. Keep superseded alternatives separate. Include only applicable assets.

- Native master, STEP assembly, individual manufacturing bodies and reproducible build sources.
- Requested Blender studies, shot settings, renders and video with visual-only edits identified. For a video, verify the encoded frames, timing and playback.
- Labeled assembled, cutaway, exploded or matching before/after views from that revision.
- `Parts list.csv`, `Critical dimensions.csv`, source register and `Verification.json` with actual measurements, failed checks and untested scope.
- Numbered prototypes by material, their slicer status, and fit instructions when requested.
- Illustrated engineering review with editable source, decision table and explicit owner or acceptance test for open risks. Use real CAD evidence. Check rendered pages.
- A separate supplier draft containing only reviewed, intended files. Before emailing present the exact recipients, message and attachments and wait for approval.

An editable solid, a parametric feature tree, a generated illustration, a geometric check and a physical test each establish different things. Describe precisely which are available.
