# 贡献与维护指南 (`CONTRIBUTING.md`)

欢迎维护或提出改进建议。本仓库是公开个人工作室名片仓，遵循与主工程仓一致的洁净室质量门禁。

---

## 一、分支命名与提交规范

- **分支命名**：
  - `feat/<short-name>`：新增公开项目展示、架构图升级或校验规则扩展
  - `fix/<short-name>`：修复断链、Mermaid 渲染问题或文案事实偏差
  - `docs/<short-name>`：同步中英文名片排版与说明文档
- **提交信息（Conventional Commits）**：
  - 示例：`docs: update 7-repo showcase matrix`、`test: tighten mermaid label quoting check`、`chore: sync hygiene scanner`

---

## 二、提 PR 前必跑门禁

在发起 Pull Request 前，请确认以下检查全部通过：

```bash
# 1. 运行标准库自检单测（Mermaid 引号、相对链接、公开仓 URL、安检门禁）
python -m unittest discover -s tests -v

# 2. 运行便携零依赖安检脚本（必须 0 issues）
python scripts/check_hygiene.py --root .

# 3. 运行密钥与凭证扫描（必须 no leaks found）
gitleaks detect --no-git --source . --redact
```

额外人工复核项：
1. `README.md` 与 `README_EN.md` 保持同步，且 `README.md` 篇幅控制在 70–180 行之间（`README_EN.md` 为 65–180 行）。
2. 仅链接已确认 `PUBLIC` 的开源仓库，不引入任何私有仓库名称或本机绝对路径。
3. 所有含括号 `()`、斜杠 `/` 或 `<br/>` 的 Mermaid 节点均已使用英文双引号包裹。

---

## 三、启用 GitHub Actions 云端 CI

为兼容不含 `workflow` scope 的推送令牌，本仓库默认将 CI 模板保存在 [`.github/ci.yml.example`](./.github/ci.yml.example)，未直接放置于 `.github/workflows/`。

当你的 GitHub 令牌具备 `workflow` 权限或准备在网页端启用自动 CI 时，按以下两步开启：

```bash
mkdir -p .github/workflows
cp .github/ci.yml.example .github/workflows/ci.yml
```

合并后即可在每次 Push / Pull Request 自动执行 `unittest` 与 `scripts/check_hygiene.py --root .`。
