"""Summarize checked and unchecked Markdown tasks."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
files = [ROOT / "PROGRESS.md", *ROOT.glob("[0-9][0-9]_*/PROGRESS.md")]
checked = total = 0
for path in files:
    text = path.read_text(encoding="utf-8")
    states = re.findall(r"^- \[([ xX])\] ", text, flags=re.MULTILINE)
    total += len(states)
    checked += sum(state.lower() == "x" for state in states)
percent = (checked / total * 100) if total else 0
print(f"Progress: {checked}/{total} tasks complete ({percent:.1f}%)")
