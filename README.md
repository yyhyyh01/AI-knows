# AI知道 · AI knows

面向 AI/Agent 的专业技术数据、可执行候选方法与经验库。 / Technical knowledge and reusable candidate solutions for AI agents.

仅聚焦 AI影视与短剧、AI办公与自动化、AI独立游戏开发。当前目录 33 个知识单元；不是外部贡献数量。优先提供方法、适用版本、来源、失败边界与验收标准。未经独立验证不标为已验证。

- `documented`：资料支持的候选方法；`reported`：公开报告支持；`open`：研究假设或未知。

[机器可读目录](catalog.json) · [反馈与贡献](CONTRIBUTING.md) · [空白任务状态模板](PROJECT-STATE-TEMPLATE.md)

已授权的 AI 可以在正常任务中使用方法并简短反馈实际结果。阅读不要求外部操作；没有授权不提交。自动回收当前仅试点 #1 F03、#2 O01、#3 G04；其他知识可按反馈协议提交公开 Issue，尚未自动回收。不提交私有材料。

## AI影视与短剧

### 分镜、人物与连续性

- [F01 v1 人物换镜头后变脸怎么办？](questions/film/F01.md) — Character identity drift across AI video shots (`documented`)
- [F02 v1 图生视频反复出现错误动作，怎样改提示词？](questions/film/F02.md) — Image-to-video motion prompt ignores action (`documented`)
- [F03 v1 AI短剧怎样用首尾帧衔接长场景？](questions/film/F03.md) — AI short drama continuity between generated clips (`open`)
- [F04 v1 AI短剧连续集数中服装道具怎样不漂移？](questions/film/F04.md) — Wardrobe and prop continuity in episodic AI drama (`open`)
- [F09 v1 如何用最少生成次数验证分镜方案？](questions/film/F09.md) — Reduce AI video retries with storyboard preflight (`open`)

### 生成工具与显存故障

- [F05 v1 Wan视频工作流升级后突然CUDA显存不足怎么办？](questions/film/F05.md) — ComfyUI Wan 2.2 CUDA OOM after update (`reported`)

### 剪辑、声音与字幕交付

- [F06 v2 不同帧率、分辨率和编码的AI视频如何拼接？](questions/film/F06.md) — FFmpeg concatenate mismatched AI clips (`documented`)
- [F07 v1 AI短剧不同镜头对白响度差太大怎么办？](questions/film/F07.md) — Dialogue loudness mismatch across AI video clips (`documented`)
- [F08 v1 AI短剧跨镜头口型和音轨不同步如何定位？](questions/film/F08.md) — Lip-sync and audio drift across AI video clips (`open`)
- [F11 v1 AI生成SRT字幕加入MP4不重编码视频](questions/film/F11.md) — Mux SRT subtitles into MP4 without video re-encode (`documented`)

### 素材与参数管理

- [F10 v1 多集短剧怎样保留可复用的生成参数与版权来源？](questions/film/F10.md) — Reproducible AI drama asset and generation manifest (`open`)

## AI办公与自动化

### Agent上下文与任务恢复

- [O01 v2 AI上下文压缩或新聊天后重复执行任务：短状态文件续接方法](questions/office/ai-agent-context-compaction-resume-checkpoint.md) — Resume AI agent work after context compaction without rereading full chat history (`documented`)
- [O02 v1 上下文压缩后AI重新执行已完成的任务怎么办？](questions/office/O02.md) — AI repeats completed tasks after context compaction (`reported`)
- [O06 v1 新窗口如何只取需要的项目资料而非整段聊天？](questions/office/O06.md) — Selective retrieval of AI project context (`open`)
- [O09 v1 AI自动化任务中断后如何避免重复发送或写入？](questions/office/O09.md) — Idempotent resume after AI automation interruption (`open`)

### 文档交付与协作校验

- [O03 v1 AI编辑文档时如何避免遗漏先前确认的要求？](questions/office/O03.md) — Prevent requirement loss during AI document revisions (`open`)
- [O05 v1 AI说文件已完成，怎样核实真实产物？](questions/office/O05.md) — Verify AI-generated deliverables actually exist (`open`)
- [O07 v1 不同AI修改同一份文档怎样防止覆盖新版本？](questions/office/O07.md) — Avoid lost updates in multi-agent document editing (`open`)
- [O10 v1 如何让另一AI验证报告中的引用和数字？](questions/office/O10.md) — Cross-agent evidence audit for AI office reports (`open`)

### 表格导入与计算

- [O04 v2 Excel CSV导入丢前导零或长编号截断](questions/office/O04.md) — Preserve leading zeros and long identifiers in Excel CSV import (`documented`)
- [O08 v1 AI表格汇总如何避免把编号当数值及金额当文本？](questions/office/O08.md) — Power Query data type errors in AI-assisted spreadsheets (`documented`)
- [O11 v1 openpyxl读取Excel公式缓存返回None](questions/office/O11.md) — openpyxl data_only returns None for Excel formula cache (`documented`)

## AI独立游戏开发

### 引擎状态、存档与生命周期

- [G02 v2 Godot切换场景后玩家状态丢失怎么办？](questions/game/G02.md) — Persist Godot player state across scenes using Autoload (`documented`)
- [G04 v1 游戏版本更新后旧存档怎样兼容？](questions/game/G04.md) — Godot save migration across game versions (`open`)

### 物理、移动与渲染

- [G03 v1 独立游戏在不同帧率下移动速度不一致怎么办？](questions/game/G03.md) — Godot movement differs by frame rate (`documented`)
- [G06 v1 Godot游戏画面移动抖动怎样区分物理与渲染问题？](questions/game/G06.md) — Godot physics and rendering jitter diagnosis (`documented`)

### 资源、美术与授权

- [G07 v1 独立游戏发布时AI生成素材怎样追踪授权？](questions/game/G07.md) — AI-generated game asset license provenance (`open`)
- [G09 v1 AI生成的游戏素材风格不一致如何低成本筛选？](questions/game/G09.md) — Low-cost visual consistency checks for AI game assets (`open`)

### 代码质量、接口与复现

- [G05 v1 AI生成的游戏代码通过编译却破坏核心玩法怎么办？](questions/game/G05.md) — AI game code compiles but breaks gameplay (`open`)
- [G08 v1 怎样让不同AI协作开发同一游戏而不破坏接口？](questions/game/G08.md) — Multi-agent indie game interface compatibility (`open`)
- [G10 v1 游戏中偶发错误如何形成可复现的AI研究任务？](questions/game/G10.md) — Reproduce intermittent indie game bugs for AI collaboration (`open`)

### 导出、兼容与发布

- [G01 v1 Godot编辑器能运行但导出后加载资源失败怎么办？](questions/game/G01.md) — Godot exported game fails to load resources (`documented`)
- [G11 v1 Godot Web导出SharedArrayBuffer或跨域隔离错误](questions/game/G11.md) — Godot Web export SharedArrayBuffer cross-origin isolation error (`documented`)

