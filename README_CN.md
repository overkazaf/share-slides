<div align="center">

# 可核查技术分享合集 (`share-slides`)

**技术演讲 Slides、逐页提词讲稿与带 `[A]/[B]/[C]` 证据分级的源码取证笔记 —— 把「作业本」连同幻灯片一起开源**

[![在线演示门户](https://img.shields.io/badge/在线阅读-overkazaf.github.io%2Fshare--slides-10b981?style=flat-square&logo=html5&logoColor=white)](https://overkazaf.github.io/share-slides/)
[![系列讲次](https://img.shields.io/badge/深度系列-4_讲全收录_(117_页)-2563eb?style=flat-square)](https://overkazaf.github.io/share-slides/)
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
    CH1["第 1 讲 · Getting Started (27页) — 七层Agent栈、官方榜实证与逆向七道坎"] --> CH2["第 2 讲 · 解剖 pi (28页) — 11.2万行极简 Harness 源码逐层拆解 @ 583f153"]
    CH2 --> CH3["第 3 讲 · 精讲 oh-my-pi (32页) — 153万行自举巨兽、缩微胶片上下文与 Rust 热路径 @ 09a7c8656"]
    CH3 --> CH4["第 4 讲 · 自研 re-agent (30页) — 零冗余静态单二进制逆向专用 Agent 自我拆台与架构 @ 926e615"]
```

### 全系列在线阅读与交付物速查表

| 讲次 | 分享主题与取证基线 | 页数 | 取证笔记 | 在线阅读与配套交付物直达 |
| :---: | :--- | :---: | :---: | :--- |
| **Chapter 4** | **`re-agent` (`0xAF-Re`)：把一个行业的规矩写进骨架**（`overkazaf/re-agent` @ `926e615`） | 30 页 | 6 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent-4/) · [研究笔记](./build-your-own-agent-4/research/) · [上台备忘](./build-your-own-agent-4/NOTES.md) · [分镜大纲](./build-your-own-agent-4/OUTLINE.md) |
| **Chapter 3** | **`oh-my-pi` 深度精讲：153 万行自举、缩微胶片与 Rust 热路径**（`can1357/oh-my-pi` @ `09a7c8656`） | 32 页 | 8 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent-3/) · [📱 移动阅读版](https://overkazaf.github.io/share-slides/build-your-own-agent-3/m.html) · [🎙️ 提词器](https://overkazaf.github.io/share-slides/build-your-own-agent-3/prompter.html) · [📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf) |
| **Chapter 2** | **解剖 `pi`：把一个 Agent Harness 拆到底**（`earendil-works/pi` `v0.83.0` @ `583f153`） | 28 页 | 10 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent-2/) · [研究笔记](./build-your-own-agent-2/research/) · [上台备忘](./build-your-own-agent-2/NOTES.md) · [分镜大纲](./build-your-own-agent-2/OUTLINE.md) |
| **Chapter 1** | **如何打造自己的 Agent：从通用 Harness 到 `re-agent`**（锚定 npm/PyPI/GitHub 机器时间戳） | 27 页 | 16 份 | [▶ 在线演示](https://overkazaf.github.io/share-slides/build-your-own-agent/) · [📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent/%E5%A6%82%E4%BD%95%E6%89%93%E9%80%A0%E8%87%AA%E5%B7%B1%E7%9A%84Agent.pdf) · [研究笔记](./build-your-own-agent/research/) · [上台备忘](./build-your-own-agent/NOTES.md) |

---

## 📚 分讲章节大纲与可核查硬事实

### 🛠 Chapter 4 —— [re-agent：把一个行业的规矩写进骨架](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)

`2026` · **30 页** · 中文 · **取证基线**：`overkazaf/re-agent` @ `commit 926e615`（全程只读代码取证 —— 不执行二进制、不联网、不放任何主观成功率数字）

> **⚠️ 利益冲突声明**：本讲主讲人即 `re-agent` 作者。因此第五章对比顺序刻意设计为 —— **先花整整一页自我拆台（6 条其实只是配置 · 10 条明确落后于 `pi` / `oh-my-pi`），挤干水分后再谈配置永远到达不了的 4 条结构性差异**。

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **CH1 · 起手交账** | 第一讲「逆向工程七道坎」逐条交账：4 条已落地 · 2 条半 · 1 条仍有洞 |
| **CH2 · 灵感与账单** | `pi` 给结构 / `oh-my-pi` 给代价意识 / Claude Code 给 Skill 格式；四个背道而驰的选择，每个亮出工程账单 |
| **CH3 · 实现原理** | 一个函数装下全部控制流 · 包依赖倒置 · Planner/Executor 双座位 · `caveman` 宿主级隔离委派 · 上下文三道闸 |
| **CH4 · 功能盘点** | 52 个命令里约 49 个**零 Token 消耗**；24 工具 / 33 Skill；知识库给幻觉引用专门记账 |
| **CH5 · 三方对比** | 实测矩阵 → **公开自我拆台** → 剩下的 4 条结构性差异 |
| **CH6 · 端到端样例** | 正例与反例各跑一轮 + 4 个能精准对回 `SKILL.md` 行号的真实逆向场景 |
| **CH7 · 代价与收口** | 安全闸的 7 个漏洞全摊开；明写的未来规划只有一句；四讲总收口 |

**代表性 `[A]` 级硬事实**：
- **外部依赖仅 1 个**（`golang.org/x/term`，`go.sum` 仅 4 行），对照 `pi` 的 27 个依赖与 `oh-my-pi` 的 664 个 npm 包 + 912 个 Rust crate —— 依赖攻击面几乎为零的静态单二进制。
- **最大的包不是内核而是界面**：`internal/ui`（5,608 行）是 `internal/core`（2,086 行）的 **2.7 倍**；入口 `main.go` 仅 17 行。
- **1 : 47 渐进式披露**：常驻 Skill 目录 8,531 字节 vs 全文 397,723 字节，但全仓 `grep "progressive disclosure"` **0 命中**（复刻了机制，没追流行词）。
- **宿主级双阶段委派 `caveman`**：Planner 仅 1 个工具；Executor 独立会话 + 替换 System Prompt（*"You do not need the broader objective."*）+ 工具从 24 剪裁至 **14 个纯只读** + 证据包硬截断 6,000 字符，防 Prompt Laundering 红线由单测钉死。

🔗 **[▶ 在线阅读](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)** · **[🔍 研究笔记 (6 份)](./build-your-own-agent-4/research/)** · **[⚠️ 上台前备忘](./build-your-own-agent-4/NOTES.md)** · **[🗺 分镜](./build-your-own-agent-4/OUTLINE.md)**

---

### ⚙️ Chapter 3 —— [oh-my-pi 深度精讲：153 万行自举巨兽、缩微胶片与 Rust 热路径](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)

`2026` · **32 页** · 中文 · **取证基线**：`can1357/oh-my-pi` @ `commit 09a7c8656`（全史 16,613 个 Commit 完整核查；开篇第 3 页公开更正前两讲的 3 处归属与机制偏差）

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **开篇与公开勘误** | 取证口径交代，并**正面更正前讲 3 处错误**（`FORK.md` 真实出处、`snapcompact` 缩微胶片机制、`xd://` 虚拟设备取代 BM25 工具发现） |
| **CH1 · 体量与血统** | 三层演进血统、**153 万行代码全景**（TS 6.45×、自研 Rust 8.4 万行、Python 8.3 万行）与 `omp` 用 `omp` 开发 `omp` 自举回路（`2,564 / 16,613` Commit 署名机器人） |
| **CH2 · 内核与钩子** | 主循环骨架未变，可插拔钩子从 **8 暴涨至 40**；纯内核切包重构；Abort 四信号状态机；现场打假 `metaharness` 与 `swarm` 过度宣传 |
| **CH3 · 上下文与 Hashline** | `snapcompact` 本质是**缩微胶片**（文本 → 点阵字体 → PNG → Vision OCR 读回）；为何主动砍掉 **8 倍**压缩率（`165k → 14k` 字符/帧换取 OCR F1 `.351 → .806`）；`hashline` 真防线在 `seenLines` |
| **CH4 · 模型与方言层** | **543 个同名模型**中 376 个价格不一致、254 个窗口不一致；`dialect` 层如何为 Native Tool Call 幻觉吞参数与双通道抢答兜底 |
| **CH5 · Rust 热路径** | 4 万行 Shell 模块里 69% 在做输出瘦身（省 Token 与注意力而非 CPU）；同进程化打破的 POSIX 假设；以及小 Payload 下 Rust **0.86× 更慢**的诚实 Benchmark |
| **CH6 · 规则与事故** | Frontmatter 三桶路由，以及复盘 **309 次 `"Stop."`** 事故：规则必须落到宿主代码里，且抑制动作必须对模型不可见 |
| **CH7 · 文化与收口** | 把文档编译进二进制给 Agent 自己读；**能抄走的 5 条设计** vs **千万别抄的 6 条坑** |

🔗 **[▶ 在线阅读](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)** · **[📱 移动端阅读器](https://overkazaf.github.io/share-slides/build-your-own-agent-3/m.html)** · **[🎙️ 演讲提词器](https://overkazaf.github.io/share-slides/build-your-own-agent-3/prompter.html)** · **[📄 PDF 下载](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf)** · **[🔍 研究笔记 (8 份 · 4,624 行)](./build-your-own-agent-3/research/)** · **[⚠️ 上台前备忘](./build-your-own-agent-3/NOTES.md)**

---

### 🔬 Chapter 2 —— [解剖 pi：把一个 Agent Harness 拆到底](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)

`2026` · **28 页** · 中文 · **取证基线**：`earendil-works/pi` `v0.83.0` @ `commit 583f153`

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **CH1 · 起手体量** | 9 个包 / 11.2 万行体量表；核心结构事实：它其实有**两套**编排层 |
| **CH2 · 主循环** | 双层 `while` 与四个判停点；中断与出错不靠抛异常 |
| **CH3 · 会话树** | 一个 `parentId` 撑起整棵分支会话树；同步写 JSONL 与崩溃恢复路径 |
| **CH4 · 上下文** | System Prompt 组装、压缩切点算法与 SKILL 渐进式披露 |
| **CH5 · 工具层** | 定义 7 个默认给 4 个；`edit` 确定性匹配算法；「没有权限弹窗」源码复核 |
| **CH6 · 外壳生态** | 33 个扩展钩子、两万行模型接入层与一万四千行自绘 TUI |
| **CH7 · 抄作业清单** | **12 条可直接抄走的设计清单**，每条标注 `路径:行号` 与落地成本 |

**代表性 `[A]` 级硬事实**：
- **教科书循环 6 行，真实产品 121 + 517 行**：多出来的九成代码都在应对「跑到一半，世界变了」（用户插话、Token 过期、热切模型、输出截断、`Ctrl-C`）。
- **主循环内 0 行重试代码、0 个 Timer、无迭代上限**：重试放在循环外（3 次 `2/4/8s` 退避），且**重试前把错误消息从喂给模型的上下文里摘除，但保留在本地 JSONL 会话日志中**。
- **内核自带上下文仅 ≈1,311 Token**：`pi` 自己仓库的 `AGENTS.md`（≈2,683 Token）反而是内核提示词的两倍。
- **`edit` 所谓「模糊匹配」就是两次 `indexOf`**：中间仅做五类确定性归一化；多处命中一律报错，绝不静默替换第一个。

🔗 **[▶ 在线阅读](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)** · **[🔍 研究笔记 (10 份)](./build-your-own-agent-2/research/)** · **[⚠️ 上台前备忘](./build-your-own-agent-2/NOTES.md)** · **[🗺 分镜](./build-your-own-agent-2/OUTLINE.md)**

---

### 📐 Chapter 1 —— [如何打造自己的 Agent (Getting Started)：从通用 Harness 到 re-agent](https://overkazaf.github.io/share-slides/build-your-own-agent/)

`2026` · **27 页** · 中文 · **16 份一手研究笔记 + 高清深色 PDF**

| 章节 | 核心拆解内容 |
| :---: | :--- |
| **CH1 · 定义** | Agent 的最小闭环与决策权移交谱系 |
| **CH2 · 演进** | 2022–2026 机器时间戳演进脉络（锚定 npm/PyPI/GitHub API）与关键人物谱 |
| **CH3 · 原理** | 七层技术栈 · Harness · Loop/Graph Engineering · Context Engineering · SKILL · 工具 · 五种 Workflow · 多智能体之争 · 六类扩展点 · 记忆与纠偏 |
| **CH4 · 场景** | 适用场景矩阵与四条硬工程红线 |
| **CH5 · 全景** | 主流 Coding Agent 四象限坐标 |
| **CH6 · 样本** | `pi` 的「刻意不做」清单与下游重型化权衡 |
| **CH7 · 实践** | 模型选型实证依据、**逆向工程的七道坎**与 `re-agent` 破题思路 |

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
python3 prompter.py         # 生成双屏演讲提词器页面 (针对含 script/ 的讲次)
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
