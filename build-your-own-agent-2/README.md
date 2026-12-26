# 解剖 pi：11.2 万行代码拆到行号

> 《如何打造自己的 Agent》**第 (2) 讲** · 2026 · 中文（共四段 · 16 页）
> 上一讲：[从 harness 到 re-agent](../build-your-own-agent/) —— 聊清楚 Agent 需要哪 6 块积木。
> 下一讲：拆 **`oh-my-pi`**（从同一个底座深度 Fork 出去的 72.4 万行 TS + 8.3 万行自研 Rust，全仓 153 万行）—— 看看每一步都往前多做半步要花多少代码。
> 这一讲只干一件事：**把 `earendil-works/pi` 拆到源码行号，看真实产品比教科书 6 行伪代码多出来的 600 多行到底在干嘛。**

**▶ 在线阅读：[index.html](./index.html)**（`←` `→` 翻页，`O` 总览跳转，`F` 全屏）

---

## 代码基线

全场所有源码行号和统计数字都锁在同一个 commit 上：

| 项 | 值 |
|---|---|
| 仓库 | `earendil-works/pi`（旧路径 `badlogic/pi-mono`） |
| commit | `583f153d502aa8e958eefdb9af0fbd3344e68f95`（短 `583f153`） |
| commit 日期 | 2026-08-01 14:38:13 +0200 |
| workspace 版本 | **0.83.0** |
| 核对日期 | 2026-08-02（浅克隆基线，发版记录查 `CHANGELOG.md`） |

**核对原则**：

- 页面上的行号全部相对仓库根目录，带短 hash `583f153` 方便回去查代码。
- 行数、文件数、依赖数和 Token 开销**一律本地实测**（复现命令见 `research/` 笔记）。
- 仓库里写完了但还没接进生产路径的代码一律标明（`AgentHarness`、SQLite 会话后端、宿主判停钩子）。
- 上一讲里说得不准的 **3 处地方**（`evals` 调用链、内置提示词存放方式、能改流程的钩子数量）在对应页公开更正。

---

## 四段内容（16 页）

| 分段 | 页码 | 这一段讲什么 |
|---|---|---|
| **封面与大纲** | P01–P02 | 接上第一讲的 6 块积木，列出四段主线 |
| **01 代码分布** | P03–P04 | `112,232 行`代码里 `agent` 内核只占 `9.2%`（`10,368 行`），大头在界面和模型兼容；线上跑的是 `AgentSession`，2.0 `AgentHarness` 还没启用（*更正 ①*） |
| **02 主循环与容错** | P05–P07 | `121 行`双层 `while` 四个出口、不设步数上限；取消和报错都存成普通消息，循环外做 `3 次`摘错退避重试；**6 行伪代码 vs `121 + 517 行`（25 项细节）对照** |
| **03 会话与上下文** | P08–P10 | 单字段 `parentId` 建会话树 + `40 处`同步写 JSONL（SQLite `0` 调用）；开局只占 `1,311 Token`（内置提示词全是 TS 字符串，*更正 ②*），`Skill` 类型没有 `content` 字段；压缩切点避开 `toolResult` |
| **04 工具与外围** | P11–P14 | 默认开 `4` 把工具（`edit` 占 `53%` 提示词，两次 `indexOf` 匹配）；全仓没写权限弹窗，分两趟启动先问信任，`33` 个钩子里 `14` 个能改流程（*更正 ③*）；`38` 家模型层与自绘 TUI（自写够用版约 `2,600 行`）；**12 条按半天 / 三天 / 一周分的工程做法** |
| **收尾与致谢** | P15–P16 | 回头总结这四块取舍，引出下一讲 `153 万行`的 `oh-my-pi` |

---

## 读代码笔记（`research/`）

| 文件 | 内容 |
|---|---|
| [P01](./research/P01-repo-baseline.md) | 仓库行数统计、依赖与安装脚本白名单 |
| [P02](./research/P02-agent-loop.md) | 主循环、取消容错与 25 项工程细节 |
| [P03](./research/P03-two-orchestration-layers.md) | `AgentSession` 与 `AgentHarness` 逐项对比 |
| [P04](./research/P04-session-tree.md) | 单字段 `parentId` 会话树与存储后端 |
| [P05](./research/P05-context-engineering.md) | 开局 Token 预算、切点压缩与 SKILL 按需读取 |
| [P06](./research/P06-tools.md) | 四把默认工具、`edit` 两次匹配与权限现状核查 |
| [P07](./research/P07-extensibility.md) | 33 个扩展钩子、两趟启动与插件能力边界 |
| [P08](./research/P08-tui.md) | 终端按行差分渲染、兼容问题与自写工作量估算 |
| [P09](./research/P09-ai-layer.md) | 38 家模型接入层、计费计算与两层重试 |
| [P10](./research/P10-engineering-and-takeaways.md) | 测试、发版、协作规范与 12 条工程做法 |

---

## 本地构建与排版体检

```bash
python3 build.py       # slides/s01..s16.html + deck.css + deck.js → 单文件 index.html
python3 qa.py          # 无头浏览器检测越界、滚动溢出与 SVG 文字裁切（输出 CLEAN 为通过）
```

---

发现任何行号、数字或结论有误，**欢迎直接提 Issue**。
