<div align="center">

# Verifiable Tech Talks & Source-Forensics Slides (`share-slides`)

**Interactive Slide Decks, Speaker Teleprompters, and Audit-Graded First-Hand Source-Forensics Notes on AI Agent Harnesses & Reverse-Engineering Toolchains**

[![Live Slide Portal](https://img.shields.io/badge/Live_Slides-overkazaf.github.io%2Fshare--slides-10b981?style=flat-square&logo=html5&logoColor=white)](https://overkazaf.github.io/share-slides/)
[![Decks](https://img.shields.io/badge/Series_Decks-4_Chapters_(117_Slides)-2563eb?style=flat-square)](https://overkazaf.github.io/share-slides/)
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
    CH1["Ch.1 Getting Started (27 Slides) — Agent Stack, Empirical Benchmarks & Harness Economics"] --> CH2["Ch.2 Dissecting pi (28 Slides) — Bare-Metal Teardown of pi v0.83.0 @ 583f153"]
    CH2 --> CH3["Ch.3 Deep Dive: oh-my-pi (32 Slides) — 1.53M LoC, Microfilm Context, Rust Hot Paths @ 09a7c8656"]
    CH3 --> CH4["Ch.4 Building re-agent (30 Slides) — Zero-Bloat Go Reverse-Engineering Agent @ 926e615"]
```

### Quick Deck Matrix

| Deck | Topic & Forensics Target | Slides | Audited Notes | Live Viewing & Deliverables |
| :---: | :--- | :---: | :---: | :--- |
| **Chapter 4** | **`re-agent` (`0xAF-Re`)**: Encoding Reverse-Engineering Discipline into a Static Go Binary (`commit 926e615`) | 30 | 6 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-4/) · [Notes](./build-your-own-agent-4/research/) · [Memo](./build-your-own-agent-4/NOTES.md) · [Outline](./build-your-own-agent-4/OUTLINE.md) |
| **Chapter 3** | **`oh-my-pi`**: 1.53M-Line Self-Hosting Agent, Microfilm OCR Compaction, Hashline & Rust Hot Paths (`commit 09a7c8656`) | 32 | 8 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-3/) · [📱 Mobile](https://overkazaf.github.io/share-slides/build-your-own-agent-3/m.html) · [🎙️ Prompter](https://overkazaf.github.io/share-slides/build-your-own-agent-3/prompter.html) · [📄 PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf) |
| **Chapter 2** | **`pi`**: Bare-Metal Teardown of a Minimalist Agent Harness (`earendil-works/pi` `v0.83.0` @ `commit 583f153`) | 28 | 10 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-2/) · [Notes](./build-your-own-agent-2/research/) · [Memo](./build-your-own-agent-2/NOTES.md) · [Outline](./build-your-own-agent-2/OUTLINE.md) |
| **Chapter 1** | **Getting Started**: 7-Layer Agent Stack, Terminal-Bench Harness Variance & Reverse-Engineering Bottlenecks | 27 | 16 files | [▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent/) · [📄 PDF](https://overkazaf.github.io/share-slides/build-your-own-agent/%E5%A6%82%E4%BD%95%E6%89%93%E9%80%A0%E8%87%AA%E5%B7%B1%E7%9A%84Agent.pdf) · [Notes](./build-your-own-agent/research/) · [Memo](./build-your-own-agent/NOTES.md) |

---

## 📚 Detailed Deck-by-Deck Syllabus & Verifiable Hard Facts

### 🛠 Chapter 4 — [`re-agent`: Encoding a Domain's Discipline into an Agent Skeleton](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)

`2026` · **30 Slides** · Simplified Chinese · **Forensics Baseline**: `overkazaf/re-agent` @ `commit 926e615` (read-only static code forensics; zero binary execution or benchmark cherry-picking)

> **Conflict-of-Interest Protocol**: Because the speaker is also the author of `re-agent`, Chapter 5 deliberately opens with a full-slide **self-teardown** (exposing **6 items that are mere configuration** and **10 areas where `re-agent` objectively trails `pi` / `oh-my-pi`**) before presenting the **4 genuine structural differentiators** that configuration alone cannot reach.

| Section | Syllabus Coverage |
| :---: | :--- |
| **CH1 · Opening Ledger** | Auditing the "Seven Hurdles of Reverse Engineering" from Ch.1: 4 solved, 2.5 partial, 1 open gap |
| **CH2 · Lineage & Bills** | Structure from `pi`, cost awareness from `oh-my-pi`, skill format from Claude Code — 4 divergent bets and their engineering price tags |
| **CH3 · Core Internals** | Single-function control flow, inverted package dependency graph, dual-seat planner/executor, `caveman` isolated delegation, and 3 context gates |
| **CH4 · Capabilities** | ~49 of 52 slash commands consume **zero LLM tokens**; 24 tools / 33 domain skills; hallucinated-citation ledger in the knowledge base |
| **CH5 · 3-Way Matrix** | Measured comparison (`pi` vs. `oh-my-pi` vs. `re-agent`) → **Self-Teardown** → 4 structural differentiators |
| **CH6 · End-to-End Walkthroughs** | Positive + negative trace runs & 4 concrete scenarios mapped back to exact `SKILL.md` line numbers |
| **CH7 · Security Gaps & Roadmap** | Exposing 7 holes in the current safety gate, a single-sentence honest roadmap, and 4-chapter series synthesis |

**Selected `[A]`-Grade Verifiable Facts**:
- **Single External Dependency**: Only `golang.org/x/term` (`go.sum` has 4 lines) — versus `pi`'s 27 dependencies and `oh-my-pi`'s 664 npm packages + 912 Rust crates.
- **UI Outweighs the Kernel 2.7×**: `internal/ui` is `5,608` LoC vs. `internal/core` at `2,086` LoC; `main.go` is `17` lines.
- **1 : 47 Progressive Skill Disclosure**: Always-on skill index is `8,531` bytes vs. `397,723` bytes full corpus — yet `grep "progressive disclosure"` across the repo returns **0 hits** (replicated the mechanism, skipped the buzzword).
- **Host-Enforced `caveman` Two-Stage Isolation**: Planner gets 1 tool; executor runs in an isolated session with a swapped system prompt (*"You do not need the broader objective."*), pruned from 24 tools to **14 read-only tools**, hard-capped at `6,000` chars of evidence, with unit tests pinning anti-laundering invariants.
- **Zero Automatic Retries & 0.17× Test Ratio**: `grep -rn "retry|backoff|MaxRetries"` returns **0 hits**; zero CI/lint config and zero unit tests in `mcp`, `types`, and `util`.

🔗 **[▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-4/)** · **[🔍 6 Forensics Notes](./build-your-own-agent-4/research/)** · **[⚠️ Speaker Memo](./build-your-own-agent-4/NOTES.md)** · **[🗺 Storyboard](./build-your-own-agent-4/OUTLINE.md)**

---

### ⚙️ Chapter 3 — [Deep Dive into `oh-my-pi`: 1.53M Lines, Microfilm Context & Rust Hot Paths](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)

`2026` · **32 Slides** · Simplified Chinese · **Forensics Baseline**: `can1357/oh-my-pi` @ `commit 09a7c8656` (16,613 full-history commits audited; opens on Slide 3 with public errata correcting 3 claims from Chapter 1/2)

| Section | Syllabus Coverage |
| :---: | :--- |
| **Opening & Errata** | Scope, forensics baseline, and **3 public corrections** to earlier talks (`FORK.md` provenance, `snapcompact` microfilm mechanics, and `xd://` replacing BM25 tool discovery) |
| **CH1 · Scale & Lineage** | Three-tier lineage, **1.53M LoC** breakdown (6.45× TS, 84k custom Rust, 83k Python), and self-hosting loop (`2,564 / 16,613` commits authored by bot) |
| **CH2 · Kernel & Hooks** | Same loop skeleton as `pi`, but hook density jumps **8 → 40**; pure-kernel package split; 4-signal abort state machine; debunking `metaharness` & `swarm` myths |
| **CH3 · Context & Hashline** | `snapcompact` as **microfilm** (`text → bitmap font → PNG → Vision OCR`), why they deliberately cut compression **8×** (`165k → 14k` chars/frame to lift OCR F1 `.351 → .806`), and `hashline` (`seenLines` is the real guard) |
| **CH4 · Model & Dialect Layer** | Why guessing fails across **543 identically named models** (376 price mismatches, 254 context-window mismatches) and `dialect` fallbacks for native tool-call fabrication |
| **CH5 · Rust Hot Paths** | Why 69% of the 40k-line shell module isn't a shell (token minimizer), POSIX process invariants after in-process embedding, and an honest benchmark where Rust is **0.86× slower** on small payloads |
| **CH6 · Rules & Memory** | Three-bucket frontmatter routing and the **"309 × `Stop.`"** incident proving behavioral rules must live in host code with invisible suppression |
| **CH7 · Takeaways** | Docs compiled into the binary for the agent itself to read; **5 patterns to steal** vs. **6 patterns to avoid** |

🔗 **[▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-3/)** · **[📱 Mobile Reader](https://overkazaf.github.io/share-slides/build-your-own-agent-3/m.html)** · **[🎙️ Speaker Teleprompter](https://overkazaf.github.io/share-slides/build-your-own-agent-3/prompter.html)** · **[📄 Download PDF](https://overkazaf.github.io/share-slides/build-your-own-agent-3/oh-my-pi%E6%B7%B1%E5%BA%A6%E7%B2%BE%E8%AE%B2.pdf)** · **[🔍 8 Forensics Notes (4,624 lines)](./build-your-own-agent-3/research/)** · **[⚠️ Speaker Memo](./build-your-own-agent-3/NOTES.md)**

---

### 🔬 Chapter 2 — [Dissecting `pi`: Tearing an Agent Harness Down to Bare Metal](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)

`2026` · **28 Slides** · Simplified Chinese · **Forensics Baseline**: `earendil-works/pi` `v0.83.0` @ `commit 583f153`

| Section | Syllabus Coverage |
| :---: | :--- |
| **CH1 · Footprint** | 9 packages / 112k LoC inventory and a structural surprise: **two distinct orchestration layers** |
| **CH2 · The Loop** | Nested `while` loops, 4 termination points, exception-free interruption/error channels |
| **CH3 · Sessions** | How a single `parentId` powers a full branching session tree; synchronous JSONL persistence & crash recovery |
| **CH4 · Context** | System-prompt assembly, compaction cut-point algorithm, and SKILL progressive disclosure |
| **CH5 · Tools** | 7 defined tools (4 enabled by default), deterministic `edit` matching, and auditing the "no permission popups" claim |
| **CH6 · Outer Shell** | 33 extension hooks, 20k-line model adapter layer, and 14k-line custom TUI |
| **CH7 · Steal Sheet** | **12 copy-ready architectural patterns**, each annotated with `path:line` and implementation cost |

**Selected `[A]`-Grade Verifiable Facts**:
- **6-Line Textbook Loop vs. 121 + 517 Lines in Production**: ~90% of real loop code handles *mid-flight world mutations* (user steering, expired tokens, hot-swapped models, truncated streams, `Ctrl-C`).
- **Zero Retry Logic Inside the Core Loop**: Retries sit outside the loop (3 attempts, `2/4/8s` backoff) and **strip transient error messages from model context while preserving them in the JSONL session log**.
- **Built-In System Prompt Is Only ~1,311 Tokens**: `pi`'s own `AGENTS.md` (~2,683 tokens) is **twice the size of its kernel prompt**.
- **"Fuzzy `edit`" Is Just Two `indexOf` Calls**: Separated by 5 deterministic normalizations; ambiguous multi-matches always error out rather than silently mutating the first match.

🔗 **[▶ Live Slides](https://overkazaf.github.io/share-slides/build-your-own-agent-2/)** · **[🔍 10 Forensics Notes](./build-your-own-agent-2/research/)** · **[⚠️ Speaker Memo](./build-your-own-agent-2/NOTES.md)** · **[🗺 Storyboard](./build-your-own-agent-2/OUTLINE.md)**

---

### 📐 Chapter 1 — [Build Your Own Agent (Getting Started): From Harnesses to `re-agent`](https://overkazaf.github.io/share-slides/build-your-own-agent/)

`2026` · **27 Slides** · Simplified Chinese · **16 Primary Research Notes + Downloadable PDF**

| Section | Syllabus Coverage |
| :---: | :--- |
| **CH1 · Definition** | Minimal agent closed loop & the autonomy/authority spectrum |
| **CH2 · Evolution** | Machine-timestamped 2022–2026 timeline (npm/PyPI/GitHub API dates) & key pioneers |
| **CH3 · Architecture** | 7-layer stack · harness · loop/graph engineering · context engineering · SKILL · tools · 5 workflow topologies · multi-agent debate · 6 extension hooks · memory & self-correction |
| **CH4 · Fit & Red Lines** | Task suitability matrix & 4 hard engineering red lines |
| **CH5 · Landscape** | Four-quadrant taxonomy of mainstream coding agents |
| **CH6 · Case Specimens** | `pi`'s deliberate non-goals & `oh-my-pi`'s specialization trade-offs |
| **CH7 · Domain Practice** | Model selection benchmarks, the **7 hurdles of reverse engineering**, and `re-agent` motivation |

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
python3 prompter.py         # Builds synchronized speaker teleprompter view (where script/ exists)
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
