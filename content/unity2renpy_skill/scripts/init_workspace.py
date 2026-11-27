#!/usr/bin/env python3
"""Initialize a standard <Project>_Rebuild workspace layout for Unity -> Ren'Py porting."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


SUBDIRS = [
    "renpy",
    "resources/raw",
    "resources/extracted",
    "reference/contracts",
    "reference/source_maps",
    "reference/ui_refs",
    "tools/bin",
    "branding",
    "backups/fonts",
    "backups/master_images",
    "notebook",
    "cache/current",
]

GITIGNORE_CONTENT = """# Temporary outputs and external tool scratch files
cache/
**/__pycache__/
*.pyc

# Ren'Py runtime artifacts & SDK / distribution builds
renpy/*-sdk/
renpy/*-dists/
renpy/*/game/cache/
renpy/*/game/saves/
renpy/*/log.txt
renpy/*/errors.txt
renpy/*/traceback.txt

# Raw copyrighted game assets & backups (keep local, do not commit)
resources/raw/
resources/extracted/
backups/

# OS & editor files
.DS_Store
Thumbs.db
.vscode/
"""


def init_workspace(project_name: str, base_dir: Path, include_source_data: bool, dry_run: bool) -> Path:
    folder_name = project_name if project_name.endswith("_Rebuild") else f"{project_name}_Rebuild"
    root = (base_dir / folder_name).resolve()

    dirs_to_create = list(SUBDIRS)
    if include_source_data:
        dirs_to_create.append("source_data")

    if dry_run:
        print(f"[DRY-RUN] Workspace root: {root}")
        for rel in dirs_to_create:
            print(f"  mkdir -p {root / rel}")
        print(f"  write {root / '.gitignore'}")
        return root

    for rel in dirs_to_create:
        (root / rel).mkdir(parents=True, exist_ok=True)

    gitignore = root / ".gitignore"
    if not gitignore.exists():
        gitignore.write_text(GITIGNORE_CONTENT, encoding="utf-8")

    readme = root / "notebook" / "README.md"
    if not readme.exists():
        readme.write_text(
            f"# {project_name} 移植工作笔记\n\n"
            "- 原版与补丁放在 `resources/raw/`（只读，切勿原地改文件）。\n"
            "- 正式解包产物按构建放进 `resources/extracted/<构建>/`。\n"
            "- 唯一正式 Ren’Py 工程与 SDK 分别放在 `renpy/` 下。\n"
            "- 外部工具临时结果写入 `cache/current/`。\n",
            encoding="utf-8",
        )

    print(f"Created workspace: {root}")
    for rel in dirs_to_create:
        print(f"  + {rel}/")
    print("  + .gitignore")
    print("  + notebook/README.md")
    return root


def main() -> int:
    parser = argparse.ArgumentParser(
        description="一键创建标准 Unity -> Ren'Py 移植工作区目录（<项目名>_Rebuild）。"
    )
    parser.add_argument("project_name", help="项目名称（自动补齐 _Rebuild 后缀）")
    parser.add_argument("--base-dir", type=Path, default=Path("."), help="工作区父目录，默认当前目录")
    parser.add_argument("--with-source-data", action="store_true", help="按需额外创建 source_data/ 目录")
    parser.add_argument("--dry-run", action="store_true", help="仅预览将要创建的目录，不实际写入")
    args = parser.parse_args()

    if not args.project_name.strip():
        print("Error: project_name cannot be empty.", file=sys.stderr)
        return 1

    init_workspace(args.project_name.strip(), args.base_dir, args.with_source_data, args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
