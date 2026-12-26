# 《如何打造自己的 Agent · 第三篇》· 分镜脚本 V2（四段 17 页 · 去 AI 味精炼版）
## 解剖 oh-my-pi：把底座推到 153 万行，账单有多重

> 交付形态：单文件自包含 HTML 演示（`index.html`）+ 同步导出的 `oh-my-pi深度精讲.pdf`
> 视觉设计：cocoonAI / architecture-diagram（`#020617` 暗底网格 + `JetBrains Mono` + `.nav-rail` + `.focus-card` + `.bridge`）
> 取证基准：`can1357/oh-my-pi` HEAD `09a7c8656`（`v17.2.3`，`2026-08-01`，unshallow 全史 `16,613 commit`）
> 对照基准：`earendil-works/pi` HEAD `583f153`（同日 `2026-08-01`）

---

## 四段主线与问题推进

```
封面（上一讲 11.2 万行 pi 下限 → 这一讲 153 万行 omp 上限）
  → 全讲大纲（四段结构 + [B] 口径底线）
  → 01 规模与自举（P03–05：前讲三处更正 → 6.45× 体量账本 → 2,564 提交机器人自举）
  → 02 内核与容错（P06–10：40 钩子与 13 行读写锁 → 真实子代理信箱 → 缩微胶片实算 → seenLines 未读禁改 → 模型层两处坑）
  → 03 Rust 同进程账单（P11–13：68.6% 是日志脱水器 → 重写 OS 四层隔离 → 0.86× 更慢与 285MB 三笔硬账）
  → 04 规则、评测与取舍（P14–16：三桶分流与 309 次 Stop 硬闸 → 122 篇文档嵌二进制与 AST 评测 → 五用六不用收口）
  → 致谢与第四讲预告（P17）
```

核心结论：
> **照抄功能清单没出路，学它「用对照实验和线上事故给每个决定算清代价」才有用。**

表达准则：
- **四段 17 页**：每段 3–5 个核心问题，顶部 `.nav-rail` 标位置，页尾 `.bridge` 用自然口语抛出下一页的问题。
- **数据与图表先行**：每页先给 SVG 比例/流程图（字号 `≥ 11px`）或内联比例条表 + `.focus-card` 数字，源码行号统一放进 `.s-foot`。
- **去 AI 味与字数控制**：标题不挂模板编号前缀，不用夸张黑话与感叹号；所有正文页（`s02`..`s16`）除去 `.s-foot` 的可见文本均 `≤ 560 字`。

---

## 17 页分镜表

| 页码 | 文件名 | 所属分段 | 页面标题 | 视觉主形态 | 一手出处 |
|---|---|---|---|---|---|
| 01 | `s01-cover.html` | 封面 | 解剖 oh-my-pi：把底座推到 153 万行，账单有多重 | 封面 + 三栏定位 | `09a7c8656` vs `583f153` |
| 02 | `s02-outline.html` | 大纲 | 全讲大纲：分四段算清每一层重度改造的代价 | 四列 `.outline-flow` + `[B]` 说明条 | `research/` R01–R09 |
| 03 | `s03-corrections.html` | `01 规模与自举` | 先认错再开讲：全史复核更正前讲三处偏差 | 三栏 `.focus-card` (`0 Hits` / `PNG+OCR` / `2.4天/版`) | R01 §4 · R03 §1 |
| 04 | `s04-scale.html` | `01 规模与自举` | 体量账本：TS 涨 6.45 倍，外加 18.4 万行 Rust，全仓 153 万行 | 4× `.kpi` + 同比例尺横条 SVG | `LICENSE:1-4` · `Cargo.toml:6` |
| 05 | `s05-selfhosting.html` | `01 规模与自举` | 自举闭环：15.4% 提交署名项目机器人，对内让路、对外严审 | `robomp` 四步闭环 SVG + 署名比例条表 | `python/robomp/README.md:1-22` · `CONTRIBUTING.md:28-51` |
| 06 | `s06-kernel-concurrency.html` | `02 内核与容错` | 内核切包与并发：40 钩子拆出 8,814 行大类，13 行管住读写并发 | 切包与三队列 SVG + 3× `.focus-card` | `agent-loop.ts:1026,2231,2660` · `agent-session.ts` · `turn-recovery.ts` |
| 07 | `s07-subagents.html` | `02 内核与容错` | 多智能体实情：swarm 只是半成品，真正在跑的是「注册表 + 异步信箱」 | 半成品 vs 实际底座对照 SVG + 2× `.focus-card` | `store.ts:19` · `dag.ts:63` · `agent-registry.ts:17` · `irc/bus.ts:1` |
| 08 | `s08-snapcompact.html` | `02 内核与容错` | 缩微胶片实算：Claude 上几乎不省（1.05×），真作用是爆窗本地恢复 | 四步横向 SVG + 压缩率条表 + 双 `[B]` 卡片 | `snapcompact.ts:17-33,234-273,1411-1758` · `snapcompact.rs` |
| 09 | `s09-hashline.html` | `02 内核与容错` | hashline 防改错：16 位哈希只是快照索引，「没亲眼读过的行禁改」才是真防线 | 双门决策 SVG + 2× `.focus-card` | `format.ts:104` · `snapshots.ts:148,203` · `patcher.ts:622-758` |
| 10 | `s10-model-layer.html` | `02 内核与容错` | 模型接入两处坑：同名模型 69% 价格不同，弃原生调工具代码涨 4.6 倍 | 双栏大数字卡 + 分裂比例表 + 三类故障清单 | `models.json` · `owned-stream.ts:19` · `glm.ts:403` · `agent-loop.ts:1500` |
| 11 | `s11-rust-shell.html` | `03 Rust 同进程账单` | 4.1 万行 Shell 拆解：68.6% 不是 Shell，是省 Token 的日志脱水器 | `68.6% vs 31.4%` + Top7 过滤器 SVG + 2× `.focus-card` | `crates/pi-shell/src` · `Cargo.toml:323` · `minimizer/plan.rs:85` |
| 12 | `s12-inproc-cost.html` | `03 Rust 同进程账单` | 同进程化代价：操作系统白送的 4 层隔离失效，靠 446 行手工补齐 | `assert!` 代码框 + 四维隔离对照表 | `pi-shell/src/shell.rs:2598` · `pi-uutils-ctx/src/lib.rs:28-44,256` |
| 13 | `s13-rust-bill.html` | `03 Rust 同进程账单` | 基准与三笔硬账：小批量上 Rust 反慢 0.86×，安装包涨到 285 MB | `native-vectors` 4 行跑分表 + 3× `.focus-card` | `native-vectors.bench.json` · `docs/porting-to-natives.md:173` |
| 14 | `s14-rules-guardrails.html` | `04 规则、评测与取舍` | 提示词管不住模型：规则分三桶省预算，309 次 Stop 逼出代码硬闸 | 三桶分流 SVG + `#3520` 309 次 Stop / `mnemopi` 卡 | `rulebook-matching-pipeline.md:187` · `emission-guard.ts:1-22` · `vector-index.ts:43` |
| 15 | `s15-culture-eval.html` | `04 规则、评测与取舍` | 文档与量化习惯：122 篇塞进二进制，自建评测集抓出真短板 | 3× 工程习惯卡 + 6 模型评测表（带 `[B]`） | `docs-index.ts:1` · `ci-test-ts.ts:69` · `all_models_results.json` |
| 16 | `s16-takeaways.html` | `04 规则、评测与取舍` | 全讲收口：立刻能用的 5 条习惯 vs 别硬搬的 6 个包袱 | 左右双栏 `5 用 vs 6 不用` 清单（带 `[B]`） | `AGENTS.md:35,239` · `infra/docs/README.md:70` · `stats/src/server.ts:304` |
| 17 | `s17-thanks.html` | 致谢 | 谢谢 · 8 份源码取证笔记开源核查 | 封底 + 开源取证与社区链接 | `research/` 8 份笔记 |

---

## 五条完整保留的 `[B]` 诚实口径（对照 `NOTES.md` §五）

1. **`P08` `chars/token` 压缩率表 `[B]`**：按 `geometry():1411-1419` 与 `familyBilling():234-247` 公式手算（基线 `4.0` 取自注释，换 `3.5` 上浮 `5%–25%`），本机未装 `bun` 非实测。
2. **`P08` OCR `f1`（`.351 → .806`）`[B]`**：引自 `snapcompact.ts:17-33, 255-273` 源码注释，非本次实跑；同时区分单帧字符降 `11.9×` 与 `chars/token` 降 `÷7.8`。
3. **`P06–07` 上游同步时间差与 README 口径**：`docs/porting-from-pi-mono.md` 记录同步点 `2026-03-22`，对比 `pi` `2026-08-01`（`583f153`）未见对应实现不等于 `omp` 主动删除；`P07` README 描述引用标 `[B]`。
4. **`P15` `typescript-edit-benchmark` 成绩 `[B]`**：引自仓库 `all_models_results.json` 快照，未标样本量与生成时间，非本次实跑。
5. **`P16` 第⑥条 `stats` 面板监听地址 `[B]`**：`packages/stats/src/server.ts:304` `Bun.serve({ port })` 漏传 `hostname` 且 `CORS "*"` 为读码所见；「默认绑 `0.0.0.0`」为读码推断，本机无 `bun` 未实跑。
