# Review method

## What was actually checked

Record source revision, date, configuration, parts included, exclusions and method. A passing report for a different variant does not close a finding. If drawings conflict with CAD, identify the controlling source or show both outcomes. Reopen delivered files and compare with the master. A hidden gauge or absent purchased part can change the result.

Use bounding boxes to shortlist pairs. Refine possible conflicts with sections and body-to-body intersection and distance checks in a common assembly frame. A returned distance of zero may be contact or penetration. Measure overlap separately. Record intended contact, designed seal squeeze, fastener engagement and invalid overlaps by pair. Do not discard a whole part class to suppress a warning.

For travel, specify transforms, direction, stroke or angular range, intervals and worst pose. Refine near contacts, including the first lift and last seating step. Use a swept volume when possible. Report sampled clearance as sampled. On a disposable copy a deliberately oversized gauge can test whether the review detects known interference.

## Tolerance chains

Draw the datum loop. Collect controlling drawing limits, including asymmetric allowances. Use one term per physical contributor and simplify repeated variables before bounding. For gap `A − B − C`, use `A_min − B_max − C_max` for the smallest gap and the opposite endpoints for the largest. Distinguish diametral clearance from clearance on one side. Model offsets, tilt and position zones geometrically where necessary.

The CSV helper assumes independent linear terms with coefficients +1 or −1. It does not propagate rotations, shared-variable correlation, statistical distributions, compliance, thermal deflection or GD&T bonus tolerance. Include actual evidence for these effects when material. Do not treat missing tolerances as zero.

The sample board reaches 17.40 mm at the high limit. An early layout with a fixed lid at 18 mm leaves 0.60 mm. Once lid variation is included its low side can reach 17.85 mm. The gap falls to 0.45 mm. Retest a revised seat or lid against the original 0.50 mm minimum and the exterior constraint.

## Failure and disposition

Trace load, support and likely weak section. Record the failure mechanism, consequence, evidence, uncertainty, design change and simplest discriminating test. For simulation identify material data, units, contacts, constraints, applied cases, mesh sensitivity and a hand check. Mark unrun analysis explicitly.

Separate decisions for geometry, prototype, supplier review, tooling and production. Classify each as supported, blocked or unassessed with the reason. For the dimensions CSV record ID, feature, datum, nominal, limits, units, source and result. For the gates CSV record ID, stage, evidence required, acceptance criterion, owner when known and status. Keep geometry results separate from supplier confirmation and physical qualification.
