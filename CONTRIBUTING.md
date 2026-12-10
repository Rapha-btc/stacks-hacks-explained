# Contributing

Submit corrections, additional incidents or protocol control reviews through issues and pull requests. Include a primary source where available, a date, exact contract/version or transaction identity, native asset amounts, and a distinction between reported facts and your interpretation.

Use the incident structure already present: mechanism, impact/response, prevention evidence, proposed safeguards, sources/uncertainty. Do not infer motives or personal identities from wallet activity. Disclose project, reviewer and financial relationships. Preserve uncertainties instead of substituting a zero or a green badge.

For a protocol review, fill the fields in data/protocols.json with evidence pinned to a block. A missing value is unknown. Changes to verified control claims need a second independent reviewer. New sources belong in data/sources.json and SOURCES.md.

For an actionable new vulnerability, use the affected project's security channel before publishing exploit details. This repo is a historical/public-control knowledge base, not a bounty intake with authority to disclose another project's live vulnerability.

Before a PR: run `python3 scripts/validate.py`. This validates local structure and data consistency, not the truth of external sources.
