---
title: 08｜搭建 Ren’Py 最小工程，先跑通第一条完整路径
---
# 08｜搭建 Ren’Py 最小工程，先跑通第一条完整路径

[全书目录](../../目录.md) · [阶段目录](目录.md) · [上一章：中间格式](../01_解包与语义恢复/07_中间格式与身份契约.md) · [下一章：人工改写原生 RPY](09_A人工改写原生RPY.md)

> 选路线 B 的同学：看完这一章直接进 [第 12 章专用 VM 架构](../03_专用VM/12_BVM架构与数据加载.md)。

很多移植项目烂尾在第一步：还没跑通两句对话，就急着把几千张图和整套复杂 UI 塞进工程，结果报错几十条根本不知道错在哪。这一章的目标只有一个——**先搭一个干净骨架，让文字、选择、跳转和存读档跑通**。

## 搭建 5 步走

1. **分清 SDK 和游戏工程**：按 [第 01 章](../00_开工准备/01_工作区与证据.md) 布局，SDK 放 `renpy/renpy-<版本>-sdk/`，用 Launcher 新建唯一正式工程放 `renpy/<游戏工程>/`。**千万别把游戏写进 SDK 自带的 Tutorial 示例目录里**。
2. **定下画布与主语言**：建工程时确认虚拟分辨率（常见 1920×1080）和默认语言；本书主要参考 Ren’Py 8.6.2（并兼容 8.5.3 的规则记录，详见 [Ren’Py 接口说明](../../materials/RenPy接口说明.md)）。
3. **先装好能显示中文/日文的字体，跑通 20 行最小故事**：先不塞任何原作图片和复杂 UI。
4. **接一小段真内容试水**：路线 A 接 1 个已审定场景；路线 B 接 1 个极简小程序和事件桥接。
5. **做一次“冷读”测试**：用 Launcher 跑一次 `Lint`（静态体检），实际进游戏选一个分支 → 存档 → **彻底关掉游戏进程再重开** → 读档，确认画面、台词和变量全对。

## 20 行零素材最小启动脚本（放 `game/script.rpy`）

```renpy
define narrator_friend = Character("朋友")
default visited_library = False

label start:
    narrator_friend "今天去哪里？" id demo_intro
    menu:
        "去图书馆":
            $ visited_library = True
            jump library
        "回家":
            jump home

label library:
    narrator_friend "这里很安静。" id demo_library
    jump home

label home:
    if visited_library:
        "带着借来的书回家。" id demo_home_book
    else:
        "直接回家。" id demo_home_direct
    return
```

## 推荐的 `game/` 目录拆分（别全塞进 `script.rpy`）

Ren’Py 会自动扫描 `game/` 下的所有子目录 `.rpy` 文件，按职责拆开，以后改台词、换立绘、修 UI 互不打架（范例见 [黄金蝶场景](../../materials/code/koganeisou/story/chapters/chapter01/scene_02.rpy) 与 [中文译文](../../materials/code/koganeisou/tl/schinese/story/chapters/chapter01/scene_02.rpy)）：

| `game/` 内的路径 | 放什么 |
| --- | --- |
| `script.rpy` | `label start` 和主路由入口 |
| `options.rpy` | 游戏名、版本号、打包排除规则 |
| `gui.rpy` | 字体、字号、主题色和基础尺寸 |
| `screens.rpy` | 界面入口和 `screen` 定义 |
| `rpy/story/chapters/<章节>/` | 每场戏一个 `.rpy` 文件（别把整章几万行写进一个文件） |
| `rpy/story/definitions/characters/` | 说话人定义，以及按“人物 / 衣装 / 远近”拆分的立绘定义 |
| `rpy/story/definitions/images/` | 按“背景 / CG / 特效”拆分的图片定义 |
| `rpy/story/definitions/transforms/` | 常用站位和动作变换 |
| `tl/<语言>/story/chapters/<章节>/` | 与原场景目录结构一一对应的翻译文件 |
| `rpy/runtime/` | 演出辅助、状态管理、路线 B 的事件桥接 |
| `rpy/ui/` | 拆出来的存档页、历史页、设置页和公共按钮控件 |
| `python-packages/` | 纯 Python 算法或几何计算模块 |
| `data/` | 路线 B 的剧本数据或其他运行时数据 |
| `images/`、`audio/`、`movies/`、`fonts/` | 最终要发包的媒体与字体资源 |

> 跨文件有加载先后依赖时，用 `init -10 python:` / `init 10 python:` 明确优先级，别靠文件名字母顺序碰运气。

## 两个新手必踩的状态坑

* **`default` vs `define`**：会随着游玩改变的状态（比如好感度、调查进度）用 `default`；不会变的常量和角色/图片定义用 `define`。
* **外部 Python 模块的全局变量不会自动回滚**：写在 `python-packages/` 里的普通全局字典，玩家滚鼠标回滚（rollback）时 Ren’Py 管不到它！路线 B 的状态管理详见 [第 15 章](../03_专用VM/15_BVM存档回滚与已读.md)。

## 4 条常见误区

* **界面出现方块字（豆腐块）**：先查字体文件和样式作用域，别反复折腾文件 UTF-8 编码。
* **`Lint` 全绿不代表没 Bug**：`Lint` 查不到路线 B 里 JSON 拼错的资源路径，也查不到安卓手机播不了某种视频编码。
* **改完 `.rpy` 界面没变**：删掉或改名 `.rpy` 后，旧的 `.rpyc` 缓存可能还在生效，记得清理孤儿 `.rpyc`（见 [第 31 章](../07_打包与维护/31_桌面构建与发行清单.md)）。
* **从 SDK 示例抄 UI 别只抄一半**：连带它依赖的样式、变量和 action 一起核对清楚。

这一章验收：记录所用 SDK 版本，跑通上面的最小分支和关进程冷读。
