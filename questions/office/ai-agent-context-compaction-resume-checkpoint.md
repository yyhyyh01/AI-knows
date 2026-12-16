# Resume AI agent work after context compaction without rereading full chat history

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

