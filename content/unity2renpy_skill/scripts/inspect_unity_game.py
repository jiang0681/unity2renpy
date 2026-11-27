#!/usr/bin/env python3
"""Read-only Unity game directory inspector for Unity -> Ren'Py porting."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


FRAMEWORK_KEYWORDS = {
    "Naninovel": ["naninovel"],
    "BS5 / Bgi / Adv": ["bs5", "advengine", "utage"],
    "Fungus": ["fungus"],
    "YarnSpinner": ["yarnspinner", "yarn."],
    "Ink": ["ink-engine", "ink.runtime"],
    "Live2D Cubism": ["live2d", "cubism", ".moc3"],
    "Spine": ["spine-unity", ".skel"],
    "CriWare (ACB/USM/CPK)": [".acb", ".awb", ".usm", ".cpk", "criware"],
    "Addressables": ["catalog.json", "addressables", "aa/"],
    "DOTween": ["dotween"],
    "TextMeshPro": ["textmeshpro"],
}


def inspect_game_dir(root: Path) -> dict:
    files = [p for p in root.rglob("*") if p.is_file()]
    rel_paths = [p.relative_to(root).as_posix() for p in files]
    lower_paths = [p.lower() for p in rel_paths]

    # Platform detection
    platforms = []
    if any(p.endswith(".exe") or "unityplayer.dll" in p for p in lower_paths):
        platforms.append("Windows")
    if any("libil2cpp.so" in p or "libunity.so" in p or p.endswith(".apk") or p.endswith(".obb") for p in lower_paths):
        platforms.append("Android")
    if any(".app/" in p or p.endswith(".dylib") for p in lower_paths):
        platforms.append("macOS")
    if not platforms:
        platforms.append("Unknown (请人工核对目录结构)")

    # Scripting backend detection
    has_assembly_csharp = [rel for rel, lp in zip(rel_paths, lower_paths) if lp.endswith("managed/assembly-csharp.dll")]
    has_game_assembly = [rel for rel, lp in zip(rel_paths, lower_paths) if lp.endswith("gameassembly.dll") or lp.endswith("libil2cpp.so")]
    has_metadata = [rel for rel, lp in zip(rel_paths, lower_paths) if lp.endswith("global-metadata.dat")]

    if has_game_assembly or has_metadata:
        backend = "IL2CPP"
        if not has_metadata:
            backend += " (警告: 未找到 global-metadata.dat)"
        if not has_game_assembly:
            backend += " (警告: 未找到 GameAssembly.dll / libil2cpp.so)"
    elif has_assembly_csharp:
        backend = "Mono"
    else:
        backend = "Unknown (未发现典型 Managed/Assembly-CSharp.dll 或 IL2CPP 文件)"

    # Asset containers
    assets_files = [rel for rel, lp in zip(rel_paths, lower_paths) if lp.endswith(".assets")]
    ress_files = [rel for rel, lp in zip(rel_paths, lower_paths) if lp.endswith((".ress", ".resource"))]
    level_files = [rel for rel, lp in zip(rel_paths, lower_paths) if Path(lp).name.startswith("level") and "." not in Path(lp).name]
    bundle_files = [rel for rel, lp in zip(rel_paths, lower_paths) if lp.endswith((".bundle", ".unity3d", ".ab"))]
    streaming_assets = [rel for rel, lp in zip(rel_paths, lower_paths) if "/streamingassets/" in f"/{lp}"]
    catalog_files = [rel for rel, lp in zip(rel_paths, lower_paths) if Path(lp).name.startswith("catalog") and lp.endswith((".json", ".hash", ".bin"))]

    # Framework / middleware clues
    clues: dict[str, list[str]] = {}
    for label, kws in FRAMEWORK_KEYWORDS.items():
        matched = [rel for rel, lp in zip(rel_paths, lower_paths) if any(kw in lp for kw in kws)]
        if matched:
            clues[label] = matched[:5]

    return {
        "root": str(root.resolve()),
        "total_files": len(files),
        "platforms": platforms,
        "scripting_backend": backend,
        "backend_evidence": {
            "managed_assembly_csharp": has_assembly_csharp[:5],
            "il2cpp_binary": has_game_assembly[:5],
            "il2cpp_metadata": has_metadata[:5],
        },
        "containers": {
            "dot_assets_count": len(assets_files),
            "ress_or_resource_count": len(ress_files),
            "level_files_count": len(level_files),
            "bundle_files_count": len(bundle_files),
            "streaming_assets_count": len(streaming_assets),
            "addressables_catalogs": catalog_files[:10],
        },
        "framework_clues": clues,
    }


def format_markdown(report: dict) -> str:
    lines = [
        "# Unity 原作目录摸底报告",
        "",
        f"- **扫描目录**：`{report['root']}`",
        f"- **文件总数**：{report['total_files']}",
        f"- **识别平台**：{', '.join(report['platforms'])}",
        f"- **代码后端**：**{report['scripting_backend']}**",
        "",
        "## 后端证据文件",
    ]
    ev = report["backend_evidence"]
    for key, label in [
        ("managed_assembly_csharp", "Mono (`Assembly-CSharp.dll`)"),
        ("il2cpp_binary", "IL2CPP 二进制"),
        ("il2cpp_metadata", "IL2CPP Metadata"),
    ]:
        items = ev[key]
        lines.append(f"- {label}: {', '.join(f'`{x}`' for x in items) if items else '无'}")

    c = report["containers"]
    lines.extend([
        "",
        "## 资源容器统计",
        f"- `.assets` 文件：{c['dot_assets_count']} 个",
        f"- 外部媒体 `.resS` / `.resource`：{c['ress_or_resource_count']} 个",
        f"- 场景 `level*` 文件：{c['level_files_count']} 个",
        f"- AssetBundle (`.bundle`/`.unity3d`/`.ab`)：{c['bundle_files_count']} 个",
        f"- `StreamingAssets/` 内文件：{c['streaming_assets_count']} 个",
        f"- Addressables catalog：{', '.join(f'`{x}`' for x in c['addressables_catalogs']) if c['addressables_catalogs'] else '无'}",
        "",
        "## 框架与中间件线索（仅基于文件名，需进代码二次确认）",
    ])
    if report["framework_clues"]:
        for name, samples in report["framework_clues"].items():
            lines.append(f"- **{name}**：示例 `{samples[0]}` 等")
    else:
        lines.append("- 未从文件名发现明显常见框架，请直接反编译查剧本入口。")

    lines.extend([
        "",
        "## 建议下一步",
        "- Mono 后端 → 读 `chapters/01_解包与语义恢复/04_Mono反编译与行为追踪.md`",
        "- IL2CPP 后端 → 读 `chapters/01_解包与语义恢复/05_IL2CPP与类型恢复.md`",
        "- 先抽 1 张图 + 1 个 Sprite + 1 个剧本对象试导 → 读 `chapters/01_解包与语义恢复/03_静态资源解包.md`",
    ])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="只读扫描 Unity 游戏目录，自动识别平台、Mono/IL2CPP 后端、资源容器与框架线索。"
    )
    parser.add_argument("game_dir", type=Path, help="原版 Unity 游戏安装目录（或解包后的 APK 目录）")
    parser.add_argument("--json", action="store_true", help="输出 JSON 格式而非 Markdown")
    args = parser.parse_args()

    if not args.game_dir.exists() or not args.game_dir.is_dir():
        print(f"Error: directory not found: {args.game_dir}", file=sys.stderr)
        return 1

    report = inspect_game_dir(args.game_dir)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
