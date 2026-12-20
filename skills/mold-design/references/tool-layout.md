# Tool layout and review

## Establish the master

Map each cavity to a part number, revision and material. State the grade-specific shrink definition and direction, including fiber orientation when relevant. Identify who applies compensation and where. Keep the original molded-part target unchanged. If compensation is unknown, work explicitly at nominal size for layout only.

Compare cavity arrangements against annual demand, family balance, runner waste, available daylight, tie-bar spacing, platen, stroke, shot and projected-area constraints. Confirm units and machine data with the toolmaker. Separate quoted capacity from an estimate. Do not infer clamp requirements from machine injection pressure alone.

## Build the split

1. Set a mold frame and labeled pull axes. Trace the parting boundary, patch pass-throughs, extend the parting surface past the stock and verify continuous separation. Subtract the appropriate master from the stock or split cavity and core surfaces in the selected tool. Check remaining steel and shutoff contact through problem sections. Two negative blocks alone do not define a working tool.
2. Identify the forming element and withdrawal direction for every port, barb and return. Compare a part change, pass-through shutoff, replaceable insert, side action or secondary operation. Record bearing contact, lock and wear surfaces, access and steel-safe adjustments. Show why the part stays on the intended side.
3. Trace sprue, runner, gate, fill balance, probable last-fill regions and vent paths. Protect seal tracks and visible surfaces. Check gate removal and likely weld locations. Plan balanced ejector support, return, stripper or sleeve access, pin marks and retention. See [gate selection](https://www.protolabs.com/resources/design-tips/solving-gating-problems-in-injection-molding/) and [ejector placement](https://www.protolabs.com/en-gb/resources/design-tips/using-ejector-pins-properly-on-moulded-parts/).
4. Draw cooling routes with connectors and drill access. Section near deep cores and thick regions. Check channel separation from cavities, slides, pins, bolts and plugs using the toolmaker's limits. Treat thermal balance and fill as hypotheses until supported by a study or trial.

## Discrete cycle example

The sample represents independently actuated slides with a staged return. Each slide uses a release direction and displacement in the same frame. Required travel is the depth of engagement along that direction plus specified clearance. Project the displacement onto the normalized direction. An angled path may have sufficient projected travel yet collide laterally.

Set `clear_before` to `open` or `eject` according to the concept. In this simplified cycle each slide withdraws before its stated event. Ejectors return before slide reset and reset precedes close. For straight pull use an empty slides list and the four main events. Use a position-by-position motion model for coupled cam pins, lifters, unscrewing, simultaneous moves or other return orders. Do not force these through the sample checker.

Record the approved resin data, press confirmation, actual motion evidence, cooling and filling review, first-off samples by cavity, critical dimensions after conditioning and corrective actions before recommending further release.
