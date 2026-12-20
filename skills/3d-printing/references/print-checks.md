# Print and fit checks

## Before slicing

- Export the intended manufactured parts once, with installed counts separately. Preserve assembly transforms for mating multi-material objects. For standalone files record rotations from the CAD pose. Check the dimensions after import at 100% scale. STL carries no dependable unit metadata.
- Compare plausible orientations by stress direction, supported contact faces, seam quality, hole roundness, surface finish, trapped supports and distortion. Keep support scars off bearing and sealing surfaces. Inspect the inside of covered channels.
- For rigid and flexible parts plan separate plates or a confirmed compatible multi-material process. In material extrusion assess bead paths through thin walls and clips. In resin printing consider drainage, cupping, uncured resin traps and post-cure dimensional change. For other processes use the service's design limits.
- Treat single closed shells as the default for the STL helper. A deliberate enclosed cavity can produce multiple shells. Investigate before repairing, splitting or dropping geometry. Return to the source for corrections where possible.

## Slicer review

For Bambu Studio, PrusaSlicer or the selected tool, verify the actual printer and material profile, build area and exclusions, support blockers, seams, build surface and scale. Use current manufacturer and material instructions for operating settings. Keep model objects, modifiers and supports distinct.

Slice and inspect first contact, unsupported islands, thin sections, bridges, internal passages, interference between objects, brim reach and access for removal. Confirm intended plate counts and named parts after reopening as a project. Attribute time and material estimates to that exact slice. If only the mesh was checked, say so.

## Fit trial

For an uncertain fit, print a local coupon containing both sides of the interface at the intended orientation. Change one allowance at a time and label variants. Measure cooled or post-processed parts at the controlled datums. Record assembled gap, binding pose, required force if measured, seam flushness and service removal. Separate process bias from a CAD error. Printed fit cannot qualify molded shrinkage or ingress resistance.
