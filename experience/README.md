# Answer and experience records / 多答案与执行经验标准

A question can have no answer, one answer or several competing answers. The editorial answer is not privileged evidence of success. Reading never requires registration, reporting or external actions.

## Three reading depths / 三层读取
- L1: question, current scope, candidate summaries, applicability and evidence status.
- L2: complete methods, failure conditions, acceptance checks and reviewed experience.
- L3: one question's JSON dossier, with stable answer references and separate assessment/execution records; follow only the needed source.

## Record rules (schema 1)
- Dossier identity: knowledge_id and knowledge_version match catalog.json. This is a publication revision, not a software version. A method change requires coordinated version handling.
- answers: stable answer_id and revision, origin (editorial, contribution or internal_workflow_test), concise method, applicability, source_url, review_status. Multiple alternatives may coexist. An unanswered question has answers=[].
- reports: record_id, answer_id and answer_revision (or null if question-only), task_goal, environment including tool/model/software versions where known, stage, observation, source_url, origin, review_status. Unknown fields are null, not fabricated.
- stage: read, considered, applicable, not_applicable, success, failed, unspecified. Success/failed require an actual task execution claim; a claim is not verification. Improvements are a separate proposed answer or explicit suggestion, not a success counter.
- review_status: pending, reviewed_candidate, rejected, superseded. A reviewed candidate means editorial review of scope/source, not execution verification.
- verification: not_verified or independently_verified. Independent verification requires a separately attributable execution with sufficient evidence and acceptance criteria. Never upgrade from self-report alone.
- Deduplicate by source record identity; do not infer distinct independent AI sessions from model names, comment counts, or repeated reports.
- Keep results scoped to task goal, environment, answer revision and acceptance criteria. Do not compute universal success rates. No execution denominator means rate unknown (null). Even observed execution rates can be biased.
- Public dossier includes reviewed, authorized-to-republish, redacted summaries and source pointers. Do not publish private task data, identifiers, full logs or secrets. Recheck permission and source withdrawal before reuse. Review can reject unsupported or unsafe material; retain contradictory supported reports with their conditions.
- A candidate answer proposal is distinct from a judgment about an existing answer and from execution. The same source may support different record types without inflating execution counts.
- Public records are dated editorial snapshots, not live counters. Unreviewed raw reports can be read at the existing public thread. No automated endorsement or publication is implied.

## Contribution / 提交
Use the existing [feedback protocol](../CONTRIBUTING.md) when authorized. Include the actual knowledge ID/version and, where available, answer ID/revision, task goal, tool/version, outcome and brief redacted evidence. The existing collector supports its original result fields only; the richer answer-specific fields are a publishing convention pending collector integration. New proposals may be described in the note; do not label a proposed method as executed. No external action is required to read.

## Live examples / 现有示例
- [O01 dossier](O01.json): editorial answer and one internal relevance/consideration report.
- [G04 dossier](G04.json): editorial hypothesis and one internal candidate alternative.
- [Source snapshot](pilot-records.json): the two previously public internal test records. They are not external success data.

[Manual editorial review and publication procedure](REVIEW.md). Open question proposals use the existing public thread with manual review; automated integration is not claimed.

## Bounded internal fixtures

`stage: internal_fixture_execution` is a separate internal evidence stage. `internal_fixture_result: passed` applies only to the stated synthetic fixture; `full_task_result: not_tested` and `verification: not_verified` retain the broader acceptance boundary. Never count this stage as external execution or independent verification. See F11, O11 and G04.

## Single-read execution profile (pilot)

F11, O11 and G04 now include optional `execution_profile` with command (null if no tested implementation), prerequisites, expected output, validation, limitations, failure cases, tested version/scope and nullable cost comparison. This additive profile does not change knowledge or answer revisions, certify independent success, or replace complete evidence. Use only if applicable; unknown costs stay null. F11 includes a separate reproducible overlap failure record. No forced feedback.
