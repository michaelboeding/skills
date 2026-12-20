---
name: mechanical-design
description: Create or revise dimensioned mechanical parts, fixtures and assemblies in Fusion 360 or another CAD system. Use for parametric modeling, fit and fastening decisions, editable CAD, native archives and STEP handoffs.
---

# Mechanical Design

Start with the existing design when one exists. Use Fusion 360 by default for a new model, honor a requested tool or native project, and keep dimensions, interfaces and evidence portable.

## Establish the revision

- Reuse the brief, drawings, CAD, measurements and prior checks. Identify the correct document, variant, revision, component path and local frame. Ask one focused question if ambiguity would change the part or invalidate a fit.
- Record the datum scheme, units, allowed envelope, loads and support points, motion, assembly order, environment, material and manufacturing intent as far as known. Separate measurements, supplier limits, design choices and unresolved assumptions. Preserve the source and work in a named revision.
- For comparative work, use a common baseline and camera. Keep the preferred variant separate from experiments. Identify any purchased part represented only by a bounding envelope.

## Model the change

Read [the CAD workflow](references/cad-workflow.md) for the selected tool and verification path. Pick the simplest model that resolves the question.

1. Define the interfaces first. Give driving dimensions names, units and owner parts. Derive mating features from common datums and specify per-side versus total allowances. Freeze protected faces, hole centers, seam locations and mating references before local edits.
2. Build major volumes and cutouts, then fastening features, ribs, reliefs, draft and edge finishes in a stable order. Decide where the neutral plane belongs before draft changes a fit. Keep purchased components separate from manufactured bodies. Distinguish installed instances from unique part numbers.
3. For mechanisms, trace the load path through joints to supports. Specify intended degrees of freedom, stops and access for installation and removal. Check thread form, insert engagement, edge distance and tool clearance against actual hardware data. Label simplified threads and model envelopes.
4. Regenerate and inspect the result. Sample a meaningful alternate parameter value on a copy when editability matters. Compare protected geometry and section the limiting interface. Recheck insertion and removal, including near the start and end of motion.

## Blender form studies

Use Blender for freeform grips, sculpted transitions, procedural detail and visual variants. Keep a named CAD reference and an editable study in separate collections. Check units, two landmarks and handedness before fitting the surfaces. With `blender-modeling` available, compare evaluated bounds against the source. Return approved profiles, section planes and offsets to the design owner.

For dimension-controlled parts, rebuild the selected surfaces in Fusion 360 or the original CAD tool. Recheck mating faces, tolerances, wall sections and motion on that revision. For a mesh-only concept or print, retain the editable `.blend` and verify the actual exported mesh.

## Run a portable example

To adapt the rectangular tray example, copy [the millimetre recipe](assets/tray.json) and change its part ID, revision and driving values. [TrayStudy](scripts/TrayStudy/TrayStudy.py) runs inside Fusion or via CadQuery. Its scope is one open, square-cornered tray. Add real interfaces and process features for an actual product.

```bash
python3 scripts/TrayStudy/TrayStudy.py assets/tray.json /path/to/new-study
python3 scripts/inspect_step.py /path/to/new-study/StudyTray-P1.step
```

Run these commands from this skill folder in an environment with CadQuery. For Fusion, follow the [native script instructions](references/cad-workflow.md). With no CAD access, deliver dimensioned instructions or editable source and identify the unbuilt model and unverified checks.

## Deliver

For a full build use [the revision template](assets/report-template.md) for `Start here.md`. Include the editable master or reproducible source, requested native and neutral exports, a parts list and `Verification.json` with actual checks. Show a section or matching comparison views from geometry when useful. Give concise deltas for a small edit. Mark missing exports and distinguish an imported solid from a native feature history.

Optional follow-ups include `enclosure-design` for packaging, `3d-printing` for prototypes, `mechanical-review` for an independent check and `injection-molding` for plastic part DFM. Pass the revision, pose, files, protected interfaces and unresolved limits. This skill works on its own.
