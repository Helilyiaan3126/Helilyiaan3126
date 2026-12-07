# 版本演进记录 (`CHANGELOG.md`)

本文件按时间倒序记录 `Helilyiaan3126` 公开主页名片仓的结构升级与门禁演进。

## [0.3.0] - 2026-12-07

### Added
- 公开仓库导航新增 [`beat-bridge-studio`](https://github.com/Helilyiaan3126/beat-bridge-studio)（节拍桥接工坊：自然语言节奏案 + 零 SDK 虚拟时钟网页录屏 + FluidSynth MIDI 母带与分幕合流工具），公开仓列表更新为 **9 个活跃 + 1 个已归档**，同步扩展 Mermaid 配合图与 [`tests/test_profile.py`](./tests/test_profile.py) 白名单。

### Changed
- 同步更新各活跃公开仓的最新进展说明：
  - `aigc-director-studio`：更新至 `v1.0`（画布 v2、9+3 统一工作流、云端 6006 边车网关、可选 `FEATURE_LOCAL_GPU` 本机显卡开关与 `h3` v2.1 技能）。
  - `heli-core-skills`：更新至 `v0.2`（`plain` v2.2 与 `plain-html` v6.1 脱敏同步）。
  - `minimax-h3-profile-engine`、`aigc-review-board`、`quickanim-25d-kit`：同步各自合入的新能力（云端回执溯源与同批 AutoDL 复用、挪位保留审片与双画面配方对比、线性光抠图与共享 `cues.json`）。

## [0.2.1] - 2026-12-05

### Changed
- 按 `plain` 平实口吻重写 `README.md` 与 `README_EN.md`：删去顶部自夸徽章、口号修饰与过度细化的私人创作细节，统一正字为「何丽连网络文学城」，只留实用说明与清晰导航。
- 同步收紧 [`tests/test_profile.py`](./tests/test_profile.py) 与 [`AGENTS.md`](./AGENTS.md) 中的篇幅阈值至 70–180 行。

## [0.2.0] - 2026-12-04

### Changed
- 工作室主页正式定名为 **何丽连网路文学城**，整体调性转向更个人化、面向内部成员的高频工具与技能导航。
- 重点置顶两大最新王牌产品：[`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio)（好友版 AIGC 导演工作台 + 纯 HTTP 引擎 + 官方 `h3` 技能）与 [`heli-core-skills`](https://github.com/Helilyiaan3126/heli-core-skills)（重点主推 `plain`、`plain-html`、`audio-html`，附 `fact-check`、`grill-cut`、`handoff`）。
- 增补“我的涉猎领域与手头习惯”版块（覆盖 AIGC 导演、教学与互动 HTML 编译、多模型 AI 编排与音频/兴趣副线，严格脱敏）。
- 将公开仓清单扩展至 **8 个活跃公开仓 + 1 个已归档历史快照**，同步更新 [`README_EN.md`](./README_EN.md)、[`AGENTS.md`](./AGENTS.md) 与 [`tests/test_profile.py`](./tests/test_profile.py) 白名单与 AI 套话门禁。

## [0.1.1] - 2026-12-01

### Changed
- 更新公开开源仓矩阵说明：标注 `aigc-director-skills` 已于 2026-12-01 归档为只读公开历史快照，活跃公开仓调整为 6 个，并同步更新 `tests/test_profile.py` 校验结构（`ACTIVE_PUBLIC_REPOS` + `ARCHIVED_PUBLIC_REPOS`）。

## [0.1.0] - 2026-12-01

### 新增
- 发布中文主版 [`README.md`](./README.md) 与同步英文版 [`README_EN.md`](./README_EN.md) 个人工作室主页名片，呈现 AIGC 导演工具链、确定性 2.5D 科普动画与洁净室 AI 工程化矩阵。
- 绘制涵盖全部 7 个公开开源仓库的 Mermaid `flowchart LR` 工具链全景图与精确导航表：
  - `mingzhi-director-lab`
  - `aigc-director-workbench`
  - `aigc-review-board`
  - `minimax-h3-profile-engine`
  - `quickanim-25d-kit`
  - `aigc-director-skills`
  - `vibe-ship-kit`
- 补齐零第三方依赖标准库自检单测 [`tests/test_profile.py`](./tests/test_profile.py)，自动校验 Mermaid 引号规范、相对 Markdown 链接可达性、7 仓 URL 完整性、公开白名单、无本地路径/敏感词残留与安检脚本通过。
- 配齐完整工程治理与安检文件：`AGENTS.md`、`CONTRIBUTING.md`、`LICENSE`（MIT）、`.gitignore`、`.github/PULL_REQUEST_TEMPLATE.md`、`.github/ci.yml.example`、`scripts/check_hygiene.py`。

### 安全与脱敏范围
- 严格采用公开仓白名单策略，全仓零私有仓库名称、零本机路径、零真实个人身份信息与零密钥残留。
- 通过 `check_hygiene.py`、`gitleaks` 与空白临时目录盲拆复现验证。
