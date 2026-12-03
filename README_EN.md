![Webnovel Long Studio · 长篇网文创作室](assets/long-studio-hero.png)

# Webnovel Long Studio · 商业连载长篇网文创作室

[简体中文](README.md) | **English**

An all-in-one Agent Skill purpose-built for **commercial serialized long-form webnovels (50k–2M+ words)** across **Fanqie Novel, Qidian, Qimao, JJWXC, and Ciweimao**. Distills Fanqie's official 12-lesson craft framework against stiff prose (`反文风呆板`) and mid-serial derailment (`长篇防崩文`), covering commercial packaging, one-page lightweight worldbuilding & anti-inflation power ladders, 3D cast & conflict networks, Golden-3-Chapters voice calibration, rolling 5–10 chapter stage outlines, a lean 4-ledger continuity workbench, pre-submission A/B diagnostics, 100k–200k word "error notebook" forward-patching reviews, and ranged clean DOCX/TXT & submission checklist exports. Current version: **v1.2.0**.

By default, the skill writes in **Simplified Chinese (`简体中文`)** with full-width quotes `“”` (automatically switching to corner quotes `「」` when targeting Zhihu Yanyan).

## What's New in v1.2.0
- Relaxed heavy mechanical prose quotas for long-form serial writing, explicitly supporting natural idioms/four-character phrases while advising against bloated pre-modifiers and overlong multi-comma chains.
- Added `bloated_modifier_chain` and `overlong_comma_chain` advisory checks in `lint_long_webnovel.py` and UTF-8 stdio safety across all scripts.
- Added optional lightweight `references/review-standards.md` with zero forced subagent/Swarm orchestration constraints.

## Key Capabilities

- **Lightweight Worldbuilding & Anti-Inflation Progression Ladder**: Replaces bloated 20k-word lore dumps with a focused one-page world card (13 core coordinates, 3 hard rules, 2–3 living conflicts) and an anti-inflation power system (1 primary + 1 secondary energy source, 4–7 qualitative tiers, Input–Process–Output mechanics, and 4 hard constraints).
- **Grounded Cast & Four Conflict Networks**: Equips protagonists with a 3-tier identity card & 5-step arc, antagonists with an 8-field self-consistent motive/sunk-cost card, and supporting characters with an 8-field non-tool card that mandates **independent goals and hidden links independent of the protagonist**.
- **Rolling 5–10 Chapter Stage Outlines**: Replaces brittle 500-chapter faux outlines with rolling stage blueprints (`Stage Goal → 3–9 Sub-tasks → Per-Chapter 4 Elements → Next-Stage 3 Questions`) and mandatory arc-conflict rotation.
- **Lean 4-Ledger Continuity & 100k–200k Word Forward-Patching Reviews**: Maintains only four living sheets (`00_书名简介与世界观卡.md`, `01_人物卡与冲突网.md`, `02_时间线与状态表.md`, `03_伏笔与阶段复盘本.md`) with 5-line post-chapter updates and periodic "error notebook" (`错题本`) forward-patching so long serials stay consistent without writer's-block rewrites.
- **Anti-Stiff-Prose Craft & Pre-Submission A/B Diagnostics**: Embeds scene-weaving, secondary physical actions, and lived-in sensory texture; pairs `lint_long_webnovel.py` (15 Fanqie 2026-11 pre-submission signals covering monotonous blocks, 100+ char speeches, pure dialogue stacking, staircase fragments, punctuation hygiene, `--golden3` checks, chapter-number continuity, and `--char-card` name-drift detection) with Track-B human-feel editing and reverse-order proofreads.
- **Market Radar Intake & Ranged Submission Packages**: Directly ingests `选题简报.md` / `扫榜报告.md` from `webnovel-market-radar` (strict anti-plagiarism isolation); `export_long.py` parses every single-newline line as a distinct paragraph, exports platform-ready `.txt` and clean `.docx` (preserving Word's `Normal` style) with `--range 1-20` (signing review packet) or `--range 1-50` (debut packet) slicing plus preset-vocabulary submission checklists.

## Flexible Stage Routing

Jump directly to whichever stage matches your current serial progress:

| Stage | When to Use | Core Actions | Key References |
|---|---|---|---|
| `setup` | Raw pitch or upstream topic brief | Platform sizing, 3-style heterogeneous titles, 150–400 char blurb, 1-page world & anti-inflation ladder | [world-and-progression.md](skills/webnovel-long-studio/references/world-and-progression.md), [naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `cast` | Building cast & social friction | Protagonist 3-tier card & 5-step arc, 8-field villain & non-tool cast cards, 4 conflict networks | [characters-and-conflicts.md](skills/webnovel-long-studio/references/characters-and-conflicts.md), [naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `golden3` | Opening calibration & voice lock | Draft Chapters 1–3 with retention hooks, lock 200–300 char voice excerpt in `00` card, run `--golden3` | [pacing-and-anti-collapse.md](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md), [prose-craft-and-precheck.md](skills/webnovel-long-studio/references/prose-craft-and-precheck.md) |
| `stage` | Planning next 5–10 chapters / arc | 5-step task breakdown, per-chapter 4 elements, arc conflict rotation & next-stage gate | [pacing-and-anti-collapse.md](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md), [naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `draft` | Serial chapter drafting | Sync ledgers + voice excerpt before writing; draft clean prose; log 5-line ledger update after | [prose-craft-and-precheck.md](skills/webnovel-long-studio/references/prose-craft-and-precheck.md), [characters-and-conflicts.md](skills/webnovel-long-studio/references/characters-and-conflicts.md) |
| `check` | Pre-submission quality audit | Run `lint_long_webnovel.py` (`--char-card`) + Track-B human-feel audit & reverse-order proofread | [prose-craft-and-precheck.md](skills/webnovel-long-studio/references/prose-craft-and-precheck.md), [naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `arc-review` | Every 100k–200k words | 3-question check + ledger audit (power/economy/cast/timeline/foreshadowing) & forward-patch plan | [pacing-and-anti-collapse.md](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md), [world-and-progression.md](skills/webnovel-long-studio/references/world-and-progression.md) |
| `export` | Signing / debut / volume export | Vertical chapter-title scan, `export_long.py` (`--range`), and verified-tag submission form | [platform-submission-tags.md](skills/webnovel-long-studio/references/platform-submission-tags.md), [naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |

## Companion Studio Pipeline (7-Skill Ecosystem)

Each skill works standalone or connects across formats and word counts:

- **Commercial Webnovel & AI Drama Suite**
  1. [Webnovel Market Radar](https://github.com/LilHaopeng/webnovel-market-radar): Tri-track live ranking scanner & topic-brief generator for short webnovels, serialized long webnovels, and AI short/comic dramas.
  2. [Webnovel Short Studio](https://github.com/LilHaopeng/webnovel-short-studio): High-concept short webnovels & micro-drama fiction under 50k words.
  3. **Webnovel Long Studio**: Commercial serialized long-form webnovels (50k–2M+ words) with anti-derailment ledgers and Fanqie pre-submission craft checks.
  4. [AI Drama Script Studio](https://github.com/LilHaopeng/ai-drama-script-studio): Original or novel-adapted MiniMax-H3 AI short dramas, 2D/3D comic dramas, and comedy short dramas.
- **Traditional & Literary Long-Form Novel Suite**
  5. [Story World Architect](https://github.com/LilHaopeng/story-world-architect): Deep causal world rules, social ecosystems, and book-grade reader worldbooks.
  6. [Story Outline Architect](https://github.com/LilHaopeng/story-outline-architect): Six-layer Story DNA, multi-track arcs, concrete chapter outlines, and continuity ledgers.
  7. [Story Prose Writer](https://github.com/LilHaopeng/story-prose-writer): Literary/long-form voice calibration, outline-submerged drafting, and cross-chapter continuity review.

## Installation

1. **Via `skill-installer` (Codex, etc.)**
   ```text
   $skill-installer Install skills/webnovel-long-studio from https://github.com/LilHaopeng/webnovel-long-studio
   ```
2. **Manual Local Installation (Antigravity / Claude Code / Codex / Cursor)**
   Clone this repository and copy `skills/webnovel-long-studio/` into your client's skills directory:
   - **Antigravity**: `~/.gemini/config/skills/webnovel-long-studio`
   - **Claude Code**: `~/.claude/skills/webnovel-long-studio`
   - **Codex**: `~/.codex/skills/webnovel-long-studio` or `~/.agents/skills/webnovel-long-studio`
   - **Cursor**: `~/.cursor/skills/webnovel-long-studio`

Core scaffolding and linting scripts use Python 3.10+ standard library only; install `python-docx` via `python -m pip install -r requirements.txt` for `.docx` export.

## Quick Start

```text
$webnovel-long-studio
Initialize a 600k-word Fanqie commercial serial in urban supernatural progression.
Produce 3 heterogeneous title options, a 250-char commercial blurb, a one-page world card with a 5-tier anti-inflation power ladder, cast conflict networks, and draft the Golden 3 Chapters to lock the voice excerpt.
```

## Helper Scripts

| Script | Purpose |
|---|---|
| `init_long_project.py` | Non-destructively initializes the 4 living ledgers, first 10-chapter stage outline, `正文/`, and `交付/` (`--platform`, `--genre`, `--target-words`, `--source-brief`). |
| `lint_long_webnovel.py` | Advisory pre-submission diagnostic mirror (exit code always `0`) covering 15 Fanqie 2026-11 prose/formatting signals, `--golden3` checks, chapter numbering continuity, and `--char-card` / `--names` character-name drift detection. |
| `export_long.py` | Compiles clean `.txt` and non-destructive `.docx` manuscripts (single-newline paragraph parsing, dual heading/body leak guards, and `--range 1-20` / `1-50` packet slicing). |

Common CLI examples:

```bash
python skills/webnovel-long-studio/scripts/init_long_project.py --root <project-dir> --title "旧城诡律" --platform fanqie --genre "都市诡异"
python skills/webnovel-long-studio/scripts/lint_long_webnovel.py --dir <project-dir>/正文 --platform fanqie --char-card <project-dir>/01_人物卡与冲突网.md
python skills/webnovel-long-studio/scripts/export_long.py --chapters-dir <project-dir>/正文 --out-docx <project-dir>/交付/旧城诡律_签约包.docx --out-txt <project-dir>/交付/旧城诡律_签约包.txt --title "旧城诡律" --range 1-20
```

Run unit tests:

```bash
python -B -m unittest discover -s tests -v
```

## Reference Guides

- [Worldbuilding & Anti-Inflation Ladder](skills/webnovel-long-studio/references/world-and-progression.md)
- [Cast Design & Conflict Networks](skills/webnovel-long-studio/references/characters-and-conflicts.md)
- [Pacing, Golden 3 Chapters & Anti-Collapse Reviews](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md)
- [Anti-Stiff Prose Craft & Pre-Submission Audit](skills/webnovel-long-studio/references/prose-craft-and-precheck.md)
- [Anti-AI Naming & Titling Standards](skills/webnovel-long-studio/references/naming-and-titling.md)
- [Platform Submission & Verified Tag Vocabularies](skills/webnovel-long-studio/references/platform-submission-tags.md)

## Privacy & License

All helper scripts operate strictly on local workspace files and never upload manuscripts. Released under the [MIT License](LICENSE) (Copyright © 2026 LilHaopeng).
