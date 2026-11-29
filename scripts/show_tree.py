"""Display a portable repository tree while skipping generated directories."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {".git", ".venv", "node_modules", "__pycache__"}


def walk(path: Path, prefix: str = "") -> None:
    entries = sorted(
        (p for p in path.iterdir() if p.name not in SKIP),
        key=lambda p: (p.is_file(), p.name.lower()),
    )
    for index, entry in enumerate(entries):
        last = index == len(entries) - 1
        print(f"{prefix}{'└── ' if last else '├── '}{entry.name}{'/' if entry.is_dir() else ''}")
        if entry.is_dir():
            walk(entry, prefix + ("    " if last else "│   "))


print(f"{ROOT.name}/")
walk(ROOT)
