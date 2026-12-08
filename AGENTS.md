# AGENTS.md — AI 编程助手协作契约 (`Helilyiaan3126`)

本文档面向在本仓库工作的 AI 编程助手（T3 Code / Codex / Claude Code / Antigravity）与维护者，定义目录归属、绝对隐私红线与提交前必跑验证门禁。

---

## 一、仓库定位与目录归属

本仓库是 `Helilyiaan3126` 账号（「何丽连网络文学城」工作室）的 **GitHub 公开主页名片仓（PUBLIC）**，`README.md` 会直接渲染在 GitHub 个人主页顶部。

| 路径 | 职责说明 |
| :--- | :--- |
| `README.md` | 简体中文主名片（保持 70–180 行、平实去油、面向内部伙伴且零 AI 空话套话） |
| `README_EN.md` | 同步英文对照名片（与中文版保持同等技术深度，且 10 个展示公开仓链接与归档状态一致） |
| `tests/test_profile.py` | 零第三方依赖标准库 `unittest`，校验 Mermaid 语法、相对链接、公开仓清单与安检门禁 |
| `scripts/check_hygiene.py` | 便携零依赖仓库卫生扫描脚本，严禁降低扫描严格度 |
| `.github/ci.yml.example` | GitHub Actions 离线 CI 模板（严禁在缺少 `workflow` scope 时直接移动到 `.github/workflows/`） |
| `.github/PULL_REQUEST_TEMPLATE.md` | 中文 PR 自检清单 |

---

## 二、绝对禁止事项（红线）

1. **严禁泄露任何私有仓库或私密业务**：本名片仓只允许展示当前账号的公开开源仓库（见 `tests/test_profile.py` 白名单）。严禁在正文、注释、测试或提交说明中写入任何私有仓库名、私有业务详情或内部组织名称。
2. **严禁出现本机隐私与敏感凭证**：严禁写入本机用户名、个人真实姓名、本地盘符路径、主机名、内网/Tailscale 地址、任何 API Token、私钥或真实账号标识。
3. **严禁直接创建 `.github/workflows/`**：若推送环境未授予 `workflow` OAuth scope，直接提交 workflow 文件会导致 `git push` 被拒；所有 CI 变更先维护在 `.github/ci.yml.example`。
4. **Mermaid 语法铁律**：`README.md` 与 `README_EN.md` 中所有含括号 `()`、方括号 `[]`、斜杠 `/` 或 `<br/>` 的 Mermaid 节点标签，必须用英文双引号 `""` 包住，防止 GitHub 渲染解析报错。
5. **严禁堆砌 AI 空话**：禁止使用「赋能、全栈一站式、无缝丝滑、极致优雅、革新型、全面打通」等虚浮表述。

---

## 三、修改后的必跑验证命令

任何修改在提交前必须全部通过（在仓库根目录执行，零第三方依赖）：

```bash
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
gitleaks detect --no-git --source . --redact
```

执行 `git commit` 后再补跑一次历史扫描：

```bash
gitleaks detect --source . --redact
```

提交身份须保持 GitHub noreply 邮箱（`HeLilyian3126 <234020538+Helilyiaan3126@users.noreply.github.com>`），默认分支为 `main`。
