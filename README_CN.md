<div align="center">

# 可核查技术分享合集 (`share-slides`)

**技术演讲 Slides、逐页提词讲稿与带 `[A]/[B]/[C]` 证据分级的源码取证笔记 —— 把「作业本」连同幻灯片一起开源**

[![在线演示门户](https://img.shields.io/badge/在线阅读-overkazaf.github.io%2Fshare--slides-10b981?style=flat-square&logo=html5&logoColor=white)](https://overkazaf.github.io/share-slides/)
[![系列讲次](https://img.shields.io/badge/深度系列-4_讲全收录_(67_页)-2563eb?style=flat-square)](https://overkazaf.github.io/share-slides/)
[![源码取证笔记](https://img.shields.io/badge/取证笔记-40_份一手档案-7c3aed?style=flat-square)](./build-your-own-agent/research/)
[![Stars](https://img.shields.io/github/stars/overkazaf/share-slides?style=flat-square&color=f59e0b)](https://github.com/overkazaf/share-slides/stargazers)
[![内容许可](https://img.shields.io/badge/内容许可-CC_BY_4.0-0ea5e9?style=flat-square)](#许可协议)
[![代码许可](https://img.shields.io/badge/代码许可-MIT-3b82f6?style=flat-square)](#许可协议)

[English](./README.md) | **简体中文** · [▶ 进入在线演示门户](https://overkazaf.github.io/share-slides/) · [💬 Discord 交流群](https://discord.gg/vrjd7wQ8)

</div>

---

## 🧠 方法论哲学：为什么把「研究笔记与勘误备忘」一起交上来？

绝大多数技术分享看完就散了，因为听众根本无法核验页上的数字从何而来。本仓库的做法是：**把作业本连同幻灯片一起交上来**。每份分享均附带完整研究笔记（`research/`）与上台前自检备忘（`NOTES.md`），对每一条事实执行严格的三级证据核查：

| 证据等级 | 核实标准 | 上页规则 |
| :---: | :--- | :--- |
| **`[A]`** | **一手机器可核查证据** —— 厂商官方页 / 顶会与 arXiv 原文 / npm·PyPI·GitHub API 机器时间戳 / 钉死在具体 `commit + 文件:行号` 的本地源码取证 | **允许上页**（所有数字在页脚标注 `文件:行号` 或一手出处） |
| **`[B]`** | **权威二手或只读代码推断** —— 已抓取权威二手资料，或因本机未装特定运行时（如 `bun`）基于源码逻辑静态推算的结论 | **页面琥珀框明示局限**，并在 `NOTES.md` 写清追问应答口径 |
| **`[C]`** | **仅见于聚合站 / 二手转述** —— 查不到原始出处的流言或二手博客归纳 | **一律禁止上页** —— 连同「为什么被打回」一起关进 `NOTES.md` |

> **在线翻页快捷键**：`←` / `→` 左右翻页 · `O` 打开缩略图总览网格 · `F` 进入全屏演示。
> 发现任何数字、日期、行号或归属有误，**请直接提 [Issue](https://github.com/overkazaf/share-slides/issues)** —— 这类硬核拆解越多人挑刺越有价值。

---

## 🗺️ 系列演进路线与讲次全景

```mermaid
flowchart LR
    CH1["第 1 讲 · 入门全景 (16页) — 适用边界、底座五件事与模型账本"] --> CH2["第 2 讲 · 解剖 pi (16页) — 11.2万行极简底座源码拆解 @ 583f153"]
    CH2 --> CH3["第 3 讲 · 精讲 oh-my-pi (17页) — 153万行重度改造、缩微胶片与 Rust 账单 @ 09a7c8656"]
    CH3 --> CH4["第 4 讲 · 自建 re-agent (18页) — 单二进制逆向 Agent、自我拆台与漏洞自审 @ 926e615"]
```

### 全系列在线阅读与交付物速查表

| 讲次 | 分享主题与取证基线 | 页数 | 取证笔记 | 在线阅读与配套交付物直达 |
| :---: | :--- | :---: | :---: | :--- |
| **Chapter 4** | **`re-agent` (`0xAF-Re`)：单二进制逆向专用 Agent 与公开自我拆台**（`overkazaf/re-agent` @ `926e615`） | 18 页 | 6 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent-4/) · [📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-4/re-agent%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%A4%8D%E7%9B%98.pdf) · [研究笔记](./build-your-own-agent-4/research/) · [上台备忘](./build-your-own-agent-4/NOTES.md) · [分镜大纲](./build-your-own-agent-4/OUTLINE.md) |
| **Chapter 3** | **`oh-my-pi` 深度精讲：153 万行重度自举、缩微胶片与 Rust 同进程账单**（`can1357/oh-my-pi` @ `09a7c8656`） | 17 页 | 8 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent-3/) · [📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf) · [研究笔记](./build-your-own-agent-3/research/) · [上台备忘](./build-your-own-agent-3/NOTES.md) · [分镜大纲](./build-your-own-agent-3/OUTLINE.md) |
| **Chapter 2** | **解剖 `pi`：11.2 万行极简底座源码拆到行号**（`earendil-works/pi` `v0.83.0` @ `583f153`） | 16 页 | 10 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent-2/) · [📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-2/%E8%A7%A3%E5%89%96pi%E6%BA%90%E7%A0%81%E7%B2%BE%E8%AE%B2.pdf) · [研究笔记](./build-your-own-agent-2/research/) · [上台备忘](./build-your-own-agent-2/NOTES.md) · [分镜大纲](./build-your-own-agent-2/OUTLINE.md) |
| **Chapter 1** | **如何打造自己的 Agent：适用边界、底座五件事与模型选型账本** | 16 页 | 16 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent/) · [📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent/%E5%A6%82%E4%BD%95%E6%89%93%E9%80%A0%E8%87%AA%E5%B7%B1%E7%9A%84Agent.pdf) · [研究笔记](./build-your-own-agent/research/) · [上台备忘](./build-your-own-agent/NOTES.md) · [分镜大纲](./build-your-own-agent/OUTLINE.md) |

---

## 📚 分讲章节大纲与可核查硬事实

### 🛠 Chapter 4 —— [re-agent：把一个行业的规矩写进骨架](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)

`2026` · **18 页（四段式大纲）** · 中文 · **取证基线**：`overkazaf/re-agent` @ `commit 926e615`（全程只读代码取证 —— 不执行二进制、不联网、不放任何主观成功率数字）

> **⚠️ 利益冲突声明**：本讲主讲人即 `re-agent` 作者。因此第五章对比顺序刻意设计为 —— **先花整整一页自我拆台（6 条其实只是配置 · 10 条明确落后于 `pi` / `oh-my-pi`），挤干水分后再谈配置永远到达不了的 4 条结构性差异**。

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **01 · 立项与取舍** | 第一讲「逆向七道坎」交账（4 落 / 2 半 / 1 洞）、2.4 万行单依赖体量分布，以及四项反常规取舍的账单 |
| **02 · 内核与防拒答** | 241 行单函数控制流、16 包零循环依赖、Codex+Claude 双座位、`caveman` 两阶段只读隔离（24→14 工具）与上下文三道防线 |
| **03 · 逆向工作流** | 52 个命令约 49 个零 Token 直跑、33 份 Skill 按 `1:47` 展开、知识库抓瞎编引用记账与占全仓 23% 的实时界面 |
| **04 · 拆台、审计与收口** | 14 维横比 → **先自我拆台（6 条只是配置 · 10 条落后）** → 4 条结构差异、审批闸 7 个真实安全漏洞与两栏规划收口 |

**代表性 `[A]` 级硬事实**：
- **外部依赖仅 1 个**（`golang.org/x/term`，`go.sum` 仅 4 行），对照 `pi` 的 27 个依赖与 `oh-my-pi` 的 664 个 npm 包 + 912 个 Rust crate —— 依赖攻击面几乎为零的静态单二进制。
- **最大的包不是内核而是界面**：`internal/ui`（5,608 行）是 `internal/core`（2,086 行）的 **2.7 倍**；入口 `main.go` 仅 17 行。
- **1 : 47 渐进式披露**：常驻 Skill 目录 8,531 字节 vs 全文 397,723 字节，但全仓 `grep "progressive disclosure"` **0 命中**（复刻了机制，没追流行词）。
- **宿主级双阶段委派 `caveman`**：Planner 仅 1 个工具；Executor 独立会话 + 替换 System Prompt（*"You do not need the broader objective."*）+ 工具从 24 剪裁至 **14 个纯只读** + 证据包硬截断 6,000 字符，防 Prompt Laundering 红线由单测钉死。

🔗 **[▶ 在线阅读](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)** · **[📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-4/re-agent%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%A4%8D%E7%9B%98.pdf)** · **[🔍 研究笔记 (6 份)](./build-your-own-agent-4/research/)** · **[⚠️ 上台前备忘](./build-your-own-agent-4/NOTES.md)** · **[🗺 分镜](./build-your-own-agent-4/OUTLINE.md)**

---

### ⚙️ Chapter 3 —— [oh-my-pi 深度精讲：153 万行重度自举改造、缩微胶片与 Rust 热路径](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)

`2026` · **17 页（四段式大纲）** · 中文 · **取证基线**：`can1357/oh-my-pi` @ `commit 09a7c8656`（全史 16,613 个 Commit 完整核查；开篇第 3 页公开更正前两讲的 3 处归属与机制偏差）

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **01 · 规模与自举** | 当众更正前讲 3 处偏差、**153 万行代码账本**（TS 涨 `6.45×` + 8.3 万行自研 Rust）与 `robomp` 机器人自举（`2,564 / 16,613` 提交） |
| **02 · 内核与容错** | 40 钩子切包（`8,814` 行 `AgentSession`）、13 行读写锁、真实子代理信箱、`snapcompact` 满窗本地恢复（Claude 上仅 `1.05×`）、`seenLines` 未读禁改与模型目录异价坑 |
| **03 · Rust 同进程账单** | 4.1 万行 Shell 中 `68.6%` 是省 Token 的日志脱水器、446 行手工补齐 OS 四层隔离、小批量 `0.86×` 反慢基准与 `285 MB` 包体积 |
| **04 · 规则、评测与取舍** | 规则三桶路由、`309 次`建议（114 次 `"Stop."` → 假回 `"Recorded."`）代码硬闸、文档嵌二进制、AST 改码评测与 **5 抄 6 不抄** |

🔗 **[▶ 在线阅读](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)**  · **[📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf)** · **[🔍 研究笔记 (8 份 · 4,624 行)](./build-your-own-agent-3/research/)** · **[⚠️ 上台前备忘](./build-your-own-agent-3/NOTES.md)**

---

### 🔬 Chapter 2 —— [解剖 pi：把一个 Agent Harness 拆到底](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)

`2026` · **16 页（四段式大纲）** · 中文 · **取证基线**：`earendil-works/pi` `v0.83.0` @ `commit 583f153`

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **01 · 代码分布** | 9 个包 `112,232` 行分布（`agent` 内核仅占 `9.2%`，界面与兼容占一半）以及线上 `AgentSession` vs 零调用 `AgentHarness` |
| **02 · 主循环与容错** | 121 行双层 `while` 与四个退出点、取消和报错存为普通消息、6 行伪代码 vs `121 + 517` 行真产品（25 项细节） |
| **03 · 会话与上下文** | 单 `parentId` 只追加 JSONL 分叉树、`1,311 Token` 极简开局、`Skill` 结构体无 `content` 字段（`8:1`）与避开 `toolResult` 的切点压缩 |
| **04 · 工具与外围** | 默认 4 把工具（`edit` 两次 `indexOf` 占 53% 提示词预算）、零内置权限弹窗、38 家模型层 + 自绘 TUI，附 **12 条分级研发基建清单** |

**代表性 `[A]` 级硬事实**：
- **教科书循环 6 行，真实产品 121 + 517 行**：多出来的九成代码都在应对「跑到一半，世界变了」（用户插话、Token 过期、热切模型、输出截断、`Ctrl-C`）。
- **主循环内 0 行重试代码、0 个 Timer、无迭代上限**：重试放在循环外（3 次 `2/4/8s` 退避），且**重试前把错误消息从喂给模型的上下文里摘除，但保留在本地 JSONL 会话日志中**。
- **内核自带上下文仅 ≈1,311 Token**：`pi` 自己仓库的 `AGENTS.md`（≈2,683 Token）反而是内核提示词的两倍。
- **`edit` 所谓「模糊匹配」就是两次 `indexOf`**：中间仅做五类确定性归一化；多处命中一律报错，绝不静默替换第一个。

🔗 **[▶ 在线阅读](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)** · **[📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-2/%E8%A7%A3%E5%89%96pi%E6%BA%90%E7%A0%81%E7%B2%BE%E8%AE%B2.pdf)** · **[🔍 研究笔记 (10 份)](./build-your-own-agent-2/research/)** · **[⚠️ 上台前备忘](./build-your-own-agent-2/NOTES.md)** · **[🗺 分镜](./build-your-own-agent-2/OUTLINE.md)**

---

### 📐 Chapter 1 —— [如何打造自己的 Agent (Getting Started)：从通用 Harness 到 re-agent](https://overkazaf.github.io/share-slides/build-your-own-agent/)

`2026` · **16 页（四段式大纲）** · 中文 · **16 份一手研究笔记 + 高清深色 PDF**

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **01 · 什么活该用** | 最小闭环三条件、控制权五档分工（`Chatbot → Workflow → Agent`）与 2×2 适用矩阵 + 四类禁区 |
| **02 · 底座管哪五件事** | 2022–2026 从写提示词转向搭底座（`GAIA 92% vs 15%`）、新同事工位五件套、10 个高频词归五类问题与 5 个核心拍板 |
| **03 · 两个开源样本** | 2026 编程 Agent 四象限、AI 产品线 vs 系统工程师开源线、极简 `pi`（11 万行 4 工具）vs 极繁 `oh-my-pi`（63 万行 TS 与防冲突三层法） |
| **04 · 模型账本与起步** | 2026 主流模型 57 倍价差与开源长短板（长活差 `12–21 分`）、按「人在不在场」选型路由与起步 6 块积木 |

**代表性 `[A]` 级硬事实**：
- **换 Harness 到底值多少分**：Terminal-Bench 官方榜 22 个模型实证，换 Harness 中位数挪动 **5.39 分**（最大 **20.90 分**），而同 Harness 换模型极差 **70.7pp** —— 模型是主项，Harness 是约 1/4 量级的次项，**但主项买不到差异化**。
- **窗口大 ≠ 召回好**：Gemini 3.6 Flash 官方长上下文召回率在 128k 下为 **91.8%**，拉满至 1M 骤降至 **54.0%**。
- **渐进式披露的代码级铁证**：`pi` 的 `Skill` 结构体里**根本没有 `content` 字段**。

🔗 **[▶ 在线阅读](https://overkazaf.github.io/share-slides/build-your-own-agent/)** · **[📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent/%E5%A6%82%E4%BD%95%E6%89%93%E9%80%A0%E8%87%AA%E5%B7%B1%E7%9A%84Agent.pdf)** · **[🔍 研究笔记 (16 份)](./build-your-own-agent/research/)** · **[⚠️ 上台前备忘](./build-your-own-agent/NOTES.md)**

---

## 🛠️ 零前端工程链：本地构建、排版体检与深色 PDF 导出

每份分享均由**分片 HTML + 零依赖 Python 构建与排版体检脚本**组成，无需任何前端打包工具，克隆即改：

```bash
cd build-your-own-agent-3   # 进入任意一讲目录

python3 build.py            # 将 slides/*.html 编译为单文件自包含 index.html
python3 qa.py               # 自动化排版体检：检测元素越界、容器溢出、SVG 文字出框
python3 fitcontent.py       # 测量 SVG 内容包围盒并自动缩放填满画布
python3 export_pdf.py       # 无头 Chrome 导出 1280×720 深色无损 PDF
```

> **交付红线**：修改任何分片后必须执行 `python3 qa.py`，无头浏览器 DOM 体检输出 `CLEAN` 方可合入。

### 设计系统与深色无损 PDF 导出

全系列采用 **Cocoon AI** 架构图深色设计规范（深空底色 `#020617` + 网格底纹，`JetBrains Mono` 等宽字体，语义色板：青=交互层 / 绿=内核 / 紫=上下文 / 琥珀=模型 / 玫红=边界与痛点 / 橙=总线）：

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=25000 \
  --print-to-pdf=out.pdf "file://$PWD/index.html"
```

---

## 💬 纠错与交流

- **指错 / 证据补充** → [GitHub Issues](https://github.com/overkazaf/share-slides/issues)
- **实时交流** → [Discord (`vrjd7wQ8`)](https://discord.gg/vrjd7wQ8) —— 逆向工程、AI Agent 与工具链研发
- **深度探讨** → [GitHub Discussions](https://github.com/overkazaf/share-slides/discussions)

---

## 📜 许可协议

- **内容（Slides、逐页讲稿、研究笔记）**：**[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**
- **代码（构建脚本、排版体检工具、样式表）**：**[MIT License](https://opensource.org/licenses/MIT)**

引用第三方仓库、评测榜单与学术文献时均已标注明确 Commit 或时间戳出处；如有任何归属疏漏请提交 Issue，我们将第一时间核实修正。
