# Shot guide

## Match the decision

| Purpose | View and check |
|---|---|
| Compare industrial designs | Match camera, framing, lens, lights and exposure. Keep a common physical scale. For different envelopes reuse a locked camera instead of fitting each automatically. |
| Product still | Show the main interaction, silhouette and material transitions. Check highlights along real edges and contact with the surface. |
| Turntable | Rotate the assembly around an agreed common pivot under fixed lights. Preview a full revolution for clearance and avoid a repeated end frame. |
| Exploded diagram | Start assembled, preserve bolt and part alignment and separate groups far enough to read them. Tie numbers to the actual BOM. |
| Service or mold motion | Use verified joints, travel, sequencing and stops when available. If a path is illustrative, state that. Avoid implying a collision check or process simulation. |
| Cutaway or result map | Cut only the display copy. Match the source plane, direction, legend, units, missing values and original result IDs. Verify a sample against CAD. |

## Blender helper contract

Use a trusted Blender file and a reviewed script. Example commands target Blender 4.5 LTS. See Blender's [command-line reference](https://docs.blender.org/manual/en/5.1/advanced/command_line/arguments.html) and [animation workflow](https://docs.blender.org/manual/en/latest/render/output/animation.html). Run in the background with automatic execution disabled. Check any driver dependencies that remain unevaluated.

Use a specific source frame and view layer. Supply the source `revision`, positive `mm_per_unit` from a known length and an explicit `subjects` list of visible mesh object names. If the scene carries a revision tag it must agree. The example unit factor is 1 for millimetre coordinates. Metre coordinates require 1000. The helper freezes evaluated viewport meshes at that frame, bakes world poses in mm, and makes separate studio objects. The original file owns editable geometry, constraints, modifiers and rigs. Verify negative scales, custom normals and material mapping after conversion.

The helper takes positive even pixel `width` and `height`, positive integer `samples`, `fps` and `frames`, an `azimuth_deg` measured from −Y toward +X and an `elevation_deg` above the XY plane between 0 and 90. It supplies an orthographic camera, area lights, ground plane and a Cycles render. Increase resolution and samples as needed. The example presets favor quick review.

- `still` uses one frame.
- `turntable` rotates the entire set around world Z at the center of the assembly envelope. Rotation reaches 360 degrees one frame beyond the rendered range.
- `explode` eases from the assembled pose to `offsets_mm` in world XYZ. Omitted parts stay fixed. A shared offset keeps a group together. This is simultaneous linear separation. For sequential steps, joints, deformation or a custom camera, work in a tailored scene.

The output contains `studio.blend`, `shot.json` and, when rendered, `frames/0001.png` onward. Rendering a setup-only scene manually does not update the completion record. For the bundled encoder use a full render into a new folder. External textures, linked assets and procedural dependencies may need relinking or packing. Check disclosure rights and inspect the saved copy before sharing.

## Verification

Check the first, midpoint, fastest transition and final frame and sample a complete turn. For long or complex motion, inspect each transition and review playback at speed. Watch for clipping, drift, hidden parts, ghost reflections, label occlusion, flicker and implausible motion. Compare the assembled endpoint to the controlled pose. Check encoded playback, frame count, duration, resolution, frame rate and audio expectations. [FFmpeg's image sequence demuxer](https://ffmpeg.org/ffmpeg-formats.html#image2-1) uses the supplied input frame rate.
