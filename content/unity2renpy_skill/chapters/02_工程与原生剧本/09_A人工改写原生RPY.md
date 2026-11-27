---
title: 09｜路线 A：人工改写原生 RPY
---
# 09｜路线 A：人工改写原生 RPY

[全书目录](../../目录.md) · [阶段目录](目录.md) · [上一章：工程骨架](08_RenPy最小工程.md) · [下一章：生成器转换](10_A生成器转换原生RPY.md)

如果原作篇幅不算太长、结构比较零碎（写转换脚本反而更费劲），或者你打算移植的同时顺手精修演出，人工改写是最直接的路线。它写出来的 `.rpy` 最清爽可读，但最大的风险是**手一滑漏掉隐藏条件、空台词演出或真实结局**。

## 原作语义 → Ren’Py 语句对照表

| 原作里在做什么 | Ren’Py 怎么写 | 容易漏掉的细节 |
| --- | --- | --- |
| 显示台词 | `Character` / `say` | 固定对白 ID、语音、富文本格式、等待与已读 |
| 无条件跳转 | `jump` | 跳到稳定 `label`；动态算出来的目标要单独处理 |
| 进子场景再回来 | `call` / `return` | **别把 `call` 偷懒写成 `jump`**，不然回不来了 |
| 条件分支 | `if / elif / else` | 注意变量类型、未定义默认值和分支合流点 |
| 玩家选项 | `menu` | 保留原始选项 ID、隐藏条件、何时标记“已选” |
| 换图 / 清图 | `scene / show / hide` | 注意图层、槽位 tag，**别用一个 `scene` 把头像和遮罩一起清空** |
| 复杂组合演出 | 命名辅助函数 / ATL | 同时开始的动作要一起触发，别写成逐条卡死等待 |

## 6 步手工改写流程

1. **先搭架子再填肉**：按场景拆好 `.rpy` 文件，先把所有 `label` 入口、出口和跳转关系写出来。
2. **对着底账核对逻辑**：照着 [第 06 章](../01_解包与语义恢复/06_剧本定位与语义恢复.md) 的语义表，把所有条件、变量和“没台词但有动作的空节点”逐个勾销。
3. **定义和正文分开**：角色、立绘、背景、站位和动作写进 `definitions/`；正文只写干干净净的调用和直接语音路径。
4. **按组启动，别乱卡顿**：同一组里的换立绘、播 BGM、播语音一起发出去，再进对白或等待。
5. **每句台词配写死的 `id`**：把原程序的 PC 位置记在离线来源表里，别只靠正文里的注释对账。
6. **逐场验收**：每改完一场戏，测一遍分支、语音、动画和滚轮回滚，再接下一场。

## 真实案例长什么样（扬羽蝶）

下面这段来自随书源码 [chapter01/scene_02.rpy](../../materials/code/koganeisou/story/chapters/chapter01/scene_02.rpy)，一眼就能看懂正文多清爽：

```renpy
    $ kg_begin('Chapter01', 7)
    $ kg_move_sprite('Bustshot1', kg_center_2)
    $ kg_play_audio('kogane_bgm0', 'audio/bgm/m14.opus', loop=True)
    $ kg_voice_gain(1.0)
    voice "audio/voice/yuto/chapter01/yuto_0101_0001.opus"
    window show
    yuto "「い、一億五千万円！？」" id kg_chapter01_d00007
```

* `kg_begin` 记下来源位置和这一组的共同起点时间；
* `kg_move_sprite` 调用拆在定义文件里的具名动作 `kg_center_2`；
* `id kg_chapter01_d00007` 锁定了这句台词的身份，对应中文就在 [tl/schinese/.../scene_02.rpy](../../materials/code/koganeisou/tl/schinese/story/chapters/chapter01/scene_02.rpy) 里按同一个 ID 挂载。

## 带子场景调用的教学例子

```renpy
default clues_seen = set()

label investigate:
    menu:
        "检查窗边" if "window" not in clues_seen:
            call inspect_window
        "结束调查":
            jump after_investigation
    jump investigate

label inspect_window:
    "窗台上有一张纸条。" id clue_window_001
    $ clues_seen.add("window")
    return

label after_investigation:
    "调查告一段落。" id clue_end_001
    return
```

> 注意细节：这里把“已调查”放在 `inspect_window` 播完对白后才写入（而不是一点选项就写入）。如果原作是点了就写入，或者滚轮回滚后要撤回，一定要跟原作一致。

## 两个常见踩坑与验收

* **别为了“好看”删掉保护逻辑**：比如同槽位换图时的防闪烁保护、必要的 `kg_end` 等待，删了看似代码变短，一跑就穿帮。
* **验收**：对着原场景核对台词、分支、语音、图层顺序和最终停在屏幕上的立绘；再专门试一次“滚轮回滚到选项前 → 改选另一条线”，确认变量跟着撤回、能正常走新路线。

参考源码：[scene_02.rpy](../../materials/code/koganeisou/story/chapters/chapter01/scene_02.rpy)、[main.rpy](../../materials/code/koganeisou/main.rpy)、[native_images.rpy](../../materials/code/koganeisou/native_images.rpy)，完整阅读指南见 [扬羽蝶阅读实例](../../materials/扬羽蝶阅读实例.md)。
