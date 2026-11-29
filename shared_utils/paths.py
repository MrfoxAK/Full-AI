"""Portable workspace path helpers."""

from pathlib import Path


def repository_root() -> Path:
    """Return the Full-AI repository root."""
    return Path(__file__).resolve().parents[1]
