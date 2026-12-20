# CAD and Blender exchange

## From Fusion 360 or another modeler

Preserve the native design, revision and a neutral solid export when available. In Fusion, use [Save As Mesh](https://help.autodesk.com/view/fusion360/ENU/?contextId=MESH-SAVE-AS-MESH) or tessellate the controlled STEP in a capable CAD tool. Export one file per moving component in its assembled pose. Record the part ID, occurrence, origin, axes, units, tessellation settings and bounding coordinates. Avoid exporting fixtures, helpers and private internals into a presentation.

For a positioned assembly, preserve the root-space transform exactly once. Do not move every component to the origin or apply assembly transforms again to vertices already in world coordinates. Match at least two asymmetric landmarks and a normal or third point to catch reflections. Bounds alone cannot detect all flips or substitutions.

## Recipe and inspection

[product_scene.py](../scripts/product_scene.py) is a starting point for static product studies. The build command uses a fresh background instance. It accepts a JSON object with `revision`, `units` set to `mm`, named `materials` and a list of `parts` with distinct IDs. See the [complete example](../assets/field-dial.json).

- Use sRGB `#RRGGBB` material colors with roughness and metallic factors from 0 to 1. These are appearance choices.
- A `slab` has XYZ `center_mm`, full `size_mm`, XY `radius_mm` smaller than half the shorter side and optional `edge_mm`. A `disc` has equal X and Y diameter and a Z thickness. The bevel remains editable. Change the recipe to regenerate proportions.
- An `stl` part uses a path relative to the JSON, `bounds_mm` ordered xmin, ymin, zmin, xmax, ymax, zmax and a positive comparison `tolerance_mm`. These describe the source pose. A shifted or mis-scaled import stops the build. The example takes the optional `mechanical-design` study tray.
- The example uses one millimetre per Blender unit. For other scenes derive `mm_per_unit` by dividing a known millimetre length by its world-coordinate span and check a second dimension. For example, 80 mm spanning 0.08 units means 1,000 mm per unit. Check the file's unit settings and any import conversions before proceeding.
- Inspection uses the current frame and evaluated meshes in the active view layer. It can include hidden objects and omits unconverted curves, instance-only geometry and other view layers. Review the included list. Compare edge counts and mm bounds against the intended state. Closed edge counts do not exclude self-intersections, non-manifold vertices or an inverted shell.

See Blender's [STL import operator](https://docs.blender.org/api/4.5/bpy.ops.wm.html#bpy.ops.wm.stl_import) and [command-line options](https://docs.blender.org/manual/en/5.1/advanced/command_line/arguments.html). Verify the installed version's operator signature when adapting the scripts.

## Back to engineering

Keep a reference mesh and a named visual variant. Show the change with matched cameras and sections. Export selected profiles or the visual mesh with scale and orientation. For precision surfaces, reconstruct the intended features against CAD datums, then recheck envelope, seam continuity, wall thickness, holes, motion and critical clearances. Treat decimation, remesh, shrinkwrap, subdivision and solidify as geometry changes. A visually smoother normal has no effect on fit.
