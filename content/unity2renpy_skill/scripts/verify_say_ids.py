#!/usr/bin/env python3
"""Read-only checker for Ren'Py explicit dialogue IDs and tl/<lang>/ translation coverage."""

from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import sys


# Matches explicit Ren'Py say IDs at end of a dialogue line, e.g.:
#   yuto "Hello" id kg_chapter01_d00007
#   "Narration" id d_leave (nointeract)
SAY_ID_RE = re.compile(
    r'^(?P<indent>[ \t]*)'
    r'(?:[A-Za-z_][A-Za-z0-9_.]*[ \t]+)?'
    r'"(?:[^"\\]|\\.)*"'
    r'(?:[ \t]+(?:nointeract|\([^)]*\)))*'
    r'[ \t]+id[ \t]+(?P<say_id>[A-Za-z_][A-Za-z0-9_]*)\b'
)

# Matches translate blocks, e.g.:
#   translate schinese kg_chapter01_d00007:
TL_BLOCK_RE = re.compile(
    r'^[ \t]*translate[ \t]+(?P<lang>[A-Za-z_][A-Za-z0-9_]*)[ \t]+(?P<say_id>[A-Za-z_][A-Za-z0-9_]*)[ \t]*:'
)


def scan_story_ids(story_dir: Path, exclude_tl: Path | None) -> dict[str, list[str]]:
    found: dict[str, list[str]] = defaultdict(list)
    for path in sorted(story_dir.rglob("*.rpy")):
        if exclude_tl is not None:
            try:
                path.resolve().relative_to(exclude_tl.resolve())
                continue
            except ValueError:
                pass
        text = path.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            stripped = line.lstrip()
            if not stripped or stripped.startswith("#"):
                continue
            m = SAY_ID_RE.match(line)
            if m:
                rel = path.relative_to(story_dir).as_posix()
                found[m.group("say_id")].append(f"{rel}:{lineno}")
    return found


def scan_tl_ids(tl_lang_dir: Path, lang: str) -> dict[str, list[str]]:
    found: dict[str, list[str]] = defaultdict(list)
    if not tl_lang_dir.exists():
        return found
    for path in sorted(tl_lang_dir.rglob("*.rpy")):
        text = path.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            stripped = line.lstrip()
            if not stripped or stripped.startswith("#"):
                continue
            m = TL_BLOCK_RE.match(line)
            if m and m.group("lang") == lang and m.group("say_id") != "strings":
                rel = path.relative_to(tl_lang_dir).as_posix()
                found[m.group("say_id")].append(f"{rel}:{lineno}")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(
        description="检查 Ren'Py 正文显式对白 ID 唯一性及 tl/<语言>/ 译文覆盖率（只读扫描）。"
    )
    parser.add_argument("game_dir", type=Path, help="Ren'Py 的 game 目录（或故事根目录）")
    parser.add_argument("--story-subdir", default="", help="可选：只扫描 game 下的指定子目录，如 rpy/story")
    parser.add_argument("--lang", default=None, help="可选：要核对覆盖率的语言名，如 schinese")
    parser.add_argument("--max-samples", type=int, default=20, help="最多打印多少条缺失/多余样本（默认 20）")
    parser.add_argument("--json", action="store_true", help="以 JSON 格式输出报告")
    args = parser.parse_args()

    if not args.game_dir.exists() or not args.game_dir.is_dir():
        print(f"Error: directory not found: {args.game_dir}", file=sys.stderr)
        return 1

    story_dir = args.game_dir / args.story_subdir if args.story_subdir else args.game_dir
    tl_root = args.game_dir / "tl"

    story_ids = scan_story_ids(story_dir, exclude_tl=tl_root if tl_root.exists() else None)
    dup_story = {k: v for k, v in story_ids.items() if len(v) > 1}

    result: dict = {
        "story_dir": str(story_dir.resolve()),
        "unique_story_ids": len(story_ids),
        "duplicate_story_ids": dup_story,
    }

    exit_code = 0
    if dup_story:
        exit_code = 2

    if args.lang:
        tl_lang_dir = tl_root / args.lang
        tl_ids = scan_tl_ids(tl_lang_dir, args.lang)
        dup_tl = {k: v for k, v in tl_ids.items() if len(v) > 1}
        story_set = set(story_ids.keys())
        tl_set = set(tl_ids.keys())
        missing = sorted(story_set - tl_set)
        orphan = sorted(tl_set - story_set)
        coverage = (len(story_set & tl_set) / len(story_set) * 100.0) if story_set else 0.0

        result["translation"] = {
            "lang": args.lang,
            "tl_dir": str(tl_lang_dir.resolve()),
            "unique_tl_ids": len(tl_ids),
            "duplicate_tl_ids": dup_tl,
            "missing_count": len(missing),
            "missing_samples": missing[: args.max_samples],
            "orphan_count": len(orphan),
            "orphan_samples": orphan[: args.max_samples],
            "coverage_percent": round(coverage, 2),
        }
        if dup_tl or missing:
            exit_code = 2

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return exit_code

    print(f"正文目录: {result['story_dir']}")
    print(f"唯一显式对白 ID 数: {result['unique_story_ids']}")
    print(f"正文重复 ID 数: {len(dup_story)}")
    for k, locs in list(dup_story.items())[: args.max_samples]:
        print(f"  [重复] {k}: {', '.join(locs)}")

    if "translation" in result:
        t = result["translation"]
        print(f"\n译文语言: {t['lang']} ({t['tl_dir']})")
        print(f"唯一译文 ID 数: {t['unique_tl_ids']}")
        print(f"译文重复 ID 数: {len(t['duplicate_tl_ids'])}")
        print(f"译文覆盖率: {t['coverage_percent']}% (缺 {t['missing_count']} 条, 多余孤儿 {t['orphan_count']} 条)")
        if t["missing_samples"]:
            print("  [漏翻示例]: " + ", ".join(t["missing_samples"]))
        if t["orphan_samples"]:
            print("  [孤儿译文示例]: " + ", ".join(t["orphan_samples"]))

    print("\n提示: 本脚本为轻量正则静态体检，正式发包前请再跑一次 Ren'Py Launcher 的 Lint。")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
