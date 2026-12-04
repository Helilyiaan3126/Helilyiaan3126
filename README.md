# 何丽连网络文学城

[English](./README_EN.md) | **简体中文**

这里是 **何丽连网络文学城**，平时自己折腾工具和技能的地方，也顺手给工作室的内部伙伴当仓库导航用。

首页只放当前公开、可以直接拉下来用的仓库，最近常更新的排在前面。和本机环境绑得紧的私有仓库、项目素材以及云端算力地址不放公开页，团队里要用直接私下找我拿就行。

---

## 最近常用，直接从这两个开始

### 1. [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) — AIGC 导演工作台（好友版）

如果你要画分镜、管素材或者跑 **MiniMax H3（视频生成模型）**，直接用这个仓库就行，不用在本机折腾几十 G 的模型权重和 SSH。

它把无限画布界面、本地桥接和纯 HTTP（超文本传输协议）远端调度包在一起，Windows 和 macOS 都能跑。本机有 Codex 时生图默认走本地，生视频和 2K 超分走纯 HTTP 发往云端主备实例，内置了并发隔离和防重复提交。仓库里也自带现役的 `h3` 提示词技能，把仓库和私发的云端地址一起交给你的 AI 助手，按说明三步就能用起来。

### 2. [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) — 平时改得最多的 6 个通用技能

这 6 个 **Agent Skills（智能体技能规范）** 都是日常干活反复改出来的，去掉本机依赖后放出来方便大家直接挂进自己的 AI 助手。最常用的是前面三个：

- **`plain`**：让 AI 用自然顺口的中文把复杂东西讲清楚。适合长技术报告、系统巡检和架构说明，英文缩写首次出现顺手翻成中文，保留原始数据和编号，只输出纯文字，不擅自多出网页或图片。
- **`plain-html`**：把多维度对比、纯文本会议转写或复习材料整理成零外部依赖的单文件离线 HTML（网页文件），也支持导出群发长图和在截图上圈注按钮位置。文件发到哪儿双击都能直接打开。
- **`audio-html`**：给带软件界面截图的实操课录音用。把口语转写稿理成一条清晰主线，把真机截图内嵌进单文件 HTML，做成可以点开看局部特写和分步精讲的互动教程。

另外三个顺手附在一起，用来减少协作返工：

- **`fact-check`**：查证和算账时只认一手源码、日志和运行回执，分清已实测、文档确认和未核实，有改配就直接列差异表。
- **`grill-cut`**：复杂任务开工前先自查已知信息，再把真有分歧的地方一次对齐；或者帮方案做减法，逐项说明保留、降级还是砍掉。
- **`handoff`**：换新对话线程或把项目转给队友时，把真文件路径、已验证与未验证项、以及下一段直接能复制的启动提示词理清楚。

---

## 平时都在折腾什么

名字叫网络文学城，但平时干的事不止写字，基本围绕这几块转：

平时花精力最多的是 **AIGC 短片和动画制作**。比起一遍遍碰运气抽卡，我更习惯把流程拆开管——前期拉片看镜头结构，中间在画布里排分镜和素材，参数写成固定配置交给脚本校验再跑，出片后对着回执记录审片复盘。顺手也会做一些按时间轴精确渲染的 2.5D 科普小动画。

另一块是 **把复杂内容整理成好读的教程和文档**。最早是整理各种专业课件、摄影和达芬奇剪辑调色课，后来慢慢攒出上面那套 `plain`、`plain-html` 和 `audio-html` 技能，核心想法很简单：不把读者当外行敷衍，也不拿一堆生词吓人，把脉络和细节都摆清楚。

再往下就是 **AI 协作工具和各种顺手的个人小玩意**。日常会按不同模型的脾气分派任务，写点发仓前的隐私扫描脚本省得手滑泄密；业余还会折腾音频转 MIDI（乐器数字接口）扒谱、练琴伴奏、多人网络合奏，偶尔写几个桌面小工具和游戏 Mod 运维脚本图个省事。

---

## 公开仓库导航（8 个活跃 + 1 个已归档）

按更新频率和推荐顺序排好，点名称直达：

| 仓库 | 说明 | 主要技术 |
| :--- | :--- | :--- |
| [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) | 好友版 AIGC 导演工作台 + 纯 HTTP 远端 MiniMax H3 引擎 + `h3` 提示词技能（首选入口） | `TypeScript`、`React`、`Python` |
| [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) | 6 个通用 Agent Skills：`plain`、`plain-html`、`audio-html`、`fact-check`、`grill-cut`、`handoff` | `Markdown`、`Python` |
| [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | 明知分析台：视频拉片拆解、10 块视听结构分析与多引擎提示词反推 | `Python`、`FastAPI` |
| [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | 基于 `infinite-canvas`（MIT）扩展的本地无限画布工作台与分镜看板 | `TypeScript`、`React`、`Node.js` |
| [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | MiniMax H3 等工作流的声明式 Profile（固化参数配置）编译、`17*k+5` 帧网格校验与云端执行 | `Python`、`ComfyUI` |
| [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | 零第三方依赖独立审片板：HTTP 206 分段拖动播放与 `*_receipt.json` 参数溯源 | `Python`（标准库）、原生前端 |
| [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | 基于无状态 `renderAt(t)` 时间轴和 HyperFrames 的 2.5D 分层动画工具包 | `Node.js`、`HTML/CSS/JS` |
| [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | 发仓前本地脱敏与密钥扫描工具箱，带零依赖脚本、本地屏蔽名单隔离和 `pre-commit` 钩子 | `Python`、`PowerShell`、`gitleaks` |
| [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | **已归档快照**：早期 5 个公开技能的只读存档，新版请改用 `heli-core-skills` 与 `aigc-director-studio` | `Markdown`、`Python` |

### 几个工具之间的配合关系

```mermaid
flowchart LR
    subgraph ENTRY["常用入口"]
        STU["aigc-director-studio<br/>(工作台 / 纯HTTP引擎 / h3技能)"]
        CORE["heli-core-skills<br/>(plain / plain-html / audio-html 等6个技能)"]
    end

    subgraph MODULES["单独拆出的工具"]
        MDL["mingzhi-director-lab<br/>(拉片拆解 / 提示词反推)"]
        WB["aigc-director-workbench<br/>(无限画布底层)"]
        H3["minimax-h3-profile-engine<br/>(声明式编译 / 帧网格校验)"]
        RB["aigc-review-board<br/>(审片板 / 回执溯源)"]
        QA["quickanim-25d-kit<br/>(2.5D 时间轴动画)"]
    end

    subgraph MISC["发仓与归档"]
        VSK["vibe-ship-kit<br/>(脱敏扫描 / pre-commit)"]
        ARC["aigc-director-skills<br/>(已归档旧快照)"]
    end

    STU -. "底层编译与执行" .-> H3
    MDL --> WB --> H3 --> RB
    QA --> RB
```

---

## 本仓自检与配套文件

改动主页前跑一遍本地校验（零第三方依赖）：

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

配套文档：[README_EN.md](./README_EN.md) · [AGENTS.md](./AGENTS.md) · [CONTRIBUTING.md](./CONTRIBUTING.md) · [CHANGELOG.md](./CHANGELOG.md) · [LICENSE](./LICENSE)
