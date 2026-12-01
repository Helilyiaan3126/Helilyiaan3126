## 变更摘要

<!-- 简要说明本次对个人工作室名片仓的改动目的与影响范围 -->

- [ ] 更新中文主名片 `README.md`
- [ ] 同步英文对照名片 `README_EN.md`
- [ ] 更新公开仓清单 / Mermaid 工具链图
- [ ] 更新单测或工程配套文件

---

## 提 PR 前必过自检清单

- [ ] 已运行 `python -m unittest discover -s tests -v` 且全部通过
- [ ] 已运行 `python scripts/check_hygiene.py --root .` 且返回 `0 issues`
- [ ] 已运行 `gitleaks detect --no-git --source . --redact` 且返回 `no leaks found`
- [ ] 已确认未泄露任何私有仓库名称、私密业务描述、真实姓名或本机路径
- [ ] 已确认所有含括号 `()`、斜杠 `/` 或 `<br/>` 的 Mermaid 节点均加英文双引号
- [ ] 已确认未创建 `.github/workflows/`（CI 模板仅维护在 `.github/ci.yml.example`）
- [ ] 已同步更新 `README.md` 与 `README_EN.md`（若涉及文案或链接变更）
