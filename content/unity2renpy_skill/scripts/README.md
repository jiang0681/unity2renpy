---
title: 通用移植巡检脚本（scripts/）
---
# 通用移植巡检脚本（`scripts/`）

[全书目录](../目录.md) · [技能入口](../SKILL.md)

这里收录 3 个**零第三方依赖**（仅用 Python 3 标准库）的通用小工具，覆盖开工建目录、原作摸底、对白 ID 与翻译体检三个最高频的机械活。

| 脚本 | 干什么用 | 常用命令示例 |
| --- | --- | --- |
| [`init_workspace.py`](./init_workspace.py) | 按 [第 01 章](../chapters/00_开工准备/01_工作区与证据.md) 一键建好 `<项目>_Rebuild` 标准目录与 `.gitignore` | `python3 scripts/init_workspace.py MyGame --base-dir ./` |
| [`inspect_unity_game.py`](./inspect_unity_game.py) | 扫描 Unity 游戏目录，自动识别平台、Mono/IL2CPP、资源容器和框架线索 | `python3 scripts/inspect_unity_game.py /path/to/UnityGame` |
| [`verify_say_ids.py`](./verify_say_ids.py) | 扫描 Ren’Py 工程正文与 `tl/<语言>/`，查重 ID、漏翻、孤儿译文和覆盖率 | `python3 scripts/verify_say_ids.py /path/to/game --lang schinese` |

每个脚本都支持 `--help` 查看完整参数，且 [`inspect_unity_game.py`](./inspect_unity_game.py) 与 [`verify_say_ids.py`](./verify_say_ids.py) 都是**纯只读扫描**，不会修改你的任何游戏文件。
