# HeLilyian Web Literature City (Helilyiaan3126)

English | [简体中文](./README.md)

This is the public home of **HeLilyian Web Literature City** — a personal workspace for tools and agent skills, and a quick index for internal collaborators.

Only public, ready-to-clone repositories are listed here, with the most active ones up top. Private repositories, project assets, and cloud GPU addresses stay off this page and are shared directly with team members when needed.

---

## Start Here

### 1. [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) — AIGC Director Studio (Friend Edition)

If you want to manage storyboards or run **MiniMax H3** video workflows without downloading local weights or configuring SSH, start with this repo.

It bundles an infinite-canvas UI, a local bridge, and a plain-HTTP remote scheduler for Windows and macOS. When Codex is installed locally, image generation stays local while video rendering and 2K upscaling go over HTTP to primary/backup cloud instances with isolated job folders and duplicate-submission guards. The active `h3` prompt skill is included directly in the repo.

### 2. [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) — Six Everyday Agent Skills

Six cleaned-up Markdown skills refined through daily use. The three we reach for most often:

- **`plain`**: Turns dense technical reports, system checks, and explanations into clear, readable Chinese Markdown without losing exact numbers or IDs, and without generating unrequested HTML.
- **`plain-html`**: Compiles large comparisons, plain-text meeting transcripts, or study notes into zero-dependency single-file offline HTML, shareable long PNGs, or annotated screenshots.
- **`audio-html`**: Turns course or walkthrough recordings paired with real software screenshots into self-contained interactive HTML tutorials with clickable UI hotspots and step-by-step cards.

Three workflow helpers are packaged alongside them:

- **`fact-check`**: Verifies claims against primary source files, logs, and receipts, tags verified vs. unverified statements, and lists adaptation differences explicitly.
- **`grill-cut`**: Checks local facts before asking one concise round of alignment questions, or trims bloated designs with explicit keep / downgrade / cut calls.
- **`handoff`**: Produces clean handoff notes with exact file paths, a hard split between verified and unverified items, and a copy-ready cold-start prompt.

---

## What I Work On

Most of my time goes into **AIGC short-form video and animation tooling** — breaking down reference shots, arranging storyboards on a canvas, validating workflow profiles before rendering, and keeping execution receipts for review, along with deterministic 2.5D explainer animations.

Another big chunk is **writing clear tutorials and offline HTML guides**, shaped by years of putting together science notes and video editing/color-grading lessons that explain things plainly without watering down the details.

Outside that, I tinker with **multi-model AI workflows, pre-commit privacy scanners**, and side projects around **audio-to-MIDI transcription, piano practice helpers, networked ensemble sync**, lightweight desktop utilities, and game mod scripts.

---

## Public Repository Index (8 Active + 1 Archived)

| Repository | Summary | Stack |
| :--- | :--- | :--- |
| [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) | Friend Edition AIGC studio: infinite canvas, plain-HTTP remote MiniMax H3 engine, and bundled `h3` skill | `TypeScript`, `React`, `Python` |
| [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) | 6 general Agent Skills: `plain`, `plain-html`, `audio-html`, `fact-check`, `grill-cut`, `handoff` | `Markdown`, `Python` |
| [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | Shot decompiler, 10-block visual breakdown, and multi-engine prompt compilers | `Python`, `FastAPI` |
| [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | Local infinite-canvas workbench extending `infinite-canvas` (MIT) with Studio Bridge | `TypeScript`, `React`, `Node.js` |
| [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | Declarative profile compiler, `17*k+5` frame-grid check, and local/cloud execution engine | `Python`, `ComfyUI` |
| [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | Zero-dependency review board with HTTP 206 Range playback and `*_receipt.json` provenance | `Python` (stdlib), Vanilla JS |
| [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | Deterministic 2.5D layered animation kit built on stateless `renderAt(t)` and HyperFrames | `Node.js`, `HTML/CSS/JS` |
| [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | Zero-dependency pre-publish hygiene scanner, local blocklist isolation, and `pre-commit` hooks | `Python`, `PowerShell`, `gitleaks` |
| [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | **Archived snapshot**: early 5-skill collection, superseded by `heli-core-skills` and `aigc-director-studio` | `Markdown`, `Python` |

```mermaid
flowchart LR
    subgraph ENTRY["Main Entry Points"]
        STU["aigc-director-studio<br/>(Workbench / HTTP Engine / h3 Skill)"]
        CORE["heli-core-skills<br/>(plain / plain-html / audio-html & 3 Helpers)"]
    end

    subgraph MODULES["Standalone Modules"]
        MDL["mingzhi-director-lab<br/>(Shot Decompiler / Compilers)"]
        WB["aigc-director-workbench<br/>(Canvas Layer)"]
        H3["minimax-h3-profile-engine<br/>(Profile Compiler / Grid Gate)"]
        RB["aigc-review-board<br/>(Review & Receipts)"]
        QA["quickanim-25d-kit<br/>(2.5D Timeline Kit)"]
    end

    subgraph MISC["Hygiene & Archive"]
        VSK["vibe-ship-kit<br/>(Hygiene Scanner / Pre-Commit)"]
        ARC["aigc-director-skills<br/>(Archived Snapshot)"]
    end

    STU -. "Compilation & Engine" .-> H3
    MDL --> WB --> H3 --> RB
    QA --> RB
```

---

## Local Checks & Companion Files

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

Docs: [README.md](./README.md) · [AGENTS.md](./AGENTS.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [CHANGELOG.md](./CHANGELOG.md) · [LICENSE](./LICENSE)
