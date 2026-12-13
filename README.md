# 何丽连网络文学城

[English](./README_EN.md) | **简体中文**

这里是 **何丽连网络文学城**，平时自己折腾工具和技能的地方，也顺手给工作室的内部伙伴当仓库导航用。

首页只放当前公开、可以直接拉下来用的仓库，最近常更新的排在前面。和本机环境绑得紧的私有仓库、项目素材以及云端算力地址不放公开页，团队里要用直接私下找我拿就行。

---

## 最近常用，直接从这两个开始

### 1. [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) — AIGC 导演工作台（v1.0，好友/本机双模）

如果你要画分镜、管素材或者跑 **MiniMax H3（视频生成模型）**，直接用这个仓库就行，平时不用在本机折腾几十 G 的模型权重和 SSH。

它把画布 v2 界面、本地桥接和纯 HTTP（超文本传输协议）远端调度包在一起，Windows 和 macOS 都能跑。本机有 Codex 时生图默认走本地，视频生成统一收敛为 9 套主力工作流（U32 多图、Tela 极速多图、Tela 极速首尾帧各 480P/768P/1080P）加 3 套辅助件，经云端 6006 边车网关按需开关机；本机配齐显卡时打开 `FEATURE_LOCAL_GPU` 即可在同一套菜单里切本机跑片。仓库内自带现役的 `h3` 提示词技能（已同步至 v2.1）。

### 2. [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) — 平时改得最多的 9 个通用技能（v0.3）

这 9 个 **Agent Skills（智能体技能规范）** 都是日常干活反复改出来的，去掉本机依赖后放出来方便大家直接挂进自己的 AI 助手。最常用的是前面三个：

- **`plain`**（v3.0）：以五条原创教学论为核心的纯文字讲解与长文可读化技能（配按需查阅附页），让 AI 用自然顺口的中文把复杂机制、工程汇报和长报告讲透，英文缩写首现即译，只输出纯文字，不擅自多出网页或图片。
- **`plain-html`**（v7.0）：与 `plain` 逐字共享五条教学论内核的视觉载体技能，把多维对比、参数百科、复习手册、纯文本会议转写整理为零外部依赖的单文件离线 HTML，也支持导出群发长图和在截图上圈注按钮位置。
- **`audio-html`**：给带软件界面截图的实操课录音用。把口语转写稿理成一条清晰主线，把真机截图内嵌进单文件 HTML，做成可以点开看局部特写和分步精讲的互动教程。

另外六个涵盖协作护栏、前端体检与创意制作：

- **`fact-check`**：查证和算账时只认一手源码、日志和运行回执，分清已实测、文档确认和未核实，有改配就直接列差异表。
- **`grill-cut`**：复杂任务开工前先自查已知信息，再把真有分歧的地方一次对齐；或者帮方案做减法，逐项说明保留、降级还是砍掉。
- **`handoff`**：换新对话线程或把项目转给队友时，把真文件路径、已验证与未验证项、以及下一段直接能复制的启动提示词理清楚。
- **`ui-audit`**：结合 Vercel 硬指标体检与 Impeccable 审美批判，专抓前端可访问性硬伤、去 AI 塑料味和工作台界面减法。
- **`video-creative-direction`**：短视频与宣传片创意制作标准，先定内容主张与观看理由，再设计视听结构、做样段验证并分开验收创意与工程。
- **`image-prompt-writing`**：与工具解耦的静态生图提示词写作规范，把角色身份与媒介质感拆开写，用摄影空间和光线语言表现画面。

---

## 平时都在折腾什么

名字叫网络文学城，但平时干的事不止写字，基本围绕这几块转：

平时花精力最多的是 **AIGC 短片和动画制作**。比起一遍遍碰运气抽卡，我更习惯把流程拆开管——前期拉片看镜头结构，中间在画布里排分镜和素材，参数写成固定配置交给脚本校验再跑，出片后对着回执记录审片复盘。顺手也会做一些按时间轴精确渲染的 2.5D 科普小动画。

另一块是 **把复杂内容整理成好读的教程和文档**。最早是整理各种专业课件、摄影和达芬奇剪辑调色课，后来慢慢攒出上面那套 `plain`、`plain-html` 和 `audio-html` 技能，核心想法很简单：不把读者当外行敷衍，也不拿一堆生词吓人，把脉络和细节都摆清楚。

再往下就是 **AI 协作工具和各种顺手的个人小玩意**。日常会按不同模型的脾气分派任务，写点发仓前的隐私扫描脚本省得手滑泄密；业余还会折腾音频转 MIDI（乐器数字接口）扒谱、练琴伴奏、多人网络合奏，偶尔写几个桌面小工具和游戏 Mod 运维脚本图个省事。

---

## 公开仓库导航（9 个活跃 + 1 个已归档）

按更新频率和推荐顺序排好，点名称直达：

| 仓库 | 说明 | 主要技术 |
| :--- | :--- | :--- |
| [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) | AIGC 导演工作台 v1.0：画布 v2、9+3 统一工作流、云端 6006 边车网关、可选本机显卡开关与 `h3` v2.1 技能 | `TypeScript`、`React`、`Python` |
| [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) | 9 个通用 Agent Skills（v0.3）：`plain`、`plain-html`、`audio-html`、`fact-check`、`grill-cut`、`handoff`、`ui-audit`、`video-creative-direction`、`image-prompt-writing` | `Markdown`、`Python` |
| [beat-bridge-studio](https://github.com/Helilyiaan3126/beat-bridge-studio) | 节拍桥接工坊：自然语言节奏案 + 零 SDK 虚拟时钟网页录屏 + FluidSynth MIDI 母带与分幕合流工具 | `Python`、`Node.js`、`HTML/Canvas` |
| [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | 明知分析台：视频拉片拆解、10 块视听结构分析与多引擎提示词反推 | `Python`、`FastAPI` |
| [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | 基于 `infinite-canvas`（MIT）扩展的本地无限画布工作台与分镜看板 | `TypeScript`、`React`、`Node.js` |
| [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | MiniMax H3 声明式 Profile 编译、`17*k+5` 帧网格校验、云端回执溯源与同批 AutoDL 实例复用 | `Python`、`ComfyUI` |
| [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | 零第三方依赖独立审片板：HTTP 206 分段拖动播放、挪位保留审片记录、失效回执标红与双画面配方对比 | `Python`（标准库）、原生前端 |
| [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | 基于无状态 `renderAt(t)`、线性光抠图与共享时间轴 `cues.json` 的 2.5D 分层动画工具包 | `Node.js`、`HTML/CSS/JS` |
| [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | 发仓前本地脱敏与密钥扫描工具箱，带零依赖脚本、本地屏蔽名单隔离和 `pre-commit` 钩子 | `Python`、`PowerShell`、`gitleaks` |
| [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | **已归档快照**：早期 5 个公开技能的只读存档，新版请改用 `heli-core-skills` 与 `aigc-director-studio` | `Markdown`、`Python` |

### 几个工具之间的配合关系

```mermaid
flowchart LR
    subgraph ENTRY["常用入口"]
        STU["aigc-director-studio<br/>(工作台 / 9+3 引擎 / h3技能)"]
        CORE["heli-core-skills<br/>(plain / plain-html / ui-audit 等9个技能)"]
    end

    subgraph MODULES["单独拆出的工具"]
        MDL["mingzhi-director-lab<br/>(拉片拆解 / 提示词反推)"]
        WB["aigc-director-workbench<br/>(无限画布底层)"]
        H3["minimax-h3-profile-engine<br/>(声明式编译 / 回执溯源)"]
        RB["aigc-review-board<br/>(审片板 / 配方对比)"]
        QA["quickanim-25d-kit<br/>(2.5D 线性光时间轴)"]
        BBS["beat-bridge-studio<br/>(零SDK虚拟时钟 / MIDI配乐)"]
    end

    subgraph MISC["发仓与归档"]
        VSK["vibe-ship-kit<br/>(脱敏扫描 / pre-commit)"]
        ARC["aigc-director-skills<br/>(已归档旧快照)"]
    end

    STU -. "底层编译与执行" .-> H3
    MDL --> WB --> H3 --> RB
    QA --> RB
    BBS --> RB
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
