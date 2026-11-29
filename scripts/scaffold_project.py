"""Copy a reusable template without overwriting an existing destination."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("template", help="Directory name under templates/")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    source = ROOT / "templates" / args.template
    destination = args.destination.resolve()
    if not source.is_dir():
        raise SystemExit(f"Unknown template: {args.template}")
    if destination.exists():
        raise SystemExit(f"Destination already exists: {destination}")
    shutil.copytree(source, destination)
    print(f"Created {destination}")


if __name__ == "__main__":
    main()
