#!/usr/bin/env python3
"""Zero-dependency self-check unit tests for the Helilyiaan3126 public profile repo."""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ACTIVE_PUBLIC_REPOS = (
    "aigc-director-studio",
    "heli-core-skills",
    "beat-bridge-studio",
    "mingzhi-director-lab",
    "aigc-director-workbench",
    "minimax-h3-profile-engine",
    "aigc-review-board",
    "quickanim-25d-kit",
    "vibe-ship-kit",
)

ARCHIVED_PUBLIC_REPOS = (
    "aigc-director-skills",
)

PUBLIC_REPOS = ACTIVE_PUBLIC_REPOS + ARCHIVED_PUBLIC_REPOS

ALLOWED_ACCOUNT_REPOS = set(PUBLIC_REPOS) | {"Helilyiaan3126"}

MERMAID_BLOCK_RX = re.compile(r"```mermaid\s*\r?\n(.*?)\r?\n```", re.DOTALL)
FENCED_BLOCK_RX = re.compile(r"```.*?```", re.DOTALL)
MD_LINK_RX = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
ACCOUNT_URL_RX = re.compile(r"https://github\.com/Helilyiaan3126/([A-Za-z0-9._-]+)")
TYPO_ACCOUNT_URL_RX = re.compile(r"https://github\.com/HeLilyian3126/")

# Match quoted Mermaid node labels so we can strip them before checking for unquoted ones.
QUOTED_MERMAID_LABEL_RX = re.compile(
    r'\[\s*"[^"]*"\s*\]|\(\s*"[^"]*"\s*\)|\{\s*"[^"]*"\s*\}'
)
UNQUOTED_MERMAID_BRACKET_RX = re.compile(r"\[([^\]]+)\]")
UNQUOTED_MERMAID_BRACE_RX = re.compile(r"\{([^\}]+)\}")
UNQUOTED_MERMAID_PAREN_RX = re.compile(r"\b[A-Za-z_][A-Za-z0-9_-]*\(([^)]+)\)")

FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("win_user_path", re.compile(r"(?i)[A-Za-z]:\x5cUsers\x5c[^\x5c\s\"'`]+")),
    ("hardcoded_drive_path", re.compile(r"(?i)[EF]:\x5c")),
    ("local_hostname", re.compile(r"DESKTOP-[A-Z0-9]+")),
    ("tailscale_ip_or_domain", re.compile(r"(?i)(?:\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b|[a-z0-9.-]+\.ts\.net\b)")),
    ("token_github_classic", re.compile(r"\bghp_[A-Za-z0-9]{20,}\b")),
    ("token_github_oauth", re.compile(r"\bgho_[A-Za-z0-9]{20,}\b")),
    ("token_github_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("token_huggingface", re.compile(r"\bhf_[A-Za-z0-9]{20,}\b")),
    ("token_openai_like", re.compile(r"\bsk-(?:proj-[A-Za-z0-9_-]{20,}|[A-Za-z0-9]{16,})\b")),
    ("token_anthropic", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("token_aws_access_key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("private_key_header", re.compile(r"BEGIN [A-Z ]+ PRIVATE KEY")),
)

EXPECTED_CORE_SKILLS = (
    "plain",
    "plain-html",
    "audio-html",
    "fact-check",
    "grill-cut",
    "handoff",
    "ui-audit",
    "video-creative-direction",
    "image-prompt-writing",
)

BANNED_EN_BUZZWORDS = (
    "one-stop",
    "seamless",
    "empower",
    "game-changer",
    "revolutionary",
    "synergy",
)

BANNED_AI_BUZZWORDS = (
    "赋能",
    "抓手",
    "闭环",
    "矩阵",
    "生态",
    "心智占位",
    "底层逻辑",
    "顶层设计",
    "降维打击",
    "组合拳",
    "全栈一站式",
    "无缝丝滑",
    "极致优雅",
    "全面打通",
)


def _iter_markdown_files() -> list[Path]:
    files: list[Path] = []
    for p in ROOT.rglob("*.md"):
        if ".git" in p.relative_to(ROOT).parts:
            continue
        files.append(p)
    return sorted(files)


def _find_unquoted_mermaid_labels(block: str) -> list[tuple[int, str]]:
    violations: list[tuple[int, str]] = []
    for lineno, raw_line in enumerate(block.splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("%%"):
            continue
        stripped = QUOTED_MERMAID_LABEL_RX.sub("[]", line)
        for rx in (
            UNQUOTED_MERMAID_BRACKET_RX,
            UNQUOTED_MERMAID_BRACE_RX,
            UNQUOTED_MERMAID_PAREN_RX,
        ):
            for m in rx.finditer(stripped):
                label = m.group(1)
                if any(ch in label for ch in ("(", ")", "/", "<br")):
                    violations.append((lineno, raw_line))
    return violations


class ProfileRepoTests(unittest.TestCase):
    def test_bilingual_readmes_exist_and_sync_headers(self) -> None:
        zh_path = ROOT / "README.md"
        en_path = ROOT / "README_EN.md"
        self.assertTrue(zh_path.is_file(), "README.md must exist")
        self.assertTrue(en_path.is_file(), "README_EN.md must exist")

        zh_text = zh_path.read_text(encoding="utf-8")
        en_text = en_path.read_text(encoding="utf-8")

        self.assertIn("[English](./README_EN.md) | **简体中文**", zh_text)
        self.assertIn("English | [简体中文](./README.md)", en_text)

        zh_lines = zh_text.splitlines()
        en_lines = en_text.splitlines()
        self.assertGreaterEqual(len(zh_lines), 70, f"README.md too short: {len(zh_lines)} lines")
        self.assertLessEqual(len(zh_lines), 180, f"README.md too long: {len(zh_lines)} lines")
        self.assertGreaterEqual(len(en_lines), 65, f"README_EN.md too short: {len(en_lines)} lines")
        self.assertLessEqual(len(en_lines), 180, f"README_EN.md too long: {len(en_lines)} lines")

        for word in BANNED_AI_BUZZWORDS:
            self.assertNotIn(word, zh_text, f"Banned buzzword found in README.md: {word}")

        en_lower = en_text.lower()
        for word in BANNED_EN_BUZZWORDS:
            self.assertNotIn(word, en_lower, f"Banned buzzword found in README_EN.md: {word}")

        for text_name, text in (("README.md", zh_text), ("README_EN.md", en_text)):
            for skill in EXPECTED_CORE_SKILLS + ("h3",):
                self.assertIn(f"`{skill}`", text, f"Missing skill `{skill}` in {text_name}")

    def test_public_repo_urls_complete_and_whitelisted(self) -> None:
        for name in ("README.md", "README_EN.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertIsNone(
                TYPO_ACCOUNT_URL_RX.search(text),
                f"{name} contains misspelled GitHub account URL slug",
            )
            for repo in PUBLIC_REPOS:
                expected_url = f"https://github.com/Helilyiaan3126/{repo}"
                self.assertIn(expected_url, text, f"Missing public repo URL in {name}: {expected_url}")

        zh_text = (ROOT / "README.md").read_text(encoding="utf-8")
        en_text = (ROOT / "README_EN.md").read_text(encoding="utf-8")
        self.assertIn(
            f"{len(ACTIVE_PUBLIC_REPOS)} 个活跃 + {len(ARCHIVED_PUBLIC_REPOS)} 个已归档",
            zh_text,
            "README.md active/archived repo count mismatch",
        )
        self.assertIn(
            f"{len(ACTIVE_PUBLIC_REPOS)} Active + {len(ARCHIVED_PUBLIC_REPOS)} Archived",
            en_text,
            "README_EN.md active/archived repo count mismatch",
        )
        for archived_repo in ARCHIVED_PUBLIC_REPOS:
            zh_line = next((line for line in zh_text.splitlines() if f"[{archived_repo}]" in line), "")
            en_line = next((line for line in en_text.splitlines() if f"[{archived_repo}]" in line), "")
            self.assertIn("已归档", zh_line, f"README.md missing archive notice for {archived_repo}")
            self.assertIn("Archived", en_line, f"README_EN.md missing archive notice for {archived_repo}")

        for md_file in _iter_markdown_files():
            text = md_file.read_text(encoding="utf-8")
            for match in ACCOUNT_URL_RX.finditer(text):
                repo_slug = match.group(1).removesuffix(".git")
                self.assertIn(
                    repo_slug,
                    ALLOWED_ACCOUNT_REPOS,
                    f"Unexpected non-public repo slug '{repo_slug}' referenced in {md_file.relative_to(ROOT)}",
                )

    def test_mermaid_parenthesized_labels_are_quoted(self) -> None:
        # Prove the detector catches unquoted parenthesized/slash labels and allows quoted ones.
        self.assertTrue(_find_unquoted_mermaid_labels("A[bad (label)]"))
        self.assertTrue(_find_unquoted_mermaid_labels("B{check a/b}"))
        self.assertFalse(_find_unquoted_mermaid_labels('A["good (label) / ok<br/>line2"]'))

        for name in ("README.md", "README_EN.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            blocks = MERMAID_BLOCK_RX.findall(text)
            self.assertGreaterEqual(len(blocks), 1, f"{name} must contain a Mermaid diagram")

        for md_file in _iter_markdown_files():
            text = md_file.read_text(encoding="utf-8")
            for idx, block in enumerate(MERMAID_BLOCK_RX.findall(text), start=1):
                violations = _find_unquoted_mermaid_labels(block)
                if violations:
                    lineno, raw_line = violations[0]
                    self.fail(
                        f"Unquoted Mermaid label with special chars in "
                        f"{md_file.relative_to(ROOT)} block #{idx} line {lineno}: {raw_line}"
                    )

    def test_relative_markdown_links_have_no_broken_targets(self) -> None:
        root_resolved = ROOT.resolve()
        for md_file in _iter_markdown_files():
            raw = md_file.read_text(encoding="utf-8")
            without_code = FENCED_BLOCK_RX.sub("", raw)
            for match in MD_LINK_RX.finditer(without_code):
                target = match.group(1).strip()
                if not target:
                    continue
                target = target.split()[0].strip("<>")
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                rel_part = target.split("#", 1)[0]
                if not rel_part:
                    continue
                resolved = (md_file.parent / rel_part).resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken relative link '{target}' in {md_file.relative_to(ROOT)}",
                )
                self.assertTrue(
                    resolved.is_relative_to(root_resolved),
                    f"Relative link escapes repo root '{target}' in {md_file.relative_to(ROOT)}",
                )

    def test_no_hardcoded_local_paths_or_sensitive_patterns(self) -> None:
        for p in sorted(ROOT.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT)
            if ".git" in rel.parts or "__pycache__" in rel.parts:
                continue
            if rel == Path("scripts/check_hygiene.py") or rel == Path("tests/test_profile.py"):
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            for lineno, line in enumerate(text.splitlines(), start=1):
                for rule_name, rx in FORBIDDEN_PATTERNS:
                    self.assertIsNone(
                        rx.search(line),
                        f"Forbidden pattern '{rule_name}' matched in {rel}:{lineno}",
                    )

    def test_required_engineering_files_and_no_live_workflows(self) -> None:
        required = (
            "AGENTS.md",
            "CONTRIBUTING.md",
            "CHANGELOG.md",
            "LICENSE",
            ".gitignore",
            ".github/PULL_REQUEST_TEMPLATE.md",
            ".github/ci.yml.example",
            "scripts/check_hygiene.py",
        )
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"Missing required file: {rel}")

        self.assertFalse(
            (ROOT / ".github" / "workflows").exists(),
            ".github/workflows/ must not exist; keep CI template in .github/ci.yml.example",
        )

    def test_check_hygiene_script_passes(self) -> None:
        script = ROOT / "scripts" / "check_hygiene.py"
        proc = subprocess.run(
            [sys.executable, str(script), "--root", str(ROOT)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            f"check_hygiene.py failed (rc={proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}",
        )
        self.assertIn("0 issues", proc.stdout)

    def test_check_hygiene_script_catches_modern_tokens_and_paths(self) -> None:
        script = ROOT / "scripts" / "check_hygiene.py"
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            proj_token = "sk-" + "proj-" + "aB3dE5fG7hJ9kL1mN3pQ5rS7"
            ant_token = "sk-" + "ant-" + "api03-aB3dE5fG7hJ9kL1mN3pQ5rS7"
            win_path = "C:" + chr(92) + "Users" + chr(92) + "demo" + chr(92) + "secret.txt"
            (tmp_root / "leak.txt").write_text(
                f"{proj_token}\n{ant_token}\n{win_path}\n",
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(script), "--root", str(tmp_root)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 1)
            self.assertIn("token_openai_like", proc.stderr)
            self.assertIn("token_anthropic", proc.stderr)
            self.assertIn("win_user_path", proc.stderr)
            self.assertNotIn(proj_token, proc.stderr)
            self.assertNotIn(ant_token, proc.stderr)


if __name__ == "__main__":
    unittest.main()
