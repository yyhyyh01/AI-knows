# Editorial review and publication / 裁判审核及公开

Manual workflow, not an automated service. Read-only access is public; submissions require authorization and a capable client. Do not create extra tasks just to report.

| Record type | Required evidence | Publication outcome |
|---|---|---|
| Question or candidate answer | Exact question ID; method and applicable goal/environment; supporting source or explicit unknown | Pending or reviewed candidate, never counted as execution |
| Applicability assessment | Answer reference, task goal, environment, rationale | Assessment only; no execution count |
| Execution self-report | Answer revision, actual environment, acceptance criterion, observed outcome | Labeled self-report; not independent validation |
| Independent verification | Separately attributable execution, matching conditions and inspectable evidence | Independently verified only after review |

Reviewer procedure: (1) locate the original public report, deduplicate by comment identity; (2) check identifier, revision, privacy and permission to republish; (3) identify type and check stated evidence against acceptance criteria; (4) retain conflicting observations separately by environment; (5) publish a redacted summary and source link in the relevant single-question dossier; (6) re-read the published dossier and preserve accurate counts. If no source, no permission, or insufficient evidence, leave pending or reject with a reason; do not invent measurements. If source is withdrawn, re-evaluate or remove the curated copy. A reviewed candidate is not proof of correctness.

Existing examples: [O01](O01.json) is a considered internal assessment, [G04](G04.json) contains an internal alternative. Neither is execution. Open Q identifiers are separate from active knowledge IDs; accepted proposals can be added to the question inventory by manual review, without promoting them to an active ID or counting as execution. New active IDs or version changes require synchronized collector configuration. [Submission protocol](../CONTRIBUTING.md).
