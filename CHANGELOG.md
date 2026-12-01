# 版本演进记录 (`CHANGELOG.md`)

本文件按时间倒序记录 `Helilyiaan3126` 公开主页名片仓的结构升级与门禁演进。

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
