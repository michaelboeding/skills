# Plastic part DFM

## Release and size

Use [Fusion's draft legend](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-F372F1AF-71F1-499D-AA1F-712E57C89806.htm) for the selected direction. Capture the actual axis and threshold with each image. Specify the face's tooling side before interpreting sign.

The optional screen reports `asin(outward unit normal · unit pull)` in degrees. A wall parallel to pull has zero draft. A transverse end face reads ±90°. Magnitude screens for shallow faces only. Face indices change between exports. Locate findings using the centroid, section and part features. Inspect curved surfaces over their full depth. Project along both candidate withdrawal directions and look for occluded faces, grooves, reverse hooks and shutoffs that cannot separate.

For a planar wall, the change at axial distance h from the neutral plane is `h × (tan(new angle) − tan(old angle))`. State which direction enlarges the cavity. Two mirrored walls can double the change. For the example 15.5 mm depth at 1° from straight, the change is about 0.271 mm per side. Recheck the narrow end against the mating assembly and the wall at the opposite end. The helper does not choose a neutral plane or infer the required angle.

## Section checklist

| Location | Inspect | Possible revision to compare |
|---|---|---|
| Rib, boss or corner | Local mass at root and opposite show surface, screw forces and flow path | Core the mass, offset the boss or distribute load through gussets |
| Wall step and deep pocket | Extremes through the actual section, fill path, polishing and cooling access | Blend transitions or change the split while preserving locating faces |
| Port or latch | Trapped material along withdrawal, available shutoff land and witness | Move to split, open a pass-through, use side action or machine later |
| Seal and cosmetic face | Flash path, knit risk, gate vestige and ejector witness | Move witness to an approved pad or change gate and ejection concept |
| Second shot or insert | Retention, substrate support, thermal compatibility, bond evidence and trapped air | Add a validated mechanical lock, change material pair or isolate the feature |

Map changes onto the actual grade, texture and supplier's process window. Record the source for any numeric rule. Confirm shrinkage direction, moisture and conditioning, who applies tool compensation and how final dimensions will be inspected. Never compensate the finished part and tool twice.

Use [Protolabs design guidance](https://www.protolabs.com/en-gb/resources/design-tips/design-essentials-for-injection-moulding/), [side actions](https://www.protolabs.com/resources/design-tips/using-side-actions-in-molding-design/) and [shutoffs](https://www.protolabs.com/resources/design-tips/incorporating-shut-offs-in-injection-molding-design/) for alternatives. Supplier-specific capability varies. For quantitative fill, pack or warp results, record the actual study, grade model, mesh, boundary conditions and sensitivity. Otherwise describe hypotheses and how a mold trial would test them.
