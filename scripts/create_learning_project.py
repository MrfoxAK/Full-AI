"""Create a safe learning-project skeleton inside a module."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", value.lower()).strip("_")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("module", help="Example: 01_Python")
    parser.add_argument("level", choices=["beginner", "intermediate", "advanced"])
    parser.add_argument("name")
    args = parser.parse_args()
    module = (ROOT / args.module).resolve()
    if module.parent != ROOT or not module.is_dir():
        raise SystemExit("Module must be an existing direct child of the repository root.")
    destination = module / "projects" / args.level / slug(args.name)
    if destination.exists():
        raise SystemExit(f"Project already exists: {destination}")
    for folder in [destination / "src", destination / "tests", destination / "docs"]:
        folder.mkdir(parents=True)
        (folder / ".gitkeep").touch()
    (destination / "README.md").write_text(
        f"# {args.name}\n\n## Objective\n\nDefine the problem and acceptance criteria.\n\n## Deliverables\n\n- [ ] Implementation\n- [ ] Tests\n- [ ] Evaluation\n- [ ] Documentation\n",
        encoding="utf-8",
    )
    print(f"Created {destination}")


if __name__ == "__main__":
    main()
