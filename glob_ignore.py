"""Lightweight .gitignore-style path matcher using fnmatch and Path."""
from __future__ import annotations

import fnmatch
from pathlib import Path


def load_ignore_patterns(ignore_file: str | Path) -> list[str]:
    patterns: list[str] = []
    for raw in Path(ignore_file).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line and not line.startswith("#"):
            patterns.append(line)
    return patterns


def is_ignored(rel_path: str, patterns: list[str]) -> bool:
    rel = rel_path.replace("\\", "/").lstrip("/")
    ignored = False
    for pat in patterns:
        negate = pat.startswith("!")
        body = pat[1:] if negate else pat
        clean = body.rstrip("/")
        matched = fnmatch.fnmatch(rel, clean) or any(fnmatch.fnmatch(part, clean) for part in rel.split("/"))
        if matched:
            ignored = not negate
    return ignored
