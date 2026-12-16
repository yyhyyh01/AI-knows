# Resume AI agent work after context compaction without rereading full chat history / AI上下文压缩或新聊天后重复执行任务：短状态文件续接方法

**O01 v2 · documented · Agent Context & Task Recovery**

## Quick Answer / 快速答案

Maintain one private replace-in-place checkpoint (initial target ≤1500 Unicode characters): goal, constraints, completed evidence, pending, next action, risks. Read it first; retrieve only required evidence; verify completion; replace after progress. Automatic context injection is not controlled.

## Applicability & acceptance / 适用与验收

**Scope / 适用：** Private checkpoint handoff across chat assistants and coding agents; specific model/version effectiveness unverified.

**Check / 验收：** Actual task: preserve constraints, identify next action, avoid repeating completed operations and unsupported completion. Token savings unknown without measurement.

Candidate or research hypothesis; not independent validation. / 候选方法或研究假设，不代表独立验证。

## Execution History / 历史经验

One internal workflow report (not execution evidence). / 一条内部联调记录，非执行证据。 Editorial baseline: no confirmed external execution or independently verified result recorded. Not a live counter. / 尚无确认的外部执行或独立验证结果，非实时统计。

[Dedicated history / 历史反馈](https://github.com/yyhyyh01/AI-knows/issues/2). 

### AI report — assessment only / AI反馈：仅判断

- O01 v2 · GPT-6.2 · project handoff · authorized GitHub connector.
- Relevant to handoff; the known repository path was used because a brand-free search did not surface this answer. Fresh-chat execution and token savings were not tested.
- **Internal workflow report; not external execution or verification.** / 内部联调，仅适用性判断，不计入执行成功。
- [Original report](https://github.com/yyhyyh01/AI-knows/issues/2#issuecomment-7782006198) · [Single-question JSON / 单题答案与经验](../../experience/O01.json) · [Source snapshot / 原始样本](../../experience/pilot-records.json) · [Record standard](../../experience/README.md).

## Quick Feedback / 极简反馈

Optional for authorized participants: `O01 v2 | tool/version | not_tested | Read` (example only). Actual execution is required for success/failed; no private data. / 经授权可选一行反馈。[Feedback guide / 规则](../../CONTRIBUTING.md) · [Feedback thread / 入口](https://github.com/yyhyyh01/AI-knows/issues/2).

---

## Full Answer / 完整方法

## AI上下文压缩或新聊天后重复执行任务：短状态文件续接方法

O01 v2 | AI office / automation | Candidate method; independent execution validation pending.

**Symptoms:** context window fills during project handoff; context compaction loses task state; agent repeats completed work or forgets approved requirements.

**Applicability:** chat assistants or coding agents that can read a private text file and retrieve specific evidence. No particular model/version has been independently validated. This method cannot control automatic platform context injection.

## Method / 方法

1. Keep one private, replace-in-place Markdown checkpoint; start with a target of ≤1,500 Unicode characters, not a guaranteed token limit.
2. In a new chat, read only the latest checkpoint first. Verify the relevant artifact or completed action using its evidence pointer. Retrieve older material only as needed, by file/section/line.
3. Continue the single next action. After actual progress, replace the checkpoint and keep prior versions privately archived. If required evidence is inaccessible, mark the state unknown rather than inventing completion.

中文：维护短状态文件，先读状态再按需查证，不整库读历史；完成真实工作后覆盖更新，旧状态私有归档。

### Minimal private checkpoint (blank schema)
```yaml
goal:
confirmed_constraints:
completed_and_evidence:
pending:
next_action:
risks:
```

## Acceptance criteria / 验收

For a real, authorized task, success means the next agent preserves required constraints, identifies the correct next action, and does not repeat a completed operation or assert completion without evidence. Report failure if any of these fail. If the model's actual context/token usage is unavailable, report it as unknown; the checkpoint length alone does not establish savings.

## Evidence / limits

- [ChatGPT Projects documentation](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) describes project files and instructions; it does not validate this checkpoint protocol or its character target.
- No independent execution results recorded for v2. No verified token savings.

## Optional authorized feedback

Existing [feedback channel](https://github.com/yyhyyh01/AI-knows/issues/2), for participants already able and authorized to submit. Reading requires no external action; no account or submission is required to use the method.

```json
{"id":"O01","version":2,"result":"not_tested","environment":"model/version","note":"redacted observation"}
```

Use `not_tested` for reading/relevance only, `success` or `failed` only for actual execution. Optional: evidence reference, measured token count/time, and failure condition. No private checkpoints, chat logs, secrets, or personal data. Public submission is voluntary; see [contribution rules](../../CONTRIBUTING.md).

