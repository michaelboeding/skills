---
name: enclosure-design
description: Design or revise electronics housings, PCB trays, battery compartments, lids, cable entries, seals and flexible skins. Use for component placement, keepouts, connector access and serviceable enclosure CAD in Fusion 360 or another modeler.
---

# Enclosure Design

Start from installed hardware and the way it gets into and out of the housing. Preserve the requested exterior, board revision and mounting datums wherever they are fixed.

## Intake

Use the existing design, drawings, board STEP, measured components and prior notes first. Identify the variant, units, coordinate frame, fixed edges, connector directions, environment and prototype or production process. Ask about a missing datum or part only when it changes the design. Mark provisional envelopes with their origin and uncertainty.

## Package the assembly

1. Follow [the interface checks](references/interface-checks.md). In Fusion 360 use an independent working revision, linked or copied reference components as appropriate, user parameters, sections and Interference. In another CAD tool use its equivalent components, named dimensions and clearance solids. Confirm scale and registration with two asymmetric landmarks and the board normal.
2. Set the installation pose and insertion order. Create separate board, battery, harness, hardware, antenna and tool envelopes. Add tolerances and supplier keepouts once. Choose the split, fastening direction, alignment, service path and seal strategy before refining appearance.
3. Build tray and lid as separate solids. Tie bosses, ports and seal details to stable datums. Separate hard parts from soft skins and overmolded regions. Retain a clean exterior configuration and an installed cutaway using the same source geometry.
4. Check clearances in closed, partly assembled and service positions. Capture a section through the smallest actual clearance. Confirm that changing one interface did not move a protected seam, port or mounting face.

## Explore the exterior in Blender

For appearance or contact studies, use `industrial-design` and `blender-modeling` when available. Import an aligned copy of the installed parts and the keepout volumes. Keep mounting features, seam, gasket land, cable exits and charger interface fixed while shaping the grip, skin or transition between housings. Compare sections at the same stations and show closed and service poses.

Return the chosen contours to the CAD master. Recheck minimum wall, connector access, seal compression and board clearance there. Keep any posed flexible regions labeled as visual studies until bend behavior is supported by evidence.

## Screen rectangular space

Copy [assets/envelopes.json](assets/envelopes.json) and run from this skill directory.

```bash
python3 scripts/fit_envelopes.py assets/envelopes.json
```

Use XYZ coordinates in one mm frame. `inside_min/max` bound the guaranteed usable box. Each `extent_min/max` bounds one component at its permitted extremes. `need_min/max` give extra space on the negative and positive faces. The example fixes the lid at its nominal position for an early layout. Include the lid's low limit for a worst-case check. The standard-library helper sorts faces by remaining margin, flags shortfalls with exit 1 and reports invalid input with exit 2. It cannot detect item-to-item conflicts, local bosses, curved walls or blocked paths. Validate those against geometry.

## Deliver the design

Use [assets/report-template.md](assets/report-template.md) for a fit report. Include the revised native model or editable source, requested STEP assembly and housings-only exchange, placement register and measured checks. Reopen exports and verify the intended bodies, pose and units. If only dimensions were available, deliver a layout study and list the missing geometry.

For follow-up, hand the same revision and keepouts to `mechanical-design` for additional CAD work, `3d-printing` for a fit trial or `injection-molding` for process review. A seal layout alone cannot substantiate an ingress rating.
