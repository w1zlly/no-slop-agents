#!/usr/bin/env python3
"""Installer for the no-slop-agents skill (Claude Code & Codex)."""

import argparse
import shutil
import sys
from datetime import datetime
from pathlib import Path

SKILL_NAME = "no-slop-agents"
ITEMS_TO_COPY = ["SKILL.md", "scripts", "references", "evals", "README.md", "LICENSE"]


def get_targets(agent: str, project: Path | None) -> list[tuple[str, Path]]:
    base = project.resolve() if project else Path.home()
    targets = []
    if agent in ("all", "claude"):
        targets.append(("Claude Code", base / ".claude" / "skills" / SKILL_NAME))
    if agent in ("all", "codex"):
        targets.append(("Codex", base / ".agents" / "skills" / SKILL_NAME))
    return targets


def install_to(source_dir: Path, dest: Path, force: bool) -> str:
    if dest.exists():
        if not force:
            return f"SKIP (already exists, use --force to update): {dest}"
        backup_root = dest.parent.parent / "skills-backup"
        backup_root.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup_dest = backup_root / f"{SKILL_NAME}-{stamp}"
        shutil.move(str(dest), str(backup_dest))

    dest.mkdir(parents=True, exist_ok=True)
    for item in ITEMS_TO_COPY:
        src = source_dir / item
        if not src.exists():
            continue
        dst = dest / item
        if src.is_dir():
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
    return f"INSTALLED: {dest}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Install no-slop-agents skill.")
    parser.add_argument("--agent", choices=["all", "claude", "codex"], default="all")
    parser.add_argument("--project", type=Path, default=None, help="Install into a single repo")
    parser.add_argument("--force", action="store_true", help="Overwrite existing copy (with backup)")
    args = parser.parse_args()

    source_dir = Path(__file__).resolve().parent
    if not (source_dir / "SKILL.md").exists():
        print("Error: SKILL.md not found next to install.py", file=sys.stderr)
        return 1

    for label, dest in get_targets(args.agent, args.project):
        status = install_to(source_dir, dest, args.force)
        print(f"[{label}] {status}")

    print("\nRestart your agent if the skill does not appear immediately.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
