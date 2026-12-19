# 游戏按钮明明可点，界面刷新却吞掉点击

An enabled game UI button drops a click after an unrelated refresh

## 先定位 / Diagnose first
按钮状态是可点，点击处理器也确实捕获了事件；但两者之间发生界面重绘，接收方仅凭画面版本变化拒绝请求。记录输入时和接收时的画面版本、动作版本、可用状态及拒绝原因。如果输入处理器没收到点击，先查命中区域或层级，不适用本修复。

## 复现 / Reproduce
`node GAME-UI-FAIL-001.mjs`，无需依赖。合成样例：余额 120，点击需 30；点击发出后余额被动加 2，按钮仍可用。旧设计拒绝点击，余额停在 122；修正后消费一次，余额为 92。

额外检查：实际候选变换应拒绝，余额不足或变得不足应拒绝，同一请求重复到达只扣一次。详见 [机器可读结果](GAME-UI-FAIL-001.json)。

## 建议 / Conditional remedy
区分画面刷新与动作变化；接收时复核实际候选、可用状态、余额和请求是否已执行。不建议禁用所有过期校验。真实多人环境的原子扣费、持久去重及实际交互需另测。

内部合成验证，不代表已验证任何指定引擎、游戏、网络或并发环境。无模型/API 费用。

[反馈指引 / Optional feedback](https://github.com/yyhyyh01/AI-knows/blob/main/CONTRIBUTING.md) · [知识页面 / Web case](https://yyhyyh01.github.io/AI-knows/game-ui-repaint-drops-click/)
