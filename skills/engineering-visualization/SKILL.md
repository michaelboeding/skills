---
name: engineering-visualization
description: Render real 3D product geometry as studio stills, matched design views, exploded diagrams, cutaways, turntables or assembly videos. Use Blender for CAD-derived presentations and concept animations where shape, timing and part identity matter.
---

# Engineering Visualization

Choose a view that answers the user's question. Prefer Blender for lighting, materials, animation and camera control. Use a native CAD view when the purpose is a controlled drawing or measured section. An illustrative animation can explain a proposed sequence without validating the mechanism.

## Intake

Identify the source model, configuration, revision, audience, story, desired files, frame shape and duration. Reuse the existing part IDs, materials and approved views. Ask only for an unresolved decision that affects the shot. Keep the source untouched and work from a new scene or a separate version.

## Compose the shot

1. Read [references/shot-guide.md](references/shot-guide.md). Use actual geometry for multi-angle continuity. When available, `blender-modeling` can create an editable concept or convert an aligned CAD mesh into a named scene. For another modeler preserve part identities, assembly transforms, scale and pose.
2. Decide whether each view is a concept, a depiction of the selected revision or a visualization of measured results. Keep those labels in the report, video caption or shot list. Verify any callouts against the controlled source.
3. Establish a hero angle and preview the limiting poses. Check silhouette, contact shadows, material separation and crop. Move rigid parts about their real pivots for mechanisms. Use explicit presentation paths for exploded views. For a cutaway, use a separate display copy and preserve section orientation and labels.
4. Render stills or an image sequence and inspect key frames. Encode motion only after the sequence is complete. For narrated or edited launch videos, pass approved clips and shot intent to `video-producer-agent` when available and requested.

## Run the studio example

Run these commands from this folder. Substitute the Blender executable path when needed. The examples use the field dial from `blender-modeling`. To render another Blender file, copy the recipe and supply its own visible mesh names, revision and measured millimetres per unit.

To check recipe fields without opening Blender, run `python3 scripts/studio.py --check assets/turntable.json`. Check actual part geometry and file references separately.

```bash
blender -b --factory-startup --disable-autoexec /path/to/product.blend --python-exit-code 1 --python scripts/studio.py -- assets/hero.json still
blender -b --factory-startup --disable-autoexec /path/to/product.blend --python-exit-code 1 --python scripts/studio.py -- assets/turntable.json turn
python3 scripts/encode.py turn turntable.mp4
```

[studio.py](scripts/studio.py) supports a [still](assets/hero.json), [turntable](assets/turntable.json) or [exploded view](assets/exploded.json). Add `--setup-only` after the output directory to create a scene without rendering. [encode.py](scripts/encode.py) needs FFmpeg with libx264 and ffprobe. It checks the numbered PNGs and the resulting silent MP4. Use fresh destinations.

## Deliver

Give the requested images or video, editable studio scene, camera and motion settings and any unresolved limitations. For a multi-shot handoff use [assets/report-template.md](assets/report-template.md). Reopen the saved scene and play or sample the actual encoded file. If rendering is unavailable, provide the scene or shot plan and state which outputs are pending.
