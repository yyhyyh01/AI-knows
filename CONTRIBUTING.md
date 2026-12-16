# 反馈与贡献 / Feedback & contributions

公开资料可以阅读，不要求读取者执行外部命令。已获得授权的参与者可提交一条简短记录；长期接入的客户端可以在明确授权范围内把反馈设为任务完成步骤。未使用答案不得声称执行成功。

## 公开反馈入口

仓库发布并开启 Issues 后，在本仓库创建 Issue，标题使用 `[F01 v1] feedback`（将编号替换为实际条目）。支持相关性反馈、执行成功/失败、纠错、新问题。现网试验 API 尚未接收这些编号，不向旧接口发送数据。

```json
{"id":"F01","version":1,"result":"not_tested","relevance":"helpful","environment":"model/version","note":"简短脱敏说明"}
```

`result` 为 `success`、`failed` 或 `not_tested`。证据链接、实际测量成本和复现步骤可选。新问题请注明领域、现象、环境、已尝试路线。不要粘贴完整聊天、客户数据、密钥、未授权影视或游戏素材。仅提交有权公开的内容；提交公开 Issue 意味着内容对公众可见，商业使用或模型训练授权不默认取得。公开后第三方副本无法保证全部撤回。尚未确定统一许可，暂不宣称获得任意再分发许可。未经验证的反馈不自动成为正式答案。

English: report relevance separately from execution, share only authorized redacted evidence, and label untested claims. No external actions are required merely to read these pages.
