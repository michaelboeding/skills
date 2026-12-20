# CAD workflow

## Common handoff

Carry the same part IDs, revision, units, origin, axis directions, assembly pose and configuration through each tool. Keep a short table of driving dimensions with expressions, tolerances, evidence and ownership. Name each instance or occurrence path as well as each unique component. Tag bodies as manufactured, purchased, reference, clearance gauge or construction aid. Export an explicit selection. Visibility alone can hide real parts or leave helpers in an export.

For each critical check record the revision, subject pair or feature, method, value, units, criterion and outcome. Keep unavailable, sampled and exact results distinguishable. The following sample records one measured length.

```json
{"revision":"P1","subject":"StudyTray","check":"outer length","method":"STEP solid X bounds","value":80,"units":"mm","target":80,"status":"measured"}
```

## Fusion 360

- Use an available, authorized Fusion connector, in-app script or the UI. Inspect the actual commands available first. Match the document name, revision, component path and a known dimension before editing. With multiple tabs, retarget after every import or tab switch. Never assume the active tab is the requested one.
- If a Fusion MCP server or other local bridge is already available, discover its supported operations and unit conventions. Capture document identity, body counts and the input revision before the first edit. Use short, inspectable operations. After an interrupted call read back the model before retrying so a completed cut or copy is not repeated. For scripts running directly inside Fusion, the bundled examples expose `inventory(design, document_name)` and `build_fusion(app, path)` separately from the interactive dialogs.
- Preserve the existing design type, external references, joints and occurrence transforms. Work in a separate revision or independent copy. A copied assembly may still reference the original child files. Isolate the edited child before changing it. Keep edits to a single occurrence distinct from editing every instance of its component.
- Use Change Parameters, constrained sketches and datum planes in a history-based design. In the API prefer explicit expressions such as `ValueInput.createByString("2.5 mm")`. Fusion internal length values are cm, angles radians and body volumes cm³. Convert once at the tool boundary. See [units](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/Units_UM.htm) and [parameter expressions](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_UserParameters_add.htm).
- Stage expensive operations in small, inspectable steps. When a boolean fails, check tangency, sliver faces, cutter reach and operation participants. Try clean tool solids before cosmetic blends. Preserve design intent rather than perturbing finished dimensions to make a boolean pass.
- Recompute the working copy. Inspect timeline health, rolled-back or suppressed features and missing links. [computeAll](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Design_computeAll.htm) can complete even with failed features. Use [Interference](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-INTERFERENCE.htm) with explicit participants and classify coincident faces separately.
- Save the intended revision. Export a [native archive](https://help.autodesk.com/view/fusion360/ENU/?caas=caas%2Fsfdcarticles%2Fsfdcarticles%2FHow-to-make-a-local-archive-back-up-file-in-Fusion-360.html) where supported, F3D for a single design or F3Z for distributed references. Export STEP for exchange. Check the actual output and translation completion. Do not flatten a linked design just to obtain F3D.

### Included Fusion scripts

In Fusion's [Scripts and Add-Ins](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-MANAGE-SCRIPTS-ADD-INS.htm), add the desired script directory with its matching Python file and manifest, then run it. Use a trusted copy of the script. No connector, service or add-in installation is required.

- [FusionInspection](../scripts/FusionInspection/FusionInspection.py) prompts for a new local JSON path. Use first on the source, then on the reopened archive. It reads current B-Rep geometry, parameters and timeline exceptions without recomputing or saving the model. The root bodies and [occurrence proxies](https://help.autodesk.com/cloudhelp/ENU/Fusion-360-API/files/fusion_Occurrence_bRepBodies.htm) are in assembly coordinates. Do not transform proxies a second time. Hidden references count, mesh objects do not. Unknown timeline groups need interpretation. This inventory does not establish fit.
- [TrayStudy](../scripts/TrayStudy/TrayStudy.py) asks for [a local recipe](../assets/tray.json) and creates a new unsaved parametric design. It builds from the lower outside corner with the opening toward +Z. Verify its five parameters, one solid and bounds against the recipe. On a copy of the sample, change `wallSize` from 2 to 3 mm and confirm the inside width changes from 44 to 42 mm while the outside stays fixed. Check the floor, undo or restore and remeasure before export. If the script fails, inspect the partial new tab before retrying. Leave other tabs untouched.

## Other modelers and readback

- In FreeCAD, SolidWorks, Onshape or similar tools, map named dimensions to expressions, variables or configurations, components to bodies and instances, joints to constraints and the design history to the authoring document. Rebuild, inspect mates and use the equivalent section, interference and measure tools. Record any translation losses.
- In CadQuery or build123d keep the versioned script, inputs and dependency versions as the master. The sample CLI uses CadQuery 2.8 and a new output directory. It compares native and reimported STEP bounds and volume to a rectangular analytical model. Its numerical tolerances are for this example only. Check the STL separately.
- [inspect_step.py](../scripts/inspect_step.py) uses [CadQuery STEP import](https://cadquery.readthedocs.io/en/latest/importexport.html) and reports individual imported solids, root bounds in mm and volumes in mm³. It exits 1 on invalid or absent solids. Compare against expected counts and measurements. Index order, names and assembly structure can change. Check gaps, surfaces, missing bodies and duplicate occurrences in the authoring tool.
- Reopen the exact native and exchange files separately from the source, when supported without unintended uploads. Verify scale with a known length, part counts, pose, volumes, key faces and contact checks. Bounds and volume alone cannot prove shape equivalence. Describe any dependency on cloud translation before moving private CAD outside the approved environment.
