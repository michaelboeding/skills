# Quote package

## Control the source

Separate the complete internal master from the supplier copy. Use only authorized geometry and remove unnecessary electronics, branding, linked documents, comments, manufacturing history and hidden components from a derived copy as appropriate. Reopen that copy and review file properties and drawing pages. If a linked assembly includes other vendors' parts, prefer a scoped neutral export. Mark simplified threads and excluded reference surfaces.

State the controlling source for size, tolerances, GD&T, finish and appearance. Reconcile conflicting drawing and model revisions explicitly. Include units, named datums, critical dimension IDs, inspection method, sample count if established, approved exceptions and a change-request process. A missing tolerance is a question for the owner. Avoid silently adding a shop default.

## Prepare comparable quote lines

- **Parts** — Process, exact grade or permitted alternate, color and finish, critical features, post-processing, purchased inserts, assembly responsibility, inspection records and packing.
- **Tooling** — Part and cavity mapping, annual demand and life basis, mold material and cavities, tool ownership and storage proposal, maintenance, spare inserts, sampling rounds, corrections and lead time. Identify who applies shrinkage and who signs off first articles.
- **Commercial** — Quantities per order and annual forecast separately. Request one-time engineering, fixtures, tooling, recurring part cost, setup per lot, inspection, freight and other exclusions separately. Keep price, currency, validity, delivery terms and dates tied to a single response. Separate indicative estimates from supplier commitments.
- **Comparison** — Normalize quantity and delivery basis. For one lot, total the one-time fees incurred for that scenario, lot charges and sum of quantity times recurring unit price. State the allocation volume if amortizing tooling. Keep unresolved charges visible.

## Manifest contract

Use UTF-8 CSV with the sample headers. Replace synthetic rows. `parts.csv` has one row per quoted unique part and a positive integer quantity per assembly. For a loose part use a one-piece reference unit and put order tiers in the RFQ. Track consumables with other units separately. In `attachments.csv` map each part to one or more supporting files using the exact part and revision. A common drawing can repeat under different parts. Each part and path pair is unique. List the RFQ itself and any common cover documents separately in the final send list.

Use visible paths relative to the draft folder, separated by forward slashes. The helper rejects absolute, hidden, parent and linked paths, duplicate part IDs, missing data and empty files. It does not enumerate the folder, compare against earlier hashes or verify internal revisions. A changed hash means re-review the file. Recheck the final archive after packing. Missing supplier data can leave the package suitable for budgetary estimates only.
