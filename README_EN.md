# HeLilyian3126 Studio

English | [简体中文](./README.md)

![AIGC Director Tooling](https://img.shields.io/badge/AIGC-Director%20Tooling-1f6feb)
![Deterministic 2.5D](https://img.shields.io/badge/Animation-Deterministic%202.5D-8957e5)
![Clean-Room Hygiene](https://img.shields.io/badge/Engineering-Clean--Room%20Hygiene-2ea043)
![Open-Source Repos](https://img.shields.io/badge/Active%20Public%20Repos-6-0969da)
![License: MIT](https://img.shields.io/badge/License-MIT-6e7781)

> **Studio Focus**: Independent engineering studio building **AIGC (Artificial Intelligence Generated Content) Director Tooling × Deterministic 2.5D Science Animation × Clean-Room AI Engineering**.
>
> **Core Thesis**: Turn generative video production from manual node tweaking and slot-machine guessing into a reproducible studio pipeline — **decompile structure first, lock declarative specs, compile with fail-closed guards, review by real receipts, and ship from a clean room**. Just as a film set relies on shot lists and slate sheets before cameras roll, structural analysis belongs in decompilers, frame-grid math belongs in deterministic compilers, asset traceability belongs in a review board, and privacy enforcement belongs in zero-dependency hygiene gates.

---

## Navigation

- [1. AIGC Production & Engineering Toolchain Map](#1-aigc-production--engineering-toolchain-map)
- [2. Public Repositories (6 Active + 1 Archived Snapshot)](#2-public-repositories-6-active--1-archived-snapshot)
- [3. Four Core Engineering Principles](#3-four-core-engineering-principles)
- [4. Tech Stack at a Glance](#4-tech-stack-at-a-glance)
- [5. Profile Repository Layout & Local Self-Check](#5-profile-repository-layout--local-self-check)
- [6. Companion Docs & License](#6-companion-docs--license)

---

## 1. AIGC Production & Engineering Toolchain Map

```mermaid
flowchart LR
    subgraph DIR["AIGC Director Production Spine"]
        direction LR
        MDL["mingzhi-director-lab<br/>(Shot Decompiler / 10-Block Breakdown / Prompt Compilers)"]
        SKL["aigc-director-skills<br/>(Archived Snapshot · Public Skills)"]
        WB["aigc-director-workbench<br/>(Infinite Canvas Control Room / Studio Bridge)"]
        H3["minimax-h3-profile-engine<br/>(Declarative Compiler / 17*k+5 Frame Guard)"]
        RB["aigc-review-board<br/>(HTTP 206 Review Board / Asset Receipts)"]
        MDL --> SKL --> WB --> H3 --> RB
    end

    subgraph ANIM["Deterministic Animation Lane"]
        QA["quickanim-25d-kit<br/>(Stateless renderAt(t) / 2.5D Layered Explainers)"]
    end

    subgraph ENG["Clean-Room Engineering Base"]
        VSK["vibe-ship-kit<br/>(Clean-Room Sanitizer / Secret Guard / Release Kit)"]
    end

    QA --> RB
    VSK -. "Hygiene Rules & Release Gates" .-> WB
    VSK -. "Pre-Push Four-Stage Audit" .-> H3
    VSK -. "Clean-Room Verification" .-> RB
```

### How the Pieces Connect

1. **Upstream Decompilation & Skill Crystallization**: `mingzhi-director-lab` breaks reference footage down into a 10-block visual anatomy and compiles prompts across multiple video engines, while the historical open-source snapshot of storyboard, two-stage art direction, and 2D action skills remains archived in `aigc-director-skills` (active personal skills are now maintained privately as a single source).
2. **Midstream Canvas Control & Compile-Time Guards**: `aigc-director-workbench` organizes shot cards and reference assets on an infinite canvas and bridges them to `minimax-h3-profile-engine`, which compiles declarative profiles into ComfyUI workflows under strict **Fail-Closed** checks (such as the `17*k+5` frame-grid rule and resolution guards).
3. **Deterministic Side Lane & Receipt-Backed Review**: Explainer shots requiring exact typography, layered motion, and zero temporal drift route through `quickanim-25d-kit`'s stateless `renderAt(t)` pipeline. All rendered outputs converge in `aigc-review-board` for **HTTP 206 Range** scrubbing and receipt-backed provenance auditing.
4. **Clean-Room Release Foundation**: `vibe-ship-kit` equips every public repository with zero-dependency hygiene scanning, local `pre-commit` secret blocking, and blank-directory clean-room verification.

---

## 2. Public Repositories (6 Active + 1 Archived Snapshot)

All **6 active public repositories** plus **1 archived public snapshot** maintained under this studio account:

| # | Repository | Pipeline Role | Summary & Engineering Highlights | Primary Stack |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | Shot Decompiler & Prompt Compilers | Automated AIGC shot breakdown, 10-block visual anatomy, and multi-engine prompt compilers (MiniMax H3 / Seedance) | `Python`, `FastAPI` |
| 2 | [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | Infinite Canvas Control Room | Director workbench extending `infinite-canvas` (MIT) with local Studio Bridge, shot board views, and MiniMax H3 orchestration | `TypeScript`, `React`, `Node.js` |
| 3 | [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | Director Review & Provenance | Zero-dependency standalone review board with HTTP 206 Range streaming and real asset receipt (`*_receipt.json`) tracing | `Python` (stdlib), Vanilla Web |
| 4 | [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | Declarative Workflow Compiler | Declarative ComfyUI compiler and `17*k+5` frame-grid guard for MiniMax H3 / Krea-2 / MOSS / RelayVSR | `Python`, `ComfyUI`, `MiniMax H3` |
| 5 | [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | Deterministic 2.5D Animation Kit | Pure stateless `renderAt(t)` 2.5D layered science explainer animation and mixed-frame-rate HyperFrames rendering kit | `Node.js`, `HTML/CSS/JS`, `HyperFrames` |
| 6 | [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | Clean-Room Release & Hygiene Kit | Zero-dependency clean-room sanitization, local secret guard, and bilingual release toolkit for indie developers | `Python` (stdlib), `PowerShell`, `gitleaks` |
| 7 | [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | **Archived Snapshot** (Historical Skills) | Read-only historical snapshot of open-source storyboards, 2D action choreography, two-stage art direction, and interactive HTML tutorials (archived 2026-12-01) | `Markdown`, `Python`, `Agent Skills` |

### Where to Start by Goal

- **Decompile reference footage & reverse-compile prompts** → Start with [`mingzhi-director-lab`](https://github.com/Helilyiaan3126/mingzhi-director-lab); historical skill packs are preserved in [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills).
- **Organize shots & guard MiniMax H3 ComfyUI runs** → Use [`aigc-director-workbench`](https://github.com/Helilyiaan3126/aigc-director-workbench) for the canvas and [`minimax-h3-profile-engine`](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) for declarative compilation and `17*k+5` guards.
- **Render deterministic 2.5D explainers & review by receipt** → Use [`quickanim-25d-kit`](https://github.com/Helilyiaan3126/quickanim-25d-kit) for stateless `renderAt(t)` renders and [`aigc-review-board`](https://github.com/Helilyiaan3126/aigc-review-board) for HTTP 206 playback and provenance auditing.
- **Ship personal repos cleanly with zero secret leaks** → Drop in [`vibe-ship-kit`](https://github.com/Helilyiaan3126/vibe-ship-kit) for stdlib hygiene scanning and local `pre-commit` blocking.

---

## 3. Four Core Engineering Principles

1. **Deterministic Code Enforces Hard Invariants; AI Handles High-Leverage Judgment**
   Frame-grid math (`17*k+5`), path containment against traversal, CSV formula neutralization, and secret/path scanning belong in deterministic code and unit tests — never in hopeful prompt reminders.
2. **Spec-Driven Compilation Before Execution (Compile Before Run)**
   Never hand-edit dozens of ComfyUI nodes from memory. Every parameter lives in a versioned declarative profile; invalid frame counts, resolutions, or missing bindings fail closed at compile time before burning GPU cycles.
3. **Real Receipts Over Guesswork (Provenance First)**
   Every generated clip pairs with its exact parameter snapshot and workflow receipt. Reviewing and A/B comparing shots traces directly back to verifiable inputs instead of guessing which folder held the lucky render.
4. **Clean-Room Shipping & Blind-Copy Reproducibility**
   Source repositories stay strictly separated from runtime databases, credentials, and binary media dumps. Every public repo ships with a stdlib-only `scripts/check_hygiene.py` scanner and offline tests that pass inside an isolated blank temporary directory.

---

## 4. Tech Stack at a Glance

| Domain | Core Technologies | Where It Is Used |
| :--- | :--- | :--- |
| **Backend & Search** | `Python`, `FastAPI`, `SQLite FTS5` (Full-Text Search 5) | Shot decompilation APIs, declarative profile compilers, zero-dependency review server, local full-text search |
| **Frontend & Canvas Tools** | `TypeScript`, `React`, `Node.js` | Infinite-canvas director workbench, local Studio Bridge, interactive storyboard and review views |
| **AIGC & Deterministic Motion** | `ComfyUI`, `MiniMax H3`, `HyperFrames` | Declarative workflow compilation, keyframe/video generation, pure `renderAt(t)` 2.5D explainer rendering |
| **Automation & Release Hygiene** | `PowerShell`, `.NET 8`, `unittest`, `gitleaks` | Windows workflow automation, real-time sync tooling, clean-room audits, and local `pre-commit` guards |

---

## 5. Profile Repository Layout & Local Self-Check

This profile repository enforces the same clean-room verification bar so links, Mermaid syntax, and privacy boundaries stay guarded by automated tests:

```text
Helilyiaan3126/
├── README.md                        # Primary Chinese GitHub profile README
├── README_EN.md                     # Mirrored English GitHub profile README (this file)
├── tests/
│   └── test_profile.py              # Stdlib unittest: links, Mermaid quoting, 7-repo inventory, hygiene gate
├── scripts/
│   └── check_hygiene.py             # Portable stdlib-only hygiene & secret scanner
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md     # PR verification checklist
│   └── ci.yml.example               # GitHub Actions CI template (enable on demand)
├── AGENTS.md                        # Engineering contract & privacy rules for AI assistants
├── CONTRIBUTING.md                  # Branching, Conventional Commits & PR verification guide
├── CHANGELOG.md                     # Release history
├── LICENSE                          # MIT License (© 2026 HeLilyian3126)
└── .gitignore                       # Blocks runtime state, credentials & large binaries
```

### Reproduce & Verify Locally

```bash
# 1. Clone this profile repository
git clone https://github.com/Helilyiaan3126/Helilyiaan3126.git
cd Helilyiaan3126

# 2. Run stdlib self-check unit tests (Mermaid quoting, relative links, 7 public URLs, hygiene gate)
python -m unittest discover -s tests -v

# 3. Run the portable repository hygiene scanner (expect 0 issues)
python scripts/check_hygiene.py --root .

# 4. Optional: audit the workspace with gitleaks (expect no leaks found)
gitleaks detect --no-git --source . --redact
```

---

## 6. Companion Docs & License

| Document | Purpose |
| :--- | :--- |
| [README.md](./README.md) | Primary Chinese GitHub profile README |
| [AGENTS.md](./AGENTS.md) | AI coding assistant contract, privacy boundaries & verification commands |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | Contribution workflow, commit conventions & enabling `.github/ci.yml.example` |
| [CHANGELOG.md](./CHANGELOG.md) | Profile structure & public repository matrix changelog |
| [LICENSE](./LICENSE) | MIT License (`© 2026 HeLilyian3126`) |
