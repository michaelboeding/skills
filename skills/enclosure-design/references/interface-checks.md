# Interface checks

## Locate the hardware

- Define the mounting plane, primary locator and clocking feature. Compare hole-to-hole distances and a keyed connector against the source. Use the board outline and both populated faces. Keep solder, component height maxima, tolerances and mounting deflection visible.
- Build the plug plus its mating stroke, strain relief, finger or tool volume, and the routed cable with allowable bend and service length. A port through the wall can fit the receptacle and still block the plug shoulder.
- For threaded inserts, model the actual pilot and installed depth, bottom relief, screw tip at maximum engagement and driver path. Keep torque and pullout targets tied to supplier and material tests. Mark drilled or tapped operations separately.
- Use the battery supplier's maximum permitted dimensions, swelling allowances and lead exits. Preserve manufacturer-defined antenna exclusion regions and trace cables through moving joints. Verify wireless performance on an assembled prototype.

## Close and reopen

Section the seam through each change of direction, fastener and penetration. Trace a continuous seal boundary. Check gland width, depth, fill, stretch, closure stops and variation in squeeze against the selected profile and supplier limits. For a simple axial seal, squeeze fraction is `(free height − closed gap) / free height`. Evaluate minimum height with maximum gap and the opposite extremes. Include deformation of the housing where relevant.

Model supported and unsupported skin regions, cable exits and compression stops separately. Distinguish a removable boot, bonded gasket and molded second shot. Do not assume two materials bond or that the printing process predicts molded behavior.

Check assembly in order, including starting screws, clipping the last edge and withdrawing the loaded board. For a sliding or rolling lid, test the first increment, transitions and full clearance. Save the worst pose and the actual path definition. A sampled path leaves unsampled regions open.

## Example

In the synthetic P1 tray, the top limit is 18 mm and the populated board reaches 17.4 mm. A required 0.5 mm gap leaves 0.1 mm. A 0.3 mm lid rib at the same XY location would miss that requirement by 0.2 mm. Model the rib and section the overlap before accepting a box-only result.
