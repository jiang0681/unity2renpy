# 区块开始：galm_confirm_screens.rpy
# 原版通用确认框外观，不移动系统鼠标。
transform galm_tip_backdrop:
    alpha 0.0
    easeout_quad 0.2 alpha 0.85

transform galm_tip_slide:
    xoffset 1940
    easeout_cubic 0.28 xoffset 0

transform galm_tip_buttons:
    alpha 0.0
    pause 0.28
    easeout_quad 0.12 alpha 1.0

screen galm_confirm_visual(message, yes_action, no_action):
    default _confirm_ready = False
    timer 0.4 action SetLocalVariable("_confirm_ready", True)
    add Solid("#000000") id "galm_confirm_backdrop" at galm_tip_backdrop
    fixed:
        at galm_tip_slide
        add "gui/confirm/miniwin_bg.png" pos (2, 391)
        fixed:
            pos (348, 403)
            xysize (489, 50)
            text galm_confirm_message(message):
                style "galm_menu_small_text"
                size 32
                color "#7d536f"
                outlines []
                xmaximum 489
                align (0.5, 0.5)
                text_align 0.5
    fixed:
        at galm_tip_buttons
        for _label, _x, _action in ((_("确认"), 565, yes_action), (_("取消"), 1023, no_action)):
            button:
                background "gui/confirm/miniwin_bo_normal.png"
                hover_background "gui/confirm/miniwin_bo_click.png"
                insensitive_background "gui/confirm/miniwin_bo_normal.png"
                pos (_x, 503)
                xysize (310, 74)
                padding (0, 0)
                sensitive _confirm_ready
                action _action
                hover_sound "audio/ui/hover.wav"
                activate_sound "audio/ui/click.wav"
                text _label style "galm_menu_text" align (0.5, 0.5) size 32
    key "game_menu" action no_action
    key "mouseup_3" action no_action
# 区块结束：galm_confirm_screens.rpy

# 区块开始：galm_file_screens.rpy
# 复刻原版：每页八个槽位、十页手动存档及一页快速存档。
screen galm_file_visual(mode="load", from_main_menu=False):
    if main_menu:
        use galm_main_backdrop
    use galm_menu_icon_band(0, 126)
    use galm_menu_icon_band(1007, 73)
    add "gui/files/sl_bg.png"
    add ("gui/files/sl_title_load.png" if mode == "load" else "gui/files/sl_title_save.png") pos (59, 23)
    on "show" action FilePage("1")
    $ _page = galm_current_file_page()

    for _slot in range(1, 9):
        $ _x = 98 + ((_slot - 1) % 4) * 450
        $ _y = 174 + ((_slot - 1) // 4) * 380
        $ _occupied = FileLoadable(_slot, page=_page)
        add "gui/files/sl_data_img_bg.png" pos (_x, _y)
        if _occupied:
            add FileScreenshot(_slot, page=_page) pos (_x, _y) xysize (384, 216)
        add "gui/files/sl_data_sub.png" pos (_x, _y + 235)
        if _occupied:
            $ _chapter = FileJson(_slot, "galm_chapter", empty="", missing="", page=_page) or __("序章")
            fixed:
                pos (_x + 112, _y + 235)
                xysize (263, 28)
                text _(_chapter) style "galm_menu_small_text" xmaximum 263 text_align 0.5 align (0.5, 0.5)
            fixed:
                pos (_x + 112, _y + 294)
                xysize (263, 28)
                text FileTime(_slot, format="%y.%m.%d %H:%M:%S", page=_page) style "galm_menu_small_text" align (0.5, 0.5)

        button style "galm_hitbox":
            pos (_x, _y)
            xysize (384, 216)
            action galm_file_slot_action(mode, _slot, _page)
            hover_sound "audio/ui/hover.wav"
            activate_sound "audio/ui/click.wav"

        if _occupied:
            if galm_file_newest(_slot, _page):
                add "gui/files/sl_data_sub_new.png" pos (_x - 48, _y - 16)
            imagebutton:
                idle "gui/quick_menu/dialog_menu_bo_hide_normal.png"
                hover "gui/quick_menu/dialog_menu_bo_hide_confirm.png"
                pos (_x + 318, _y - 34)
                xysize (80, 80)
                focus_mask True
                action FileDelete(_slot, page=_page)
                hover_sound "audio/ui/hover.wav"
                activate_sound "audio/ui/click.wav"

    imagebutton:
        idle "gui/files/sl_menu_quick_normal.png"
        hover "gui/files/sl_menu_quick_click.png"
        selected_idle "gui/files/sl_menu_quick_confirm.png"
        selected_hover "gui/files/sl_menu_quick_confirm.png"
        pos (65, 964)
        selected (_page == "quick")
        action FilePage("quick")
        hover_sound "audio/ui/hover.wav"
        activate_sound "audio/ui/click.wav"
    for _number in range(1, 11):
        imagebutton:
            idle ("gui/files/general_menu1_%d_normal.png" % _number)
            hover ("gui/files/general_menu1_%d_click.png" % _number)
            selected_idle ("gui/files/general_menu1_%d_confirm.png" % _number)
            selected_hover ("gui/files/general_menu1_%d_confirm.png" % _number)
            pos (160 + (_number - 1) * 95, 964)
            selected (_page == str(_number))
            action FilePage(_number)
            hover_sound "audio/ui/hover.wav"
            activate_sound "audio/ui/click.wav"
    key "mousedown_4" action Function(galm_file_page_step, -1)
    key "mousedown_5" action Function(galm_file_page_step, 1)
    use galm_back_button(from_main_menu)
    use galm_back_keys(from_main_menu)
# 区块结束：galm_file_screens.rpy

# 区块开始：galm_quick_load.rpy
# 使用原生存档数据的八槽快速读档悬停面板。
init -5 python:
    import time as _galm_ql_clock

    def galm_ql_entries():
        entries = [(renpy.slot_mtime("quick-%d" % slot), slot)
                   for slot in range(1, 9) if FileLoadable(slot, page="quick")]
        return [slot for stamp, slot in sorted(entries, key=lambda item: (-(item[0] or 0), item[1]))]

    def galm_ql_state():
        return {"visible": False, "inside": set(), "entries": [],
                "close_at": None, "fade_at": 0.0, "fade_from": 0.0, "fade_to": 0.0}

    def galm_ql_alpha(state):
        t = min(1.0, max(0.0, (_galm_ql_clock.monotonic() - state["fade_at"]) / 0.2))
        t = (1.0 - (1.0 - t) ** 2) if state["fade_to"] else t * t
        return state["fade_from"] + (state["fade_to"] - state["fade_from"]) * t

    def galm_ql_fade(state, target):
        state["fade_from"] = galm_ql_alpha(state)
        state["fade_to"] = target
        state["fade_at"] = _galm_ql_clock.monotonic()
        widget = renpy.get_widget("quick_menu", "galm_ql_panel")
        if widget is not None:
            renpy.redraw(widget, 0)

    def galm_ql_enter(state, region):
        state["inside"].add(region)
        state["close_at"] = None
        if region == "button":
            state["entries"] = galm_ql_entries()
            state["visible"] = True
        if state["visible"] and state["fade_to"] != 1.0:
            galm_ql_fade(state, 1.0)

    def galm_ql_leave(state, region):
        state["inside"].discard(region)
        if not state["inside"]:
            state["close_at"] = _galm_ql_clock.monotonic() + 0.1

    def galm_ql_tick(state):
        now = _galm_ql_clock.monotonic()
        if state["close_at"] is not None and now >= state["close_at"] and not state["inside"]:
            state["close_at"] = None
            galm_ql_fade(state, 0.0)
            renpy.restart_interaction()
        elif not state["fade_to"] and now - state["fade_at"] >= 0.2:
            state["visible"] = False
            renpy.restart_interaction()

    def galm_ql_panel_motion(state):
        def update(trans, st, at):
            trans.alpha = galm_ql_alpha(state)
            return 1.0 / 60.0 if _galm_ql_clock.monotonic() - state["fade_at"] < 0.2 else None
        return update


transform galm_ql_text_slide:
    xoffset 0
    on hover:
        easeout_quad 0.2 xoffset 40
    on idle:
        easeout_quad 0.1 xoffset 0

transform galm_ql_arrow_fade:
    alpha 0.0
    on hover:
        pause 0.07
        easeout_quad 0.2 alpha 1.0
    on idle:
        easeout_quad 0.1 alpha 0.0


screen galm_quick_load_panel(state):
    if state["visible"]:
        timer 0.025 repeat True action Function(galm_ql_tick, state, _update_screens=False)
        fixed:
            id "galm_ql_panel"
            at Transform(function=galm_ql_panel_motion(state))
            # 快速读档面板中心为 1565、776，底图按原尺寸 0.45 显示。
            add im.Scale("gui/files/load_panel_8slots_e083ab_dotmatrix_transparent.png", 477, 461) pos (1327, 546)
            for _index in range(8):
                $ _slot = state["entries"][_index] if _index < len(state["entries"]) else None
                $ _cy = 933.67728 - _index * 44.976
                button style "galm_hitbox":
                    id ("galm_ql_slot_%d" % _index)
                    pos (1416, absolute(_cy - 18.238))
                    xysize (296, 37)
                    selected False
                    sensitive bool(state["fade_to"])
                    action (FileLoad(_slot, page="quick", confirm=False) if _slot is not None else NullAction())
                    hovered Function(galm_ql_enter, state, "slot_%d" % _index)
                    unhovered Function(galm_ql_leave, state, "slot_%d" % _index)
                    hover_sound "audio/ui/hover.wav"
                    activate_sound ("audio/ui/click.wav" if _slot is not None else None)
                    fixed:
                        add "gui/settings/config_tab_bo_normal.png" pos (-1, 7) at galm_ql_arrow_fade
                        if _slot is not None:
                            text FileTime(_slot, format="%y.%m.%d %H:%M:%S", page="quick"):
                                style "galm_ql_time"
                                yalign 0.5
                                at galm_ql_text_slide
                        if _index == 0 and _slot is not None:
                            add Transform("gui/files/sl_data_sub_new.png", zoom=0.75) pos (237, -1)
        # 跨越空行、装饰和按钮间隙时保持面板打开。
        mousearea:
            pos (1376, 565)
            xysize (378, 415)
            hovered Function(galm_ql_enter, state, "panel")
            unhovered Function(galm_ql_leave, state, "panel")

style galm_ql_time is galm_menu_text:
    font gui.galm_menu_font
    size 24
    outlines [(1, "#9b709a", 0, 0)]
# 区块结束：galm_quick_load.rpy
