---
name: mechanical-review
description: Independently review an existing mechanical design, drawing, CAD revision or prototype for interferences, assembly motion, tolerance stack-ups, failure modes and production readiness. Use for evidence-backed findings and retest criteria before changing a design.
---

# Mechanical Review

Review the exact revision supplied. Preserve it. Lead with the most consequential reproducible finding and identify the decision it affects, such as printing, ordering samples or cutting tooling.

## Establish the evidence

Reuse the design brief and previous findings. Identify the master, units, configuration, protected interfaces, reference components, loads, materials, acceptance criteria and comparison revision. Ask about the decision or missing authority only if it changes the assessment. For a screenshot or drawing alone, separate visible concerns from checks requiring actual geometry.

## Reproduce and challenge

Read [references/review-method.md](references/review-method.md). Independently measure critical interfaces before relying on prior reports.

1. Reopen the intended model and exchange files. Compare part identities, counts, scale, pose and changed features. In Fusion 360 use sections, Measure and Interference. In another system use equivalent section, distance, common-volume and motion tools. Preserve a read-only baseline.
2. Reproduce the installed condition, insertion, removal, tool access and extreme positions. Classify contact, compression, interference and excluded pairs explicitly. Record sampling limits. Follow load paths, fastener retention and foreseeable failure modes.
3. Check fits at dimension limits. For one signed linear chain, copy [assets/stack.csv](assets/stack.csv). Supply absolute endpoints and the nominal dimension for each term in mm. Run the standard-library helper from this directory.

```bash
python3 scripts/stackup.py assets/stack.csv --min-mm 0.50
```

The example deliberately exits 1. A nominal 0.80 mm gap can fall to 0.45 mm. Exit 2 identifies invalid input. Use `--max-mm` for an upper bound. With neither limit the helper reports an interval without a verdict. Verify datum alignment and avoid double counting. See the method guide for nonlinear and dependent terms.

## Visualize a finding in Blender

Use Blender for a registered cutaway, motion replay or exploded explanation. With `engineering-visualization` available, pass the exact revision, occurrence IDs, coordinate frame, state and measured critical pose. Match the camera across before and after views. Preserve the installed configuration separately and distinguish real joint motion from illustrative offsets.

Inspect mesh defects with `blender-modeling` when relevant. Cite the underlying distance, intersection, stack or test for each finding. Reproduce suspected CAD collisions in the controlling geometry. Smooth animation and separated parts alone cannot establish clearance.

## Deliver findings

Use [assets/report-template.md](assets/report-template.md). Cite exact features and evidence for each finding. Include fixes, acceptance criteria and checks that could not be performed. For a full review, return an illustrated PDF plus editable Markdown, `Critical dimensions.csv`, `Release gates and acceptance.csv` and `Verification.json`. Embed actual sections, inspect every rendered page and report any unavailable export. For a narrow review, prioritize the finding and reproduction.

When fixes are requested, use a new revision and repeat the failing check plus nearby regression checks. Keep the original finding and result visible. A CAD review alone cannot qualify a physical product.
