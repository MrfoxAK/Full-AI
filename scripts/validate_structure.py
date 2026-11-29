"""Validate required workspace paths and local Markdown links."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "ROADMAP.md",
    "PROGRESS.md",
    "PROJECTS.md",
    "GLOSSARY.md",
    "CHANGELOG.md",
    "pyproject.toml",
    ".github/workflows/quality.yml",
] + [
    f"{i:02d}_{name}"
    for i, name in enumerate(
        [
            "Python",
            "Mathematics",
            "SQL_and_Databases",
            "Data_Science",
            "Machine_Learning",
            "Deep_Learning",
            "NLP",
            "Computer_Vision",
            "Transformers_and_LLMs",
            "Generative_AI",
            "RAG",
            "Agentic_AI",
            "Full_Stack_AI",
            "MLOps_and_Deployment",
            "Capstone_Projects",
            "Interview_Preparation",
        ],
        1,
    )
]


def main() -> int:
    errors = [f"Missing: {item}" for item in REQUIRED if not (ROOT / item).exists()]
    pattern = re.compile(r"(?<!!)\[[^]]*]\(([^)]+)\)")
    for doc in ROOT.rglob("*.md"):
        text = doc.read_text(encoding="utf-8")
        for raw in pattern.findall(text):
            target = raw.split("#", 1)[0].strip().strip("<>")
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if not (doc.parent / target).resolve().exists():
                errors.append(f"Broken link: {doc.relative_to(ROOT)} -> {raw}")
    if errors:
        print("\n".join(errors))
        return 1
    print("Structure and local Markdown links are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
