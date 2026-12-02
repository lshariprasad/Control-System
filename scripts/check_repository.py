#!/usr/bin/env python3
"""Check repository structure and local Markdown links without running Scilab."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def scilab_sources(root: Path) -> list[Path]:
    return [
        path
        for path in root.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and path.suffix.lower() in {".sce", ".sci"}
    ]


def check_repository(root: Path) -> list[str]:
    errors: list[str] = []
    readme = root / "README.md"
    if not readme.is_file():
        errors.append("README.md is missing")
    else:
        content = readme.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(content):
            target = match.group(1).strip().split()[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("//") or not parsed.path:
                continue
            relative = Path(unquote(parsed.path))
            resolved = (root / relative).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(f"Markdown link escapes repository: {target}")
                continue
            if not resolved.exists():
                errors.append(f"Broken local Markdown link: {target}")

    if not scilab_sources(root):
        errors.append("No .sce or .sci Scilab source files were found")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = check_repository(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Repository structure OK: {len(scilab_sources(root))} Scilab source files found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
