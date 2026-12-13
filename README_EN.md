# HeLilyian Web Literature City (Helilyiaan3126)

English | [简体中文](./README.md)

This is the public home of **HeLilyian Web Literature City** — a personal workspace for tools and agent skills, and a quick index for internal collaborators.

Only public, ready-to-clone repositories are listed here, with the most active ones up top. Private repositories, project assets, and cloud GPU addresses stay off this page and are shared directly with team members when needed.

---

## Start Here

### 1. [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) — AIGC Director Studio (v1.0, Friend & Local GPU)

If you want to manage storyboards or run **MiniMax H3** video workflows without downloading local weights or configuring SSH, start with this repo.

It bundles a Canvas v2 UI, a local bridge, and a plain-HTTP remote scheduler for Windows and macOS. When Codex is installed locally, image generation stays local while video rendering converges on 9 core workflows (U32 multi-ref, Tela turbo multi-ref, Tela turbo FL2VA across 480P/768P/1080P) plus 3 utility workflows routed through a unified cloud 6006 gateway; turning on `FEATURE_LOCAL_GPU` switches the same menu to local GPUs. The active `h3` prompt skill (v2.1) is included in the repo.

### 2. [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) — Nine Everyday Agent Skills (v0.3)

Nine cleaned-up Markdown skills refined through daily use. The three we reach for most often:

- **`plain`** (v3.0): Five-principle pedagogy for clear, high-density prose explanations and long-report rewriting (with modular reference sheets), acronyms translated on first mention, plain Markdown only.
- **`plain-html`** (v7.0): Shares the exact same five-principle pedagogy core as `plain`, packaging comparisons, study guides, parameter references, or plain-text meeting transcripts into zero-dependency single-file offline HTML, shareable long PNGs, or annotated screenshots.
- **`audio-html`**: Turns course or walkthrough recordings paired with real software screenshots into self-contained interactive HTML tutorials with clickable UI hotspots and step-by-step cards.

Six more cover engineering guardrails, UI audits, and visual/video direction:

- **`fact-check`**: Verifies claims against primary source files, logs, and receipts, tags verified vs. unverified statements, and lists adaptation differences explicitly.
- **`grill-cut`**: Checks local facts before asking one concise round of alignment questions, or trims bloated designs with explicit keep / downgrade / cut calls.
- **`handoff`**: Produces clean handoff notes with exact file paths, a hard split between verified and unverified items, and a copy-ready cold-start prompt.
- **`ui-audit`**: Dual-track frontend UI review combining Vercel Web Interface Guidelines with Impeccable visual critique and layout simplification.
- **`video-creative-direction`**: Short-video and promo production standards covering viewing reason, audiovisual structure, decisive proof clips, and separate creative vs. technical checks.
- **`image-prompt-writing`**: Tool-agnostic image prompting that separates character identity from medium texture and describes space and light photographically.

---

## What I Work On

Most of my time goes into **AIGC short-form video and animation tooling** — breaking down reference shots, arranging storyboards on a canvas, validating workflow profiles before rendering, and keeping execution receipts for review, along with deterministic 2.5D explainer animations.

Another big chunk is **writing clear tutorials and offline HTML guides**, shaped by years of putting together science notes and video editing/color-grading lessons that explain things plainly without watering down the details.

Outside that, I tinker with **multi-model AI workflows, pre-commit privacy scanners**, and side projects around **audio-to-MIDI transcription, piano practice helpers, networked ensemble sync**, lightweight desktop utilities, and game mod scripts.

---

## Public Repository Index (9 Active + 1 Archived)

| Repository | Summary | Stack |
| :--- | :--- | :--- |
| [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) | AIGC Director Studio v1.0: Canvas v2, 9+3 workflows, cloud 6006 gateway, optional local GPU switch, and `h3` v2.1 skill | `TypeScript`, `React`, `Python` |
| [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) | 9 general Agent Skills (v0.3): `plain`, `plain-html`, `audio-html`, `fact-check`, `grill-cut`, `handoff`, `ui-audit`, `video-creative-direction`, `image-prompt-writing` | `Markdown`, `Python` |
| [beat-bridge-studio](https://github.com/Helilyiaan3126/beat-bridge-studio) | Natural-language rhythm briefs + zero-SDK virtual-clock browser capture + FluidSynth MIDI synth and multi-act assembly | `Python`, `Node.js`, `HTML/Canvas` |
| [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | Shot decompiler, 10-block visual breakdown, and multi-engine prompt compilers | `Python`, `FastAPI` |
| [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | Local infinite-canvas workbench extending `infinite-canvas` (MIT) with Studio Bridge | `TypeScript`, `React`, `Node.js` |
| [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | Declarative profile compiler, `17*k+5` frame-grid check, cloud provenance receipts, and per-batch AutoDL reuse | `Python`, `ComfyUI` |
| [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | Zero-dependency review board with HTTP 206 playback, SHA-256 move preservation, stale-ref flags, and A/B recipe diff | `Python` (stdlib), Vanilla JS |
| [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | Deterministic 2.5D layered animation kit with linear-light cutouts, frame-hash jitter, and shared `cues.json` | `Node.js`, `HTML/CSS/JS` |
| [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | Zero-dependency pre-publish hygiene scanner, local blocklist isolation, and `pre-commit` hooks | `Python`, `PowerShell`, `gitleaks` |
| [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | **Archived snapshot**: early 5-skill collection, superseded by `heli-core-skills` and `aigc-director-studio` | `Markdown`, `Python` |

### How the Tools Fit Together

```mermaid
flowchart LR
    subgraph ENTRY["Main Entry Points"]
        STU["aigc-director-studio<br/>(Workbench / 9+3 Engine / h3 Skill)"]
        CORE["heli-core-skills<br/>(plain / plain-html / ui-audit & 6 More)"]
    end

    subgraph MODULES["Standalone Modules"]
        MDL["mingzhi-director-lab<br/>(Shot Decompiler / Compilers)"]
        WB["aigc-director-workbench<br/>(Canvas Layer)"]
        H3["minimax-h3-profile-engine<br/>(Profile Compiler / Provenance)"]
        RB["aigc-review-board<br/>(Review & Recipe Diff)"]
        QA["quickanim-25d-kit<br/>(2.5D Linear-Light Kit)"]
        BBS["beat-bridge-studio<br/>(Zero-SDK Capture / MIDI Synth)"]
    end

    subgraph MISC["Hygiene & Archive"]
        VSK["vibe-ship-kit<br/>(Hygiene Scanner / Pre-Commit)"]
        ARC["aigc-director-skills<br/>(Archived Snapshot)"]
    end

    STU -. "Compilation & Engine" .-> H3
    MDL --> WB --> H3 --> RB
    QA --> RB
    BBS --> RB
```

---

## Local Checks & Companion Files

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

Docs: [README.md](./README.md) · [AGENTS.md](./AGENTS.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [CHANGELOG.md](./CHANGELOG.md) · [LICENSE](./LICENSE)
