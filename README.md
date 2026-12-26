<div align="center">

# Verifiable Tech Talks & Source-Forensics Slides (`share-slides`)

**Interactive Slide Decks, Speaker Teleprompters, and Audit-Graded First-Hand Source-Forensics Notes on AI Agent Harnesses & Reverse-Engineering Toolchains**

[![Live Slide Portal](https://img.shields.io/badge/Live_Slides-overkazaf.github.io%2Fshare--slides-10b981?style=flat-square&logo=html5&logoColor=white)](https://overkazaf.github.io/share-slides/)
[![Decks](https://img.shields.io/badge/Series_Decks-4_Chapters_(67_Slides)-2563eb?style=flat-square)](https://overkazaf.github.io/share-slides/)
[![Forensics Notes](https://img.shields.io/badge/Forensics_Notes-40_Audited_Files-7c3aed?style=flat-square)](./build-your-own-agent/research/)
[![Stars](https://img.shields.io/github/stars/overkazaf/share-slides?style=flat-square&color=f59e0b)](https://github.com/overkazaf/share-slides/stargazers)
[![Content License](https://img.shields.io/badge/Content-CC_BY_4.0-0ea5e9?style=flat-square)](#license)
[![Code License](https://img.shields.io/badge/Code-MIT-3b82f6?style=flat-square)](#license)

**English** | [简体中文](./README_CN.md) · [▶ View Live Slide Portal](https://overkazaf.github.io/share-slides/) · [💬 Discord Community](https://discord.gg/vrjd7wQ8)

</div>

---

## 🧠 Methodology Philosophy: "Turn In Your Workbook With the Slides"

Most technical talk decks become unverifiable folklore the moment the speaker leaves the stage. This repository enforces an opposite contract: **every slide deck ships alongside its raw research workbook, commit-pinned source forensics, rejected claims, and public errata**.

Every factual assertion in `research/` is tagged with a strict **three-tier evidentiary grade**:

| Grade | Evidentiary Standard | Slide Policy |
| :---: | :--- | :--- |
| **`[A]`** | **Primary Machine-Verified Evidence** — Official vendor documentation, peer-reviewed arXiv papers, npm/PyPI/GitHub API machine timestamps, or deterministic local source inspection pinned to `commit + file:line` | **Allowed on slides** (every number cites `path:line` or primary source in the slide footer) |
| **`[B]`** | **Credible Secondary / Unexecuted Code-Read Inference** — Fetched from authoritative secondary sources or inferred statically when runtime prerequisites (e.g., `bun`) are deliberately omitted | **Flagged explicitly** with amber limitation callouts on slides and detailed caveats in `NOTES.md` |
| **`[C]`** | **Aggregator / Unverified Hearsay** — Claims found only in secondary reposts or unverified blog summaries | **Strictly banned from slides** — quarantined in `NOTES.md` with the exact reason it was rejected |

> **Keyboard Controls in Live Decks**: `←` / `→` to navigate slides · `O` for thumbnail overview grid · `F` for fullscreen presentation.
> Spot a misattribution, stale line count, or flawed measurement? **[Open an Issue](https://github.com/overkazaf/share-slides/issues)** — public falsifiability is the point.

---

## 🗺️ Curriculum & Series Architecture

```mermaid
flowchart LR
    CH1["Ch.1 Getting Started (16 Slides) — Boundaries, 5 Harness Decisions & Model Ledger"] --> CH2["Ch.2 Dissecting pi (16 Slides) — Bare-Metal Teardown of pi v0.83.0 @ 583f153"]
    CH2 --> CH3["Ch.3 Deep Dive: oh-my-pi (17 Slides) — 1.53M LoC, Microfilm Context, Rust Costs @ 09a7c8656"]
    CH3 --> CH4["Ch.4 Building re-agent (18 Slides) — Static Go Reverse-Engineering Agent & Self-Teardown @ 926e615"]
```

### Quick Deck Matrix

| Deck | Topic & Forensics Target | Slides | Audited Notes | Live Viewing & Deliverables |
| :---: | :--- | :---: | :---: | :--- |
| **Chapter 4** | **`re-agent` (`0xAF-Re`)**: Static Go Reverse-Engineering Agent & Public Self-Teardown (`commit 926e615`) | 18 | 6 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-4/) · [📄 PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-4/re-agent%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%A4%8D%E7%9B%98.pdf) · [Notes](./build-your-own-agent-4/research/) · [Memo](./build-your-own-agent-4/NOTES.md) · [Outline](./build-your-own-agent-4/OUTLINE.md) |
| **Chapter 3** | **`oh-my-pi`**: 1.53M-Line Self-Hosting Agent, Microfilm OCR Compaction, Hashline & In-Process Rust Costs (`commit 09a7c8656`) | 17 | 8 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-3/) · [📄 PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf) · [Notes](./build-your-own-agent-3/research/) · [Memo](./build-your-own-agent-3/NOTES.md) · [Outline](./build-your-own-agent-3/OUTLINE.md) |
| **Chapter 2** | **`pi`**: Bare-Metal Teardown of a Minimalist Agent Harness (`earendil-works/pi` `v0.83.0` @ `commit 583f153`) | 16 | 10 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-2/) · [📄 PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-2/%E8%A7%A3%E5%89%96pi%E6%BA%90%E7%A0%81%E7%B2%BE%E8%AE%B2.pdf) · [Notes](./build-your-own-agent-2/research/) · [Memo](./build-your-own-agent-2/NOTES.md) · [Outline](./build-your-own-agent-2/OUTLINE.md) |
| **Chapter 1** | **Getting Started**: Task Boundaries, 5 Core Harness Decisions, Open-Source Lineages & 2026 Model Ledger | 16 | 16 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent/) · [📄 PDF](https://overkazaf.github.io/share-slides/build-your-own-agent/%E5%A6%82%E4%BD%95%E6%89%93%E9%80%A0%E8%87%AA%E5%B7%B1%E7%9A%84Agent.pdf) · [Notes](./build-your-own-agent/research/) · [Memo](./build-your-own-agent/NOTES.md) · [Outline](./build-your-own-agent/OUTLINE.md) |

---

## 📚 Detailed Deck-by-Deck Syllabus & Verifiable Hard Facts

### 🛠 Chapter 4 — [`re-agent`: Encoding a Domain's Discipline into an Agent Skeleton](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)

`2026` · **18 Slides (4-Part Outline)** · Simplified Chinese · **Forensics Baseline**: `overkazaf/re-agent` @ `commit 926e615` (read-only static code forensics; zero binary execution or benchmark cherry-picking)

> **Conflict-of-Interest Protocol**: Because the speaker is also the author of `re-agent`, Chapter 5 deliberately opens with a full-slide **self-teardown** (exposing **6 items that are mere configuration** and **10 areas where `re-agent` objectively trails `pi` / `oh-my-pi`**) before presenting the **4 genuine structural differentiators** that configuration alone cannot reach.

| Section | Syllabus Coverage |
| :---: | :--- |
| **01 · Scope & Trade-offs** | Auditing the 7 RE hurdles (`4 solved / 2 partial / 1 gap`), 24k-LoC single-dependency footprint, and 4 contrarian bets with their engineering bills |
| **02 · Kernel & `caveman` Isolation** | 241-line single-function loop, 16-package zero-cycle DAG, Codex+Claude tmux seats, `caveman` read-only isolation (`24 -> 14` tools), and 3 context gates |
| **03 · RE Workflow** | 49/52 zero-token local slash commands, `1:47` on-demand Skill loading, `inventedCitations` tracking, and a live TUI `2.7×` larger than the kernel |
| **04 · Self-Teardown & Security Audit** | 14-dim matrix → **Self-Teardown first** (6 config-only items, 10 lagging areas) → 4 structural differences, 7 exposed safety holes, and 2-column roadmap |

**Selected `[A]`-Grade Verifiable Facts**:
- **Single External Dependency**: Only `golang.org/x/term` (`go.sum` has 4 lines) — versus `pi`'s 27 dependencies and `oh-my-pi`'s 664 npm packages + 912 Rust crates.
- **UI Outweighs the Kernel 2.7×**: `internal/ui` is `5,608` LoC vs. `internal/core` at `2,086` LoC; `main.go` is `17` lines.
- **1 : 47 Progressive Skill Disclosure**: Always-on skill index is `8,531` bytes vs. `397,723` bytes full corpus — yet `grep "progressive disclosure"` across the repo returns **0 hits** (replicated the mechanism, skipped the buzzword).
- **Host-Enforced `caveman` Two-Stage Isolation**: Planner gets 1 tool; executor runs in an isolated session with a swapped system prompt (*"You do not need the broader objective."*), pruned from 24 tools to **14 read-only tools**, hard-capped at `6,000` chars of evidence, with unit tests pinning anti-laundering invariants.
- **Zero Automatic Retries & 0.17× Test Ratio**: `grep -rn "retry|backoff|MaxRetries"` returns **0 hits**; zero CI/lint config and zero unit tests in `mcp`, `types`, and `util`.

🔗 **[▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)** · **[📄 Download PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-4/re-agent%E6%9E%B6%E6%9E%84%E4%B8%8E%E5%A4%8D%E7%9B%98.pdf)** · **[🔍 6 Forensics Notes](./build-your-own-agent-4/research/)** · **[⚠️ Speaker Memo](./build-your-own-agent-4/NOTES.md)** · **[🗺 Storyboard](./build-your-own-agent-4/OUTLINE.md)**

---

### ⚙️ Chapter 3 — [Deep Dive into `oh-my-pi`: 1.53M Lines, Microfilm Context & Rust Hot Paths](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)

`2026` · **17 Slides (4-Part Outline)** · Simplified Chinese · **Forensics Baseline**: `can1357/oh-my-pi` @ `commit 09a7c8656` (16,613 full-history commits audited; opens on Slide 3 with public errata correcting 3 claims from Chapter 1/2)

| Section | Syllabus Coverage |
| :---: | :--- |
| **01 · Scale & Self-Hosting** | 3 public corrections to earlier talks, **1.53M LoC** (`6.45×` TS + `83.4k` custom Rust), and `robomp` self-hosting (`2,564 / 16,613` bot-signed commits) |
| **02 · Kernel & Fault Tolerance** | `8 -> 40` hooks (`8,814`-line `AgentSession`), 13-line read/write barrier, `AgentRegistry + IrcBus`, `snapcompact` local overflow rescue (`1.05×` on Claude), `hashline` (`seenLines`), and 543-model catalog mismatches |
| **03 · In-Process Rust Bill** | Why `68.6%` of the 41k-line shell is a token minimizer, rewriting 4 OS process isolations in `446` lines, and `0.86×` small-batch slowdown + `285 MB` package weight |
| **04 · Guardrails, Evals & Takeaways** | 3-bucket rule routing, the `309` advisor spam (`114 × "Stop."` -> silent `"Recorded."` gate), docs embedded in binary, AST edit evals, and **5 to copy / 6 to skip** |

🔗 **[▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)**  · **[📄 Download PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf)** · **[🔍 8 Forensics Notes (4,624 lines)](./build-your-own-agent-3/research/)** · **[⚠️ Speaker Memo](./build-your-own-agent-3/NOTES.md)**

---

### 🔬 Chapter 2 — [Dissecting `pi`: Tearing an Agent Harness Down to Bare Metal](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)

`2026` · **16 Slides (4-Part Outline)** · Simplified Chinese · **Forensics Baseline**: `earendil-works/pi` `v0.83.0` @ `commit 583f153`

| Section | Syllabus Coverage |
| :---: | :--- |
| **01 · Code Distribution** | 9 packages / `112,232` LoC (`agent` core is only `9.2%`, UI + providers ~50%) and dual control layers (`AgentSession` live vs `AgentHarness` 0 production calls) |
| **02 · Loop & Error Settlement** | 121-line nested `while`, 4 exit checks, exception-free abort/error message settlement, and 6-line pseudocode vs `121 + 517` production lines (25 realities) |
| **03 · Session Tree & Context** | Single `parentId` append-only JSONL branching, `1,311`-token startup footprint, `Skill` struct without `content` (`8:1`), and `toolResult`-safe compaction cut points |
| **04 · Tools, Shell & 12 Practices** | 4 default tools (`edit` twice-`indexOf` takes `53%` prompt budget), zero built-in permissions, 38-vendor adapter + custom TUI, and **12 cost-tiered engineering practices** |

**Selected `[A]`-Grade Verifiable Facts**:
- **6-Line Textbook Loop vs. 121 + 517 Lines in Production**: ~90% of real loop code handles *mid-flight world mutations* (user steering, expired tokens, hot-swapped models, truncated streams, `Ctrl-C`).
- **Zero Retry Logic Inside the Core Loop**: Retries sit outside the loop (3 attempts, `2/4/8s` backoff) and **strip transient error messages from model context while preserving them in the JSONL session log**.
- **Built-In System Prompt Is Only ~1,311 Tokens**: `pi`'s own `AGENTS.md` (~2,683 tokens) is **twice the size of its kernel prompt**.
- **"Fuzzy `edit`" Is Just Two `indexOf` Calls**: Separated by 5 deterministic normalizations; ambiguous multi-matches always error out rather than silently mutating the first match.

🔗 **[▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)** · **[📄 Download PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-2/%E8%A7%A3%E5%89%96pi%E6%BA%90%E7%A0%81%E7%B2%BE%E8%AE%B2.pdf)** · **[🔍 10 Forensics Notes](./build-your-own-agent-2/research/)** · **[⚠️ Speaker Memo](./build-your-own-agent-2/NOTES.md)** · **[🗺 Storyboard](./build-your-own-agent-2/OUTLINE.md)**

---

### 📐 Chapter 1 — [Build Your Own Agent (Getting Started): From Harnesses to `re-agent`](https://overkazaf.github.io/share-slides/build-your-own-agent/)

`2026` · **16 Slides (4-Part Outline)** · Simplified Chinese · **16 Primary Research Notes + Downloadable PDF**

| Section | Syllabus Coverage |
| :---: | :--- |
| **01 · Task Boundaries** | Minimal closed loop (3 conditions), 5-tier control spectrum (`Chatbot -> Workflow -> Agent`), and the 2×2 applicability matrix + 4 execution red lines |
| **02 · Five Harness Decisions** | 2022–2026 shift from prompting to harnesses (`GAIA 92% vs 15%`), 5-piece workstation analogy, 10 terms grouped by 5 questions, and 5 core architecture decisions |
| **03 · Two Open-Source Extremes** | 2026 coding-agent quadrants, AI-product vs systems-engineer lineages, minimalist `pi` (`110k` LoC, 4 tools) vs maximalist `oh-my-pi` (`630k` TS + `FORK.md` 3-tier model) |
| **04 · Model Ledger & Starting Blocks** | 2026 model pricing (`57×` spread, open-weight long-task gap `12–21` pts), presence-based routing (`76.4% vs 58.0%` Terminal-Bench), and 6 starting blocks |

**Selected `[A]`-Grade Verifiable Facts**:
- **How Much Is a Harness Worth on Terminal-Bench?**: Across 22 official leaderboard models, swapping harnesses shifts median score by **5.39 pts** (max **20.90 pts**), whereas swapping models on the same harness spans **70.7 pp** — the model is the primary term, the harness is a ~1/4-order secondary term, **yet you cannot buy differentiation from the primary term**.
- **Long Context ≠ Long Recall**: Official Gemini 3.6 Flash recall drops from **91.8%** at 128k context to **54.0%** at 1M tokens.
- **Code-Level Proof of Progressive Disclosure**: `pi`'s `Skill` struct literally has **no `content` field** in memory.

🔗 **[▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent/)** · **[📄 Download PDF](https://overkazaf.github.io/share-slides/build-your-own-agent/%E5%A6%82%E4%BD%95%E6%89%93%E9%80%A0%E8%87%AA%E5%B7%B1%E7%9A%84Agent.pdf)** · **[🔍 16 Research Notes](./build-your-own-agent/research/)** · **[⚠️ Speaker Memo](./build-your-own-agent/NOTES.md)**

---

## 🛠️ Zero-Dependency Build, Layout QA & PDF Export Toolchain

Every deck is pure **sharded HTML + zero-framework Python build & layout-QA scripts** — clone and edit immediately with no Node/npm bundler required:

```bash
cd build-your-own-agent-3   # or any deck directory

python3 build.py            # Compiles slides/*.html -> standalone single-file index.html
python3 qa.py               # Automated layout audit: overflow, clipping & SVG text bounding boxes
python3 fitcontent.py       # Measures SVG bounding boxes and auto-scales viewports
python3 export_pdf.py       # Exports high-fidelity 1280x720 dark-theme PDF via headless Chrome
```

> **Layout Gate**: Always run `qa.py` after editing slides — a deck is only ship-ready when headless DOM audit outputs `CLEAN`.

### High-Fidelity Dark-Theme PDF Export

Decks use the **Cocoon AI** dark architecture-diagram design system (`#020617` canvas + grid overlay, `JetBrains Mono`, semantic palette: Cyan = UI/Interaction, Green = Kernel, Violet = Context, Amber = Model, Rose = Boundaries/Pain Points, Orange = Bus):

```bash
google-chrome --headless --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=25000 \
  --print-to-pdf=out.pdf "file://$PWD/index.html"
```

---

## 💬 Feedback & Community

- **Factual Corrections & Errata** → [GitHub Issues](https://github.com/overkazaf/share-slides/issues)
- **Real-Time Discussion** → [Discord (`vrjd7wQ8`)](https://discord.gg/vrjd7wQ8) — Reverse engineering, AI agents & custom toolchains
- **Long-Form Q&A** → [GitHub Discussions](https://github.com/overkazaf/share-slides/discussions)

---

## 📜 License

- **Slide Content, Speaker Scripts & Forensics Notes**: **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**
- **Build Scripts, Layout QA Tooling & Stylesheets**: **[MIT License](https://opensource.org/licenses/MIT)**

All third-party repositories, benchmarks, and papers are cited with explicit commit hashes or timestamps; please open an Issue if any attribution needs refinement.
