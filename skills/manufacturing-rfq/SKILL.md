---
name: manufacturing-rfq
description: Prepare draft requests for quotation for fabricated parts, prototypes, molded components or tooling. Use to reconcile CAD and drawing revisions, bills of materials, inspection requirements, supplier questions, attachments and comparable quote tiers.
---

# Manufacturing RFQ

Create a local quotation package that lets suppliers price the same scope. Distinguish a budgetary inquiry, a production-price inquiry and a tooling quote. Label unfinished design inputs clearly.

## Establish scope

Reuse available drawings, BOM, CAD, DFM results, review decisions and commercial constraints. Identify the controlling release for each part, sourcing responsibility, order quantity tiers, forecast period, delivery region, requested lead time and currency. Ask about unknowns that would change the quote. Otherwise state a proposed basis and request a priced alternative or an explicit exception.

## Prepare the files

1. Read [references/quote-package.md](references/quote-package.md). Build an explicit supplier-facing folder with one controlling revision per part. Reconcile installed quantities, spares, make/buy boundaries and order quantities. Keep internal targets, private notes and unrelated assemblies outside.
2. In Fusion 360 export the named component or selected assembly and drawing from the controlled revision. In another CAD system use its equivalent exchange and drawing exports. Prefer STEP and dimensioned PDF for solid parts unless the supplier requests another format. Reopen and verify units, drawing title blocks, included bodies and protected dimensions.
3. Adapt [assets/parts.csv](assets/parts.csv), [assets/attachments.csv](assets/attachments.csv) and the [RFQ template](assets/report-template.md). Identify requested process, material grade, finish, critical features, inspection, acceptance and change control. Separate open questions from contractual requirements. Do not invent supplier prices.
4. Run [the local validator](scripts/validate_package.py) from this skill directory on the prepared folder. Review the output against the actual files.

```bash
python3 scripts/validate_package.py /path/to/draft-rfq
```

The helper requires only Python. It checks declared revisions, counts and file presence, and emits a JSON inventory with SHA-256 hashes. The sample CSVs match the optional `mechanical-design` tray export. The script cannot interpret geometry, title blocks, private metadata or supplier approval.

## Deliver the draft

Return the editable RFQ, an inspected PDF if requested, quote lines, explicit attachment list, supplier response table and unresolved issues. State what the recipient would receive. If a ZIP is requested, include only reviewed files and check its contents against the list. Keep the verification log internal unless requested.

Preparing the package does not authorize supplier contact, upload, purchasing or production. Before sending or forwarding email, show the exact recipients, subject, message and attachments and wait for explicit approval. Substantive changes require renewed approval.
