---
name: industrial-design
description: Develop and compare physical product concepts, silhouettes, controls, ergonomics and color, material and finish options. Use for form studies, exterior refinement and design directions around existing CAD, with Blender mockups when useful.
---

# Industrial Design

Help the user choose how a physical product should look, feel and work in context. Start with the existing design or brief. For a single targeted change, preserve the rest of the product and compare against the baseline.

## Start with a short intake

Reuse prior answers and available models, measurements, brand references and user research. Ask for missing information only when it changes a decision. Identify who uses the product, what their hands or body are doing, where it lives, what must stay fixed and what might change. Separate hard limits, preferences and assumptions.

## Develop the form

Read [references/form-study.md](references/form-study.md) for the relevant checks and model handoff.

1. Identify the source revision, coordinate system and protected interfaces. For an enclosure, pin the mounting pattern, mating faces, controls, connector approach and other agreed keepouts before exploring surfaces.
2. For an open exploration, develop a small set of distinct shapes or interaction concepts. Vary the grip, control layout, proportions or part split with a reason. Show finish variations separately so color does not obscure a geometry decision.
3. Prefer Blender for editable volumes, organic surfaces, materials and matched concept views. For a measured CAD reference, keep an unchanged copy visible for comparison. Use `blender-modeling` for the scene and `engineering-visualization` for studio images or motion when available. Other modeling tools can follow the same brief.
4. Compare the highest-risk action in each design, such as operating a control with gloves or removing a cover while mounted. State what a user or prototype test would confirm. Carry the recommended silhouette and critical sections back into the chosen CAD modeler for dimensioned work.

## Compare alternatives

For a structured decision, adapt [assets/concepts.json](assets/concepts.json) and run the standard-library helper from this folder.

```bash
python3 scripts/compare_concepts.py assets/concepts.json
```

Use `pass`, `fail` or `open` with a basis per requirement. Rate each preference from 1 to 5 with a rationale, or use `null` when unknown. Agree on weights or label them proposed. Only concepts with complete scores and all requirements passed can lead. Preserve ties. These scores express design judgments. They cannot establish usability or production readiness.

## Deliver the decision

Use [assets/report-template.md](assets/report-template.md) for the comparison. Include requested views, the editable concept source when built, color and finish callouts, tradeoffs, evidence gaps and the smallest useful physical test. For a formal design review, embed the matched views in an inspected PDF and include the editable report. For a quick critique, lead with the change and why it matters.
