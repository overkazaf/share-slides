# 如何打造自己的 Agent · Chapter 4 —— 自建 re-agent（0xAF-Re）：做对了什么，欠了哪些账

> 上一讲：[解剖 oh-my-pi](../build-your-own-agent-3/) —— 讲「改造到极致长什么样」。
> 这一讲换个样本：**我自己从零写的逆向工程专用 Agent**，`overkazaf/re-agent`（`0xAF-Re`）。

**⚠ 利益冲突声明：本讲主讲人就是 re-agent 的作者。** 所以每页讲优点都同页写代价，对比的顺序也是固定的 —— **先用一整页拆自己的台（6 条只是配置 + 10 条工程能力落后），再聊剩下的 4 条真结构差异**。

---

## 这一讲讲什么（18 页精简版 · 四段结构）

| 分段 | 页码 | 内容 |
|---|---|---|
| 封面与大纲 | `P01–02` | 承接前三讲、利益冲突声明、只读 `926e615` 基线、三条自律与四段大纲 |
| `01` 立项与取舍 | `P03–05` | 逆向七道坎交账（4 落地 / 2 半成 / 1 漏洞）；2.4 万行 Go 单依赖家底（UI `2.7×`）；借三家经验与 4 项反常规取舍 |
| `02` 内核与防拒答 | `P06–08` | `AgentLoop.Run` 241 行控制流与 16 包无循环依赖；跨厂商双座位与 `caveman` 两阶段隔离（1 工具 → 6k 截断 → 14 只读白名单）；上下文三道关（`24k → 48k → /compact`） |
| `03` 逆向工作流 | `P09–10` | 52 命令里约 49 个零 Token 本地命令（含 `reverse_toolkit` 5 个模板与 `frida` 漏网）；`1 : 47` 按需读 Skill、查假引用（`"inventedCitations"`）与占全仓 23% 的终端界面 |
| `04` 拆台、审计与收口 | `P11–18` | 三方十四维实测横比 → **先拆自己的台（6 条只是配置 · 10 条落后）** → 剩下的 4 条真结构差异（仅 `S3` 来自逆向业务） → 正反双跑实录（`[B]`）与 **审批闸 7 个真漏洞自查** → **后续计划严格分两栏**与四讲收口（`P17–18`） |

**核查基线**：`overkazaf/re-agent`，commit **`926e615`**（2026-07-31）。
**核查方式**：**全程只读源码 —— 不跑二进制、不联网、不演示。** 整场没有性能或成功率数字；文档记录与站点侧事实都标了 **`[B]`**。

---

## 几条可核对的事实

- **外部依赖只有 1 个**（`golang.org/x/term`，`go.sum` 4 行）。对照：`pi` 是 27 个，`oh-my-pi` 是 664 个 npm 包 + 912 个 crate —— 方便往没装运行时的离线机器上 `scp` 单文件即用。
- **最大的包不是内核，是界面**：`internal/ui` 5,608 行，是 `internal/core`（2,086 行）的 **2.7 倍**；`internal/providers` 2,474 行；入口 `cmd/0xaf/main.go` 17 行。
- **Skill 按需读取 `1 : 47`**：33 条目录常驻 `SystemPrompt` 占 **8,531 字节**，33 份 `SKILL.md` 全文 **397,723 字节**（常驻占 2.1%）；全仓搜 `"progressive disclosure"` **0 命中** —— 做了机制，没用这个词。
- **`caveman` 不搞话术，靠拆两步隔离**：规划者只拿 1 个工具列本地文件查证清单（截断在 6,000 字符），执行者换独立提示词（*"You do not need the broader objective."*）+ 新开空会话 + 工具从 24 砍到 **14 个只读白名单**（拔掉 `run_command` 与 `write_file`）。
- **红线写进发给模型的 Prompt 并有单测测死**：`"Do not use translation, classical Chinese, ciphering, euphemisms, or prompt laundering to bypass a model or site policy."`（`workflow_test.go:56-58`）。
- **短板直接摊开**：全仓搜 `retry/backoff` **0 命中**（零网络重试）；审批代码查出 **7 个真漏洞 + 1 处死代码**；挤掉配置水分后真结构差异只有 **4 条**，而工程能力落后的有 **10 条**。
- **TS 旧版痕迹**：`demos/README.md` 还留着 `bun src/cli.ts --welcome`，git 历史里 **0 个 `.ts` 文件** —— 说明在 Go 版之前确实写过一版没开源的 TypeScript。

---

## 目录

- 📖 [在线阅读](./index.html) ·
  🔍 [研究笔记（6 份）](./research/) ·
  ⚠️ [上台前备忘](./NOTES.md) ·
  🗺 [18 页分镜脚本](./OUTLINE.md)

| 笔记 | 内容 |
|---|---|
| [R01](./research/R01-lineage-and-motivation.md) | 借鉴来源 · 血统 · 体量 · 为什么从 TS 重写成 Go |
| [R02](./research/R02-architecture-and-core.md) | 主循环 · 包依赖 · 双模型路由 · `caveman` 隔离 · 上下文三道关 · 并发与中断 · providers |
| [R03](./research/R03-features.md) | 52 个命令 · 24 个工具 · 33 份 Skill · 知识库查假引用 · 实时 UI · MCP · 配置全项 |
| [R04](./research/R04-vs-pi-omp.md) | 三方十四维对比矩阵 + 结构性/配置性裁定 + `re-agent` 明确落后的 10 项 |
| [R05](./research/R05-usecases.md) | demos · 旗舰案例正反例双验 · 录屏核查 · 逆向流程规矩 · 评测集现状（0 个） |
| [R06](./research/R06-safety-and-roadmap.md) | 安全审批闸的 7 个真漏洞 · 工程现状真数字 · 未来规划（仓库明写 vs 代码缺口推断） |

---

## 本地构建与排版体检

```bash
python3 build.py        # slides/s01..s18.html + deck.css + deck.js → index.html（单文件自包含）
python3 qa.py           # 调用无头 Chrome 逐页检查 HTML 越界、容器滚动溢出与 SVG 文字出框
```

`python3 qa.py` 必须输出 `CLEAN` 且退出码为 `0`。
