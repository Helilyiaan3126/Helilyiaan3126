# 何丽连网路文学城

[English](./README_EN.md) | **简体中文**

![Studio: 何丽连网路文学城](https://img.shields.io/badge/Studio-%E4%BD%95%E4%B8%BD%E8%BF%9E%E7%BD%91%E8%B7%AF%E6%96%87%E5%AD%A6%E5%9F%8E-1f6feb)
![Flagship: AIGC Director Studio](https://img.shields.io/badge/Flagship-AIGC%20Director%20Studio-8957e5)
![Core Skills: 6](https://img.shields.io/badge/Core%20Skills-6%20Battle--Tested-2ea043)
![Public Repos: 8 Active + 1 Archived](https://img.shields.io/badge/Public%20Repos-8%20Active%20%2B%201%20Archived-0969da)
![License: MIT](https://img.shields.io/badge/License-MIT-6e7781)

> **主理人开场白**：欢迎来到 **何丽连网路文学城**。这里是我的个人工作台，也是面向内部伙伴日常取用工具、技能和参考样本的总导航站。
>
> **这里放什么**：只放我在长期创作与工程实战里打磨顺手、能直接拿来出活的东西——最新潮、最能打的放在最前面；那些依赖本机环境或按项目单独授权的私有仓库与云端算力地址不挂公开首页，内部需要时直接找我私发即可。

---

## 快速导航

- [一、王牌拳头产品（最新潮、直接拿去用）](#一王牌拳头产品最新潮直接拿去用)
- [二、我的涉猎领域与手头习惯](#二我的涉猎领域与手头习惯)
- [三、公开仓库全景导航（按最新推荐排序）](#三公开仓库全景导航按最新推荐排序)
- [四、工作室干活的四条默契](#四工作室干活的四条默契)
- [五、本主页仓目录、自检与配套文档](#五本主页仓目录自检与配套文档)

---

## 一、王牌拳头产品（最新潮、直接拿去用）

下面这两套是目前工作室更新最勤、实战检验最多、推荐内部成员直接作为起手式的王牌入口：

### 1. AIGC 导演制片一体工作台：[`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio)

如果你要拍 AIGC 短片、管分镜画布或跑 **MiniMax H3（视频生成模型）**，直接拉这个新仓，不用从头配本机大环境：

- **本地零权重、零 SSH**：Windows 与 macOS 通用。本机装有 Codex 时生图默认走本地内置生图不占云端显卡，生视频与 2K 超分通过纯 HTTP 发往维护好的云端主/备算力实例。
- **无限画布 + 纯 HTTP 引擎**：集成交互式无限画布工作台、7 工具本地桥接与声明式渲染调度，并发上传自动隔离防串图，拿不到回执绝不盲目双倍扣费重提。
- **随仓附带现役王牌 `h3` 技能**：自带按官方六段式与三段式语法整理、叠加实测避雷红线的 `h3` 提示词技能，把仓库地址和私发配置交给你的 AI 助手，3 步就能起盘拍片。

### 2. 六大通用核心技能包：[`heli-core-skills`](https://github.com/Helilyiaan3126/heli-core-skills)

工作室日常历练最久、跨项目高频复用的 6 个通用 **Agent Skills（智能体技能规范）**，重点主推三件套内容表达王牌与三条工程护栏：

| 分类 | 技能名称 | 它能帮你干什么 | 为什么最能打 |
| :--- | :--- | :--- | :--- |
| **内容表达王牌** | **`plain`** | 纯文字说人话、系统巡检报告与长文去机械腔润色 | 严守“地图先行、大白话进门、高难度终局”；英文缩写首现即译，只删套话不丢真实参数和 ID，绝不擅自出网页 |
| **内容表达王牌** | **`plain-html`** | 超多维对比、纯文本会议纪要页、群发长图与截图圈注 | 零外部依赖单文件离线 HTML + `1.5x/2x` 群发长图，严格按大卡直览、长文折叠排版，桌面 `1440px` 与手机 `390px` 双端对齐 |
| **内容表达王牌** | **`audio-html`** | 课程/实操录音（或转写稿）配软件真机截图出互动教程 | 先抽单条知识主线，再做 Base64 内嵌真机子图 + `5–9` 个单键热区点击展开五段式精讲，支持键盘左右翻页导览 |
| **工程协作护栏** | **`fact-check`** | 查真伪、追根因、横向比价、算终端真实有效成本 | 拒绝拿二手摘要猜答案，必读一手源码和回执；拆清已实测/源码确认/未核实三层边界，有减配必列差异表 |
| **工程协作护栏** | **`grill-cut`** | 复杂需求开工前 1 轮对齐，或给臃肿方案做减法审查 | 问之前先自己查清已知事实，只留关键分歧一轮拍板；对冗余流程直接给「保留 / 降级 / 砍掉」明确裁决 |
| **工程协作护栏** | **`handoff`** | 任意时刻冻结进度切新线程，或把项目打包交接给队友 | 严格切分「已验证 vs 未验证」，附上真实文件直链与可整段复制的新线程冷启动提示词，绝不拿临时文件污染仓库 |

---

## 二、我的涉猎领域与手头习惯

何丽连网路文学城听起来像写作基地，实际上是一个把「写作叙事、视觉审美、教学讲透和工程自动化」拧在一起玩的个人实验场。日常主要折腾四个方向：

1. **AIGC 短片导演与审美把关**
   专注可复现的片场管线而不是盲目抽卡：主攻东方骨相、手绘墨线与纸芝居质感，排斥塑料感和油腻模板脸；从上游拉片拆解、中游无限画布调度、声明式参数编译，到下游带着真实回执的审片复盘，每一步都追求可追溯、好返修。
2. **亲和向教学与互动 HTML 教程编译**
   长期打磨科普与软件实操教程，总结出一套「先搭全局地图、再用日常比喻进门、最后不降智推到完整机理」的讲法；同时写了全套离线 HTML 编译器和实机圈注工具，让教程发进群里脱离原目录、断网也能点开看。
3. **多模型 AI 编排与工作流工程**
   习惯把不同模型按擅长工种分工（规划、语义精校、审美判断 vs 大体量编码、批量脚本），把高频踩过的坑沉淀成可跨设备挂载的 `SKILL.md` 规范，再用零依赖安检脚本守住底线，不让配置和代码互相打架。
4. **声音、互动实验与个人折腾副线**
   工作之外还玩音频转 MIDI 扒谱与练琴伴奏工具、多人网络分轨合奏同步实验、轻量化桌面语音与离线阅读小工具，偶尔写点单机游戏 Mod 管理与高分屏诊断脚本顺手解决生活琐事。

---

## 三、公开仓库全景导航（按最新推荐排序）

下面汇总当前 **8 个活跃公开仓** 与 **1 个已归档历史快照**，最新、最推荐直接上手的排在最前面：

### 工作室能力地图

```mermaid
flowchart LR
    subgraph TOP["最新主推王牌入口"]
        direction LR
        STU["aigc-director-studio<br/>(好友版工作台 / 纯HTTP引擎 / h3技能)"]
        CORE["heli-core-skills<br/>(plain / plain-html / audio-html 等6大技能)"]
    end

    subgraph PIPE["专业生产与开源组件"]
        direction LR
        MDL["mingzhi-director-lab<br/>(拉片拆解 / 提示词反推)"]
        WB["aigc-director-workbench<br/>(无限画布总控台原型)"]
        H3["minimax-h3-profile-engine<br/>(声明式编译 / 17*k+5门禁)"]
        RB["aigc-review-board<br/>(HTTP 206 审片与回执溯源)"]
        QA["quickanim-25d-kit<br/>(无状态 renderAt(t) 2.5D 动画)"]
    end

    subgraph BASE["发仓安检与历史快照"]
        direction LR
        VSK["vibe-ship-kit<br/>(洁净室扫描 / pre-commit 安检)"]
        ARC["aigc-director-skills<br/>(已归档早期公开技能快照)"]
    end

    STU -. "拆解与编译底层能力" .-> H3
    MDL --> WB --> H3 --> RB
    QA --> RB
    CORE -. "工程防线与教程输出" .-> VSK
```

### 全量公开仓一览

| 推荐序 | 公开仓库 | 状态 | 核心定位与亮点 | 主要技术栈 |
| :---: | :--- | :---: | :--- | :--- |
| 1 | [aigc-director-studio](https://github.com/Helilyiaan3126/aigc-director-studio) | 王牌主推 | **AIGC 导演工作台好友版**：无限画布 + 纯 HTTP 远端 MiniMax H3 引擎 + 官方机械忠实版 `h3` 技能，Win/Mac 开箱即用 | `TypeScript`、`React`、`Python` |
| 2 | [heli-core-skills](https://github.com/Helilyiaan3126/heli-core-skills) | 王牌主推 | **精选 6 大通用 Agent Skills**：含 `plain`、`plain-html`、`audio-html` 三件套表达王牌，以及 `fact-check`、`grill-cut`、`handoff` | `Markdown`、`Python`、`Agent Skills` |
| 3 | [mingzhi-director-lab](https://github.com/Helilyiaan3126/mingzhi-director-lab) | 活跃 | **明知分析台**：AIGC 自动拉片拆解、10 块视听乐高结构解剖与多引擎（MiniMax H3 / Seedance）提示词反推 | `Python`、`FastAPI` |
| 4 | [aigc-director-workbench](https://github.com/Helilyiaan3126/aigc-director-workbench) | 活跃 | **导演无限画布总控台**：基于 `infinite-canvas`（MIT）扩展的本地 Studio Bridge、分镜看板与调度界面 | `TypeScript`、`React`、`Node.js` |
| 5 | [minimax-h3-profile-engine](https://github.com/Helilyiaan3126/minimax-h3-profile-engine) | 活跃 | **声明式编译与运行引擎**：MiniMax H3 / Krea-2 / MOSS / RelayVSR 编译门禁、`17*k+5` 帧网格校验与云端执行 | `Python`、`ComfyUI`、`MiniMax H3` |
| 6 | [aigc-review-board](https://github.com/Helilyiaan3126/aigc-review-board) | 活跃 | **零依赖独立审片板**：支持 HTTP 206 Range（分段流式拖拽播放）与真实 `*_receipt.json` 参数溯源 | `Python`（标准库）、原生前端 |
| 7 | [quickanim-25d-kit](https://github.com/Helilyiaan3126/quickanim-25d-kit) | 活跃 | **确定性 2.5D 科普动画套件**：纯无状态 `renderAt(t)` HTML/CSS/JS 时间轴与 HyperFrames 混合帧率渲染 | `Node.js`、`HTML/CSS/JS`、`HyperFrames` |
| 8 | [vibe-ship-kit](https://github.com/Helilyiaan3126/vibe-ship-kit) | 活跃 | **洁净室发仓与防泄密工具箱**：零依赖隐私扫描、本地 blocklist 隔离与 `pre-commit` 双拦截模板 | `Python`（标准库）、`PowerShell`、`gitleaks` |
| 9 | [aigc-director-skills](https://github.com/Helilyiaan3126/aigc-director-skills) | 已归档 | **早期技能历史快照**（只读存档）：早期 5 项开源技能历史版，最新通用技能请用 `heli-core-skills`，最新 H3 请用 `aigc-director-studio` | `Markdown`、`Python`、`Agent Skills` |

### 内部成员 5 秒速查：手头要干这事就点这里

- **要连云端直接拍 AIGC 短片 / 用 `h3` 写分镜** → 直接进 [`aigc-director-studio`](https://github.com/Helilyiaan3126/aigc-director-studio)
- **要写说人话长文 / 出离线 HTML 会议纪要 / 把录音和软件截图编成互动教程** → 直接进 [`heli-core-skills`](https://github.com/Helilyiaan3126/heli-core-skills)
- **要拆解爆款视频的机位剪辑与反推提示词** → 进 [`mingzhi-director-lab`](https://github.com/Helilyiaan3126/mingzhi-director-lab)
- **要做带精准时间轴和字幕卡点的 2.5D 科普动画 & 溯源审片** → 看 [`quickanim-25d-kit`](https://github.com/Helilyiaan3126/quickanim-25d-kit) 与 [`aigc-review-board`](https://github.com/Helilyiaan3126/aigc-review-board)
- **要把个人项目干净脱敏发上 GitHub** → 直接套用 [`vibe-ship-kit`](https://github.com/Helilyiaan3126/vibe-ship-kit)

---

## 四、工作室干活的四条默契

1. **确定性代码守红线，AI 只做高杠杆判断**
   帧网格对齐（`17*k+5`）、目录逃逸拦截、密钥与本机路径扫描全写成零依赖脚本和单测，绝不靠在提示词里写“请你千万注意”碰运气。
2. **先定规格、编译防呆，再进推理队列**
   拒绝对着几十个节点手改参数。所有配方固化进声明式 Profile（规格清单），越界与缺失直接 **Fail-Closed（默认拒绝／宁可拦住也不误放行）**。
3. **只认真实回执，不靠口头印象复盘**
   成片和参数快照、工作流指纹成对落盘，坏片好片都能直接对照回执找原因，把偶然出的好片变成可复制配方。
4. **洁净室发仓与盲拆复现**
   源码仓与本地数据库、媒体文件、密钥物理分开；每个公开仓带齐中文说明和离线单测，复制到空白目录不靠本机路径也能跑绿。

---

## 五、本主页仓目录、自检与配套文档

```bash
git clone https://github.com/Helilyiaan3126/Helilyiaan3126.git
cd Helilyiaan3126
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

| 配套文档 | 用途说明 |
| :--- | :--- |
| [README_EN.md](./README_EN.md) | 同步英文个人工作室主页名片 |
| [AGENTS.md](./AGENTS.md) | AI 编程助手协作契约与隐私白名单规则 |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | 分支规范与启用 `.github/ci.yml.example` 指引 |
| [CHANGELOG.md](./CHANGELOG.md) | 主页升级与公开仓版本演进记录 |
| [LICENSE](./LICENSE) | MIT 开源许可协议（`© 2026 HeLilyian3126`） |
