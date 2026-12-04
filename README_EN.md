# HeLilyian Web Literature City (HeLilyian3126 Studio)

English | [简体中文](./README.md)

![Studio: HeLilyian3126](https://img.shields.io/badge/Studio-HeLilyian3126-1f6feb)
![Flagship: AIGC Director Studio](https://img.shields.io/badge/Flagship-AIGC%20Director%20Studio-8957e5)
![Core Skills: 6](https://img.shields.io/badge/Core%20Skills-6%20Battle--Tested-2ea043)
![Public Repos: 8 Active + 1 Archived](https://img.shields.io/badge/Public%20Repos-8%20Active%20%2B%201%20Archived-0969da)
![License: MIT](https://img.shields.io/badge/License-MIT-6e7781)

> **Studio Note**: Welcome to **HeLilyian Web Literature City** — my personal workbench and internal navigation hub for team collaborators.
>
> **What lives here**: Only the battle-tested tools, agent skills, and clean-room toolkits that we reach for every week, ordered with the newest flagship releases right up front. Environment-bound private repos and cloud GPU endpoints stay private and are shared directly with team members on request.

---

## Quick Navigation

- [1. Flagship Picks (Newest & Ready for Team Use)](#1-flagship-picks-newest--ready-for-team-use)
- [2. Areas of Craft & Personal Interests](#2-areas-of-craft--personal-interests)
- [3. Public Repository Index (8 Active + 1 Archived)](#3-public-repository-index-8-active--1-archived)
- [4. Four Working Rules We Stick To](#4-four-working-rules-we-stick-to)
- [5. Self-Checks & Companion Files](#5-self-checks--companion-files)

---

## 1. Flagship Picks (Newest & Ready for Team Use)

### 1. All-in-One AIGC Studio: [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio)

The newest turnkey release for shooting AIGC shorts and running **MiniMax H3** workflows across Windows and macOS without wrestling with local model weights or SSH tunnels:

- **Zero Local Weights & Pure-HTTP Execution**: Built-in image generation falls back gracefully when local Codex is present, while video rendering and 2K upscaling route over plain HTTP to dual primary/backup cloud GPU instances.
- **Infinite Canvas + Safety Guards**: Includes isolated per-job upload subdirectories to avoid asset collisions, strict lock-on polling after job submission to prevent double billing, and UTF-8 enforcement end to end.
- **Ships with the Official `h3` Skill**: Bundles the canonical MiniMax H3 6-block / 3-block director prompt skill (`h3`) alongside one-command agent deployment docs.

### 2. Six Battle-Tested General Agent Skills: [`heli-core-skills`](https://github.com/Helilyiaan3126/heli-core-skills)

Our most refined, clean-room packaged Markdown skills — led by three flagship communication & tutorial compilers plus three collaboration guardrails:

| Track | Skill | What It Solves | Why It Stands Out |
| :--- | :--- | :--- | :--- |
| **Communication Flagship** | **`plain`** | Plain-Chinese technical explanations, scheduled reports, and prose polishing | Map-first pacing without dumbing down; translates acronyms on first mention, keeps exact metrics/IDs, never outputs unrequested HTML |
| **Communication Flagship** | **`plain-html`** | Multi-row comparisons, plain-text meeting minutes, long group PNGs, and UI callouts | Zero-dependency single-file HTML + `1.5x/2x` PNG export; summary cards upfront with collapsible detail blocks, verified at `1440px` & `390px` |
| **Communication Flagship** | **`audio-html`** | Course or walkthrough recordings paired with real software screenshots | Distills one clear storyline, embeds Base64 UI crops, and wires `5–9` clickable hotspots into 5-part keyboard-navigable inspector panels |
| **Workflow Guardrail** | **`fact-check`** | Primary-source verification, bug root-causing, and true effective cost math | Reads raw logs, receipts, and code directly; separates Verified vs Source-Confirmed vs Unverified tiers and always attaches adaptation diffs |
| **Workflow Guardrail** | **`grill-cut`** | Single-round pre-work alignment and anti-over-engineering audits | Checks local facts before asking; delivers explicit Keep / Downgrade / Cut decisions instead of vague pros-and-cons |
| **Workflow Guardrail** | **`handoff`** | Lossless thread switching, collaborator onboarding, and clean workspace hygiene | Splits verified vs unverified work strictly, includes exact file links and copy-ready cold-start prompts |

---

## 2. Areas of Craft & Personal Interests

Beyond the studio name, this space connects narrative direction, visual taste, pedagogy, and deterministic software engineering:

1. **AIGC Video Direction & Visual Taste**: Turning generative video into reproducible production pipelines focused on authentic Eastern aesthetics and hand-drawn texture rather than generic plastic templates.
2. **Approachable Teaching & Offline HTML Compilers**: Translating complex subjects (from competitive biology notes to color grading and editing workflows) using map-first structure, plain analogies, and self-contained interactive HTML guides.
3. **Multi-Model AI Orchestration & Clean-Room Hygiene**: Splitting planning, semantic review, and heavy coding across specialized models, codifying hard-won lessons into `SKILL.md` packs, and guarding repositories with zero-dependency scanners.
4. **Audio, Music & Side Tinkering**: Experimenting with audio-to-MIDI transcription, piano accompaniment helpers, networked multi-track ensemble sync, lightweight desktop utilities, and game mod diagnostics.

---

## 3. Public Repository Index (8 Active + 1 Archived)

```mermaid
flowchart LR
    subgraph TOP["Latest Flagship Entry Points"]
        direction LR
        STU["aigc-director-studio<br/>(Studio Workbench / Pure-HTTP Engine / h3 Skill)"]
        CORE["heli-core-skills<br/>(plain / plain-html / audio-html & 3 Guardrails)"]
    end

    subgraph PIPE["Specialized Pipelines & Toolkits"]
        direction LR
        MDL["mingzhi-director-lab<br/>(Shot Decompiler / Prompt Compilers)"]
        WB["aigc-director-workbench<br/>(Infinite Canvas Control Plane)"]
        H3["minimax-h3-profile-engine<br/>(Declarative Profiles / 17*k+5 Gate)"]
        RB["aigc-review-board<br/>(HTTP 206 Review & Receipt Provenance)"]
        QA["quickanim-25d-kit<br/>(Stateless renderAt(t) 2.5D Animation)"]
    end

    subgraph BASE["Hygiene & Archived Snapshot"]
        direction LR
        VSK["vibe-ship-kit<br/>(Clean-Room Scanner / Pre-Commit Hooks)"]
        ARC["aigc-director-skills<br/>(Archived Early Skill Snapshot)"]
    end

    STU -. "Compilation & Engine Core" .-> H3
    MDL --> WB --> H3 --> RB
    QA --> RB
    CORE -. "Clean-Room Standards" .-> VSK
```

| Rank | Public Repository | Status | Core Positioning & Highlights | Tech Stack |
| :---: | :--- | :---: | :--- | :--- |
| 1 | [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) | Flagship | **Turnkey AIGC Studio (Friend Edition)**: Infinite canvas, pure-HTTP remote MiniMax H3 engine, and bundled `h3` skill | `TypeScript`, `React`, `Python` |
| 2 | [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) | Flagship | **6 Curated Agent Skills**: `plain`, `plain-html`, `audio-html`, `fact-check`, `grill-cut`, and `handoff` | `Markdown`, `Python`, `Agent Skills` |
| 3 | [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | Active | **Shot Decompiler & Workbench**: 10-block visual breakdown and multi-engine prompt compilers (H3 / Seedance) | `Python`, `FastAPI` |
| 4 | [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | Active | **Director Canvas Workbench**: `infinite-canvas` (MIT) extension with local Studio Bridge and shot board views | `TypeScript`, `React`, `Node.js` |
| 5 | [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | Active | **Declarative Profile Compiler**: MiniMax H3 / Krea-2 / MOSS / RelayVSR compiler and `17*k+5` frame-grid validation | `Python`, `ComfyUI`, `MiniMax H3` |
| 6 | [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | Active | **Zero-Dependency Review Board**: HTTP 206 Range playback and `*_receipt.json` provenance inspection | `Python` (stdlib), Vanilla JS |
| 7 | [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | Active | **Deterministic 2.5D Animation Kit**: Stateless `renderAt(t)` HTML/CSS/JS timelines and HyperFrames rendering | `Node.js`, `HTML/CSS/JS`, `HyperFrames` |
| 8 | [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | Active | **Clean-Room Shipping Toolkit**: Zero-dependency PII/secret scanner, local blocklist isolation, and pre-commit hooks | `Python` (stdlib), `PowerShell`, `gitleaks` |
| 9 | [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | Archived | **Read-Only Legacy Snapshot**: Early 5-skill collection; superseded by `heli-core-skills` and `aigc-director-studio` (`h3`) | `Markdown`, `Python`, `Agent Skills` |

---

## 4. Four Working Rules We Stick To

1. **Deterministic Code Enforces Guardrails**: Frame grids (`17*k+5`), path containment, and secret scans belong in tests and scripts, never in hopeful prompt reminders.
2. **Compile Before Run**: Versioned declarative profiles fail closed on bad dimensions or missing dependencies before wasting cloud GPU cycles.
3. **Provenance Over Guesswork**: Every rendered clip stays paired with its exact parameters and workflow fingerprint on disk.
4. **Clean-Room Verification**: Public repos run standalone in an empty temp directory with zero machine-specific paths or leaked private assets.

---

## 5. Self-Checks & Companion Files

```bash
git clone https://github.com/Helilyiaan3126/Helilyiaan3126.git
cd Helilyiaan3126
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

| File | Purpose |
| :--- | :--- |
| [README.md](./README.md) | Primary Simplified Chinese studio profile |
| [AGENTS.md](./AGENTS.md) | AI assistant contract, allowlist & red lines |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | Branching, commits & enabling `.github/ci.yml.example` |
| [CHANGELOG.md](./CHANGELOG.md) | Profile release notes |
| [LICENSE](./LICENSE) | MIT License (`© 2026 HeLilyian3126`) |
