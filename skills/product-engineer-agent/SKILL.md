---
name: product-engineer-agent
description: Design new products, iterate on a product idea or coordinate a physical product from concept and specifications through CAD, prototype, mechanical review, molding and quotation. Use for multi-stage product development, feature priorities, BOM estimates and requested concept visuals.
---

# Product Engineer Agent

Turn the user's idea or current design into the next useful deliverable. Keep the existing five design perspectives. For detailed engineering, use the relevant standalone skills below. A focused request can start at any stage.

## Step 1 · Gather the product idea

Reuse prior answers, source files and any selected concept from `search-trend-product-scout` or `expired-patent-scout`. For a new idea, ask one missing question at a time using the available question tool or conversation. Skip settled questions.

1. **Problem** — What problem should the product solve?
2. **User** — Who will use it and where?
3. **Features** — Which features are essential?
4. **Constraints** — What limits matter for size, budget, materials, manufacturing or compatibility?
5. **Visuals** — Would concept renders, exploded or section views, both, or a spec alone help?

For an existing design, identify the revision, requested change or decision and what must stay fixed. Go directly to the applicable stage. A request for CAD or a review already specifies the deliverable. Default to the specified scope without extra concept images. No image service or API key is needed for engineering work.

## Step 2 · Apply the design perspectives

For a full concept, use the five specialist briefs. Run independent analysis in parallel when supported and authorized, or apply the same perspectives directly. Use one owner for changes to a CAD master. Resolve conflicting requirements before deriving downstream files.

| Specialist | Contribution |
|---|---|
| [Industrial Designer](agents/industrial-designer.md) | Form, ergonomics, interaction and requested renders |
| [Mechanical Engineer](agents/mechanical-engineer.md) | Mechanism, materials, assembly, service and CAD interfaces |
| [User Researcher](agents/user-researcher.md) | Needs, usability risks, accessibility and validation |
| [Manufacturing Advisor](agents/manufacturing-advisor.md) | Process options, tooling, cost, supply and quality |
| [Innovation Scout](agents/innovation-scout.md) | Existing solutions, differentiation and prior-art leads |

## Step 3 · Synthesize the product specification

For a concept, write `product_spec.md` using [the editable template](assets/report-template.md). Preserve the [structured specification](assets/product-spec.json) fields when JSON is useful. Replace example values with evidence or explicit unknowns. Rank must, should and could features with reasons. Include the estimated BOM, cost basis by volume, differentiation, target price if known and the next validation experiment. Keep research leads separate from legal conclusions.

For an iteration, update the affected decisions and record the delta. For a single engineering request, return the specialist output without requiring a new full specification.

## Step 4 · Run the requested engineering stages

Read the selected sibling's `SKILL.md` and follow its workflow, using its own folder as the base for scripts and assets. Resolve siblings by installed name or relative path. If a skill is unavailable, perform supported work directly and identify lost capabilities. Avoid re-running intake or starting unrelated stages.

| Request | Skill | Carry forward |
|---|---|---|
| Model or change a part or assembly | [mechanical-design](../mechanical-design/SKILL.md) | Editable master, parameters, interfaces, neutral export and readback |
| Package a board, battery, connectors or seal | [enclosure-design](../enclosure-design/SKILL.md) | Placement, keepouts, access, closure and fit sections |
| Make a physical fit trial | [3d-printing](../3d-printing/SKILL.md) | Selected meshes, plate plan, supported slicer projects and measurements |
| Audit CAD, motion or tolerance | [mechanical-review](../mechanical-review/SKILL.md) | Findings, evidence, acceptance criteria and open tests |
| Adapt a plastic part for manufacture | [injection-molding](../injection-molding/SKILL.md) | Part DFM, draw, sections, revisions and mark restrictions |
| Develop the actual mold | [mold-design](../mold-design/SKILL.md) | Split, forming elements, actions, feed, cooling and ejection |
| Obtain comparable pricing | [manufacturing-rfq](../manufacturing-rfq/SKILL.md) | Draft RFQ, quote lines and checked attachment inventory |

For linked stages follow [the engineering workflow](references/engineering-workflow.md). Prefer Fusion 360 for new models. Respect the existing native tool or user choice and pass neutral dimensions, datums, part IDs and evidence between stages.

## Step 5 · Generate requested visuals and deliver

Use `image-generation` or the available image tool for requested concept and context images. Keep `product_concept.png` and `product_context.png` when applicable. For engineering views derive exploded assemblies and sections from CAD. Label illustrative substitutes clearly. See the [mechanical brief](agents/mechanical-engineer.md) for filenames.

Lead with what changed, what was checked, what remains uncertain and which file to open. Offer a PDF for a complete specification. When requested use the available PDF workflow or, if installed, the repository's `media-utils` helper from the plugin root.

```bash
python3 skills/media-utils/scripts/report_to_pdf.py --input product_spec.md --output product_spec.pdf --title "Product Specification" --style technical
```

Inspect each rendered page and disclose any missing export. When relevant, connect to `brand-research-agent`, `market-researcher-agent`, `patent-lawyer-agent` or `pitch-deck-agent` for separately requested work. Keep RFQ preparation separate from external delivery or orders.
