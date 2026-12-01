# HeLilyian3126 Studio

[English](./README_EN.md) | **简体中文**

![AIGC Director Tooling](https://img.shields.io/badge/AIGC-Director%20Tooling-1f6feb)
![Deterministic 2.5D](https://img.shields.io/badge/Animation-Deterministic%202.5D-8957e5)
![Clean-Room Hygiene](https://img.shields.io/badge/Engineering-Clean--Room%20Hygiene-2ea043)
![Open-Source Repos](https://img.shields.io/badge/Active%20Public%20Repos-6-0969da)
![License: MIT](https://img.shields.io/badge/License-MIT-6e7781)

> **工作室定位**：专注 **AIGC（Artificial Intelligence Generated Content，人工智能生成内容）导演工业工具链 × 确定性 2.5D 科普动画 × 洁净室 AI 工程化** 的独立开发者工作室。
>
> **核心主张**：把视频生成从“手改节点、玄学抽卡、盲翻目录”变成可复现的片场管线——**先拆结构、再定规格、编译防呆、回执验真、洁净交付**。就像剧组开机前先出分镜台本与场记单一样：拉片反推交给拆解器，帧网格与显存硬约束交给声明式编译器，回放溯源交给审片板，敏感边界交给零依赖安检门禁。

---

## 快速导航

- [一、AIGC 创作与工程工具链全景图](#一aigc-创作与工程工具链全景图)
- [二、公开开源仓导航（6 个活跃 + 1 个已归档快照）](#二公开开源仓导航6-个活跃--1-个已归档快照)
- [三、四条核心工程准则](#三四条核心工程准则)
- [四、技术栈速览](#四技术栈速览)
- [五、本名片仓目录与本地自检](#五本名片仓目录与本地自检)
- [六、配套文档与协议](#六配套文档与协议)

---

## 一、AIGC 创作与工程工具链全景图

```mermaid
flowchart LR
    subgraph DIR["AIGC 导演工业主链路"]
        direction LR
        MDL["mingzhi-director-lab<br/>(拉片拆解 / 10 块乐高积木 / 提示词反推)"]
        SKL["aigc-director-skills<br/>(已归档快照 · 通用导演技能)"]
        WB["aigc-director-workbench<br/>(无限画布导演总控台 / Studio Bridge)"]
        H3["minimax-h3-profile-engine<br/>(声明式编译 / 17*k+5 帧网格门禁)"]
        RB["aigc-review-board<br/>(HTTP 206 审片板 / 真实回执溯源)"]
        MDL --> SKL --> WB --> H3 --> RB
    end

    subgraph ANIM["确定性动画旁路"]
        QA["quickanim-25d-kit<br/>(无状态 renderAt(t) / 2.5D 分层科普动画)"]
    end

    subgraph ENG["洁净工程底座"]
        VSK["vibe-ship-kit<br/>(洁净室脱敏 / 本地密钥拦截 / 开箱发仓)"]
    end

    QA --> RB
    VSK -. "脱敏规范与发仓门禁" .-> WB
    VSK -. "发仓前四重安检" .-> H3
    VSK -. "公开交付验真" .-> RB
```

### 链路分工一目了然

1. **上游结构拆解与方法沉淀**：先由 `mingzhi-director-lab` 把参考成片拆成可量化的镜头结构与三大引擎提示词；通用分镜、双阶段美术与 2D 动作公开快照保存在已归档的 `aigc-director-skills`（活跃个人技能集已迁入私有单源维护）。
2. **中游画布调度与编译防呆**：在 `aigc-director-workbench` 无限画布中组织分镜卡片与参考资产，经由 `minimax-h3-profile-engine` 将声明式 Profile（固化参数规格）编译为 ComfyUI（节点式生成工作流引擎）可执行图，上线前用 `17*k+5` 帧网格公式与分辨率门禁做 **Fail-Closed（默认拒绝／宁可拦住也不误放行）** 校验。
3. **旁路确定性出片与下游回执审片**：需要精确时间轴与文字动效的科普镜头走 `quickanim-25d-kit` 的无状态 `renderAt(t)` 渲染通道（按时间戳确定性求值，无跨帧漂移）；全部视频成品最终汇入 `aigc-review-board`，通过 **HTTP 206 Range（分段流式传输，拖进度条免整片重下）** 播放并按真实回执溯源参数。
4. **全链路洁净交付底座**：`vibe-ship-kit` 为每个开源仓提供零第三方依赖的脱敏扫描、本地 `pre-commit` 密钥拦截与空白目录盲拆验证模板，确保“代码可复现、隐私零外泄”。

---

## 二、公开开源仓导航（6 个活跃 + 1 个已归档快照）

下表列出当前 **6 个活跃公开开源仓库**与 **1 个已归档公开快照**（按导演生产链路与工程底座归类）：

| 序号 | 公开仓库 | 链路角色 | 核心定位与工程亮点 | 主要技术栈 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | 拉片拆解与反推 | AIGC 全自动拉片拆解、10 块乐高积木解剖与三大提示词反推编译器（MiniMax H3 / Seedance 等多引擎适配） | `Python`、`FastAPI` |
| 2 | [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | 导演无限画布总控台 | 基于 `infinite-canvas`（MIT）扩展的本地 Studio Bridge、分镜看板与 MiniMax H3 调度工作台 | `TypeScript`、`React`、`Node.js` |
| 3 | [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | 审片与资产回执溯源 | 零第三方依赖独立导演审片板、HTTP 206 Range 播放与真实资产回执（`*_receipt.json`）溯源 | `Python`（标准库）、原生前端 |
| 4 | [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | 声明式编译与运行引擎 | MiniMax H3 / Krea-2 / MOSS / RelayVSR 声明式 ComfyUI 编译引擎与 `17*k+5` 帧网格门禁 | `Python`、`ComfyUI`、`MiniMax H3` |
| 5 | [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | 确定性 2.5D 动画套件 | 纯无状态 `renderAt(t)` 2.5D 分层科普动画与混帧率 HyperFrames 渲染套件 | `Node.js`、`HTML/CSS/JS`、`HyperFrames` |
| 6 | [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | 洁净室发仓与安检底座 | 零依赖个人开发者洁净室脱敏、本地密钥拦截与双语开箱发仓工具箱 | `Python`（标准库）、`PowerShell`、`gitleaks` |
| 7 | [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | **已归档快照**（技能库历史版本） | 原开源导演分镜、2D 动作、双阶段美术与交互式 HTML 教程 Agent Skills（2026-12-01 已转为只读归档快照） | `Markdown`、`Python`、`Agent Skills` |

### 按你的目标快速切入

- **拆参考片 & 反推多引擎提示词** → 先看 [`mingzhi-director-lab`](https://github.com/Helilyiaan3126/mingzhi-director-lab)，历史公开技能快照可参考已归档的 [`aigc-director-skills`](https://github.com/Helilyiaan3126/aigc-director-skills)。
- **管分镜资产 & 固化 MiniMax H3 渲染配方** → 画布与任务调度用 [`aigc-director-workbench`](https://github.com/Helilyiaan3126/aigc-director-workbench)，编译防呆与 `17*k+5` 门禁用 [`minimax-h3-profile-engine`](https://github.com/Helilyiaan3126/minimax-h3-profile-engine)。
- **做可复现 2.5D 科普动画 & 溯源审片** → 无状态时间轴出片看 [`quickanim-25d-kit`](https://github.com/Helilyiaan3126/quickanim-25d-kit)，本地审片与回执核验看 [`aigc-review-board`](https://github.com/Helilyiaan3126/aigc-review-board)。
- **把个人项目干净脱敏推送到 GitHub** → 直接套用 [`vibe-ship-kit`](https://github.com/Helilyiaan3126/vibe-ship-kit) 的零依赖扫描脚本与本地 `pre-commit` 防泄密钩子。

---

## 三、四条核心工程准则

1. **确定性代码守红线，AI 只做高杠杆判断**
   帧数合法性（`17*k+5`）、路径穿越 containment（目录逃逸拦截）、CSV 公式中和、密钥与本地路径正则扫描一律写成确定性代码与单元测试；绝不把安全边界寄托在“提示词里多写一句注意”。
2. **规格驱动与编译防呆（Compile Before Run）**
   拒绝在几十个 ComfyUI 节点上靠肉眼和记忆手改参数。所有调优收敛到版本化的声明式 Profile；参数越界、显存超配或依赖缺失在编译期直接 `Fail-Closed` 拦截，不让脏任务进入昂贵的推理队列。
3. **真实回执优先（Provenance Over Guesswork）**
   只认跑出来的真实产物与回执，不认“印象里改过”。成片文件与参数快照、工作流指纹成对落盘，审片时直接按回执复盘与 A/B 对比，把“偶发好片”变成可复制配方。
4. **洁净室发仓与盲拆复现（Clean-Room First）**
   源码仓与运行态数据库、密钥、大体积素材物理隔离。每个公开仓都自带零依赖 `scripts/check_hygiene.py` 与离线测试，复制到空白临时目录不依赖本机路径也能直接跑绿。

---

## 四、技术栈速览

| 维度 | 核心技术与工具 | 典型应用场景 |
| :--- | :--- | :--- |
| **后端与数据检索** | `Python`、`FastAPI`、`SQLite FTS5`（Full-Text Search 5，SQLite 全文检索引擎） | 拉片反推服务、声明式编译引擎、本地零依赖审片服务、轻量全文索引 |
| **前端与交互工作台** | `TypeScript`、`React`、`Node.js` | 无限画布导演总控台、Studio Bridge 本地桥接、交互式分镜与审片面板 |
| **AIGC 与确定性渲染** | `ComfyUI`、`MiniMax H3`、`HyperFrames`（HTML/CSS/JS 确定性帧序列渲染框架） | 声明式工作流编译、关键帧与视频生成、纯函数 `renderAt(t)` 2.5D 科普出片 |
| **系统自动化与工程底座** | `PowerShell`、`.NET 8`、`unittest`、`gitleaks` | Windows 本地工具链脚本、实时同步与系统工具、洁净室安检与 pre-commit 防泄密 |

---

## 五、本名片仓目录与本地自检

本仓库本身采用相同的洁净室自检标准，确保所有公开仓链接、Mermaid 语法与隐私红线持续受单测保护：

```text
Helilyiaan3126/
├── README.md                        # GitHub 个人主页中文主名片（本文件）
├── README_EN.md                     # 同步英文主页名片
├── tests/
│   └── test_profile.py              # 标准库 unittest：链接 / Mermaid / 7 仓清单 / 安检门禁自检
├── scripts/
│   └── check_hygiene.py             # 便携零依赖仓库卫生与密钥扫描脚本
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md     # 中文 PR 自检清单
│   └── ci.yml.example               # GitHub Actions 离线 CI 模板（按需启用）
├── AGENTS.md                        # AI 编程助手协作契约与隐私红线
├── CONTRIBUTING.md                  # 分支约定、提交规范与提 PR 门禁说明
├── CHANGELOG.md                     # 版本演进记录
├── LICENSE                          # MIT License (© 2026 HeLilyian3126)
└── .gitignore                       # 屏蔽本地运行态、密钥与大体积二进制
```

### 一键复现与四重自检

```bash
# 1. 克隆本名片仓
git clone https://github.com/Helilyiaan3126/Helilyiaan3126.git
cd Helilyiaan3126

# 2. 运行标准库自检单测（校验 Mermaid 引号、相对链接、7 个公开仓 URL 与安检门禁）
python -m unittest discover -s tests -v

# 3. 独立运行便携卫生扫描器（期望 0 issues）
python scripts/check_hygiene.py --root .

# 4. 可选：使用 gitleaks 做全仓密钥审计（期望 no leaks found）
gitleaks detect --no-git --source . --redact
```

---

## 六、配套文档与协议

| 文档 | 用途说明 |
| :--- | :--- |
| [README_EN.md](./README_EN.md) | 同步英文个人工作室主页名片 |
| [AGENTS.md](./AGENTS.md) | 面向 AI 编程助手的目录归属、防泄密红线与校验契约 |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | 协作分支、Conventional Commits 与启用 `.github/ci.yml.example` 指引 |
| [CHANGELOG.md](./CHANGELOG.md) | 名片仓结构与公开仓矩阵变更记录 |
| [LICENSE](./LICENSE) | MIT 开源许可协议（`© 2026 HeLilyian3126`） |
