# 区块开始：galm_history_screens.rpy
# 历史页仅查看和重播语音，不绑定剧情跳转。

# 原版历史卡片为 1920×260，头像在椭圆遮罩内底部居中。
screen galm_history_card(_entry):
    fixed:
        xysize (1920, 260)
        $ _avatar, _avatar_scale, _avatar_x = galm_history_avatar(_entry)
        if _avatar:
            add galm_history_portrait_displayable(_avatar, _avatar_scale) pos (124, 5)
        $ _who = galm_history_who(_entry)
        if _entry.who:
            fixed:
                pos (370, 3)
                xysize (264, 75)
                add galm_history_name_bg(_who)
                # 女主保留像素头像预留位置；其余名牌文字在整块背景内居中。
                text __(_entry.who) id "galm_history_name" xpos (161 if _who in ("晓夜", "白纤语", "莫楚玲", "韩小澄") else 132) ypos 38 anchor (0.5, 0.5) size 34 color "#ffffff" outlines [(2, "#35183f", 0, 0)] substitute False
            hbox:
                pos (638, 5)
                spacing 0
                ysize 73
                if get_name_speak(_who):
                    text get_name_speak(_who) style "name_speak"
                if galm_history_voice_can_replay(_entry):
                    imagebutton:
                        idle DynamicDisplayable(galm_history_voice_icon_frame, _entry.galm_voice)
                        hover "gui/dialogue/general_menu2_bo_revoice_confirm.png"
                        yalign 0.5
                        focus_mask True
                        action Function(galm_history_voice_replay, _entry)
        text renpy.filter_text_tags(_entry.what, allow=gui.history_allow_tags):
            substitute False
            pos (437, 93)
            xsize 1361
            size 31
            color "#ffffff"
            outlines [(2, "#35183f", 0, 0)]
        add "gui/history/history_sub_line.png" pos (122, 249)

screen galm_history_visual():
    predict False
    default _history_entries = galm_history_entries()
    default _history_scroll = ui.adjustment(range=max(0, len(_history_entries) * 260 - 950), value=max(0, len(_history_entries) * 260 - 950), page=950)
    $ _history_window = galm_history_row_window(_history_scroll, len(_history_entries))
    use galm_system_borders
    add "gui/files/sl_bg.png"
    add "gui/history/history_bg.png"
    add "gui/history/history_fg.png"
    viewport:
        id "galm_history_viewport"
        pos (0, 65)
        xysize (1920, 950)
        yadjustment _history_scroll
        mousewheel False
        draggable True
        fixed:
            xysize (1920, max(950, len(_history_entries) * 260))
            for _row_index, _entry index _row_index in galm_history_visible_rows(_history_scroll, _history_entries):
                fixed:
                    id ("galm_history_row_%d" % _row_index)
                    pos (0, _row_index * 260)
                    xysize (1920, 260)
                    use galm_history_card(_entry)
            if not _history_entries:
                text _("尚无对话历史记录。") style "galm_menu_text" pos (505, 360)
    vbar id "galm_history_scrollbar" adjustment _history_scroll pos (1850, 120) xysize (20, 840) style "galm_history_scrollbar"
    key "mousedown_4" action Function(galm_history_wheel, _history_scroll, -1, len(_history_entries))
    key "mousedown_5" action Function(galm_history_wheel, _history_scroll, 1, len(_history_entries))
    timer 0.05 repeat True action Function(galm_history_refresh_visible, _history_scroll, len(_history_entries), _history_window, _update_screens=False)
    use galm_back_button()
    use galm_back_keys()

# 使用原版场景中已配置的竖条，不套用运行时备用条的 12 像素宽度。
style galm_history_scrollbar is galm_menu_vscrollbar:
    base_bar Solid("#ffeded80")
    thumb Solid("#ffffff", yminimum=72)
    unscrollable "insensitive"
# 区块结束：galm_history_screens.rpy
