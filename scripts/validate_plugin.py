#!/usr/bin/env python3
"""Validate Agentic Company plugin layout for Marketplace preflight."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[a-z0-9]([a-z0-9.-]*[a-z0-9])?$")


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    manifest_path = ROOT / ".cursor-plugin" / "plugin.json"
    if not manifest_path.is_file():
        fail("missing .cursor-plugin/plugin.json")

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"plugin.json invalid JSON: {exc}")

    name = manifest.get("name")
    if not name or not NAME_RE.match(name):
        fail("plugin.json name must be kebab-case")

    for key in ("displayName", "version", "description", "license"):
        if not manifest.get(key):
            fail(f"plugin.json missing {key}")

    logo = manifest.get("logo")
    if logo and not (ROOT / logo).is_file():
        fail(f"logo not found: {logo}")

    rules = list((ROOT / "rules").glob("*.mdc"))
    if len(rules) < 5:
        fail(f"expected ≥5 rules, found {len(rules)}")

    for rule in rules:
        text = rule.read_text(encoding="utf-8")
        if not text.startswith("---"):
            fail(f"rule missing frontmatter: {rule.name}")
        if "description:" not in text.split("---", 2)[1]:
            fail(f"rule missing description: {rule.name}")

    skills_root = ROOT / "skills"
    skill_files = list(skills_root.glob("*/SKILL.md"))
    if len(skill_files) < 2:
        fail(f"expected ≥2 skills, found {len(skill_files)}")

    for skill in skill_files:
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---"):
            fail(f"skill missing frontmatter: {skill.parent.name}")
        fm = text.split("---", 2)[1]
        if "name:" not in fm or "description:" not in fm:
            fail(f"skill incomplete frontmatter: {skill.parent.name}")

    agent = ROOT / "agents" / "operator-onboarder.md"
    if not agent.is_file():
        fail("missing agents/operator-onboarder.md")

    for rel in (
        "README.md",
        "LICENSE",
        "CHANGELOG.md",
        "PUBLISH.md",
        "docs/PLAYBOOK.md",
        "docs/01_Onboarding_Interview.md",
        "docs/02_Task_Recipes.md",
        "docs/04_Feedback_Loop.md",
        "onboarding/index.html",
        "assets/logo.svg",
    ):
        if not (ROOT / rel).is_file():
            fail(f"missing {rel}")

    # Keep always-on rules/skills/agents generic (case study lives in docs/ + onboarding)
    banned = ("SofIA", "SebastIAn", "ANDAFACIL®")
    for sub in ("rules", "skills", "agents"):
        for f in (ROOT / sub).rglob("*"):
            if not f.is_file():
                continue
            if f.suffix.lower() not in {".md", ".mdc"}:
                continue
            text = f.read_text(encoding="utf-8", errors="ignore")
            for token in banned:
                if token in text:
                    fail(f"brand leakage {token!r} in {f.relative_to(ROOT)}")

    for rel in (
        "docs/00_WHAT_IT_DOES.md",
        "docs/05_INTEGRATIONS_SETUP.md",
        "docs/06_CASE_STUDY_ANDAFACIL.md",
        "docs/07_AUTONOMOUS_JOBS.md",
    ):
        if not (ROOT / rel).is_file():
            fail(f"missing {rel}")

    print("OK")
    print(f"  name: {name}")
    print(f"  version: {manifest.get('version')}")
    print(f"  rules: {len(rules)}")
    print(f"  skills: {len(skill_files)}")


if __name__ == "__main__":
    main()
