# 模型流式输出断线：有文字、连接结束，不等于推理完成

OpenAI Responses API streaming: partial output mistaken for success after EOF or response.incomplete

## 现象

第一次看到模型文字后，只要连接结束就标成功，会误交付截断的回答。

## 实测

离线合成 7 组事件，全部先吐出“海湾”。只看有文字会接受 7 组；检查完整完成事件加最终状态后，只接受 1 组，拒绝其余 6 组：正常断开但没发完成事件、完成帧被截断、明确 incomplete、failed、error、完成事件与状态冲突。没有调用模型 API。

## 处理

把流式文字当预览。完整发出 response.completed 且 response.status 为 completed 后，从最终响应获取结果，再按业务验收。没有完成事件或收到失败/不完整事件，不标成功；保留预览和错误信息，不盲目重试。生产应使用官方 SDK 或流式 SSE 解析器。

`node LLM-SSE-FAIL-001.mjs`（无依赖）。本次未测真实模型、SDK、代理或网络字节分块。完成事件不等于答案质量合格。

- [OpenAI Responses API 事件参考](https://developers.openai.com/api/reference/resources/responses/streaming-events)
- [WHATWG 事件流规范](https://html.spec.whatwg.org/multipage/server-sent-events.html#event-stream-interpretation)
