init offset = 1

screen say(who, what):
    fixed:
        id "window"
        xysize (1920, 1080)
        add kg_image("message"):
            id "kg_dialogue_background"
            at Transform(function=_kg_partial(kg_scroll_part, "background", opacity=persistent.kg_opacity))
        if who:
            kg_shadow_text who:
                id "who"
                style "say_label"
                font kg_font("name")
                outlines []
                drop_shadow None
                size int(44 * kg_text_scale())
                pos (100, 725)
                at Transform(function=_kg_partial(kg_scroll_part, "name"))
        kg_shadow_text what:
            id "what"
            style kg_dialogue_layout(kg_text_scale())
            font kg_font()
            ruby_style kg_dialogue_ruby(kg_text_scale(), persistent.kg_font)
            size int(40 * kg_text_scale())
            pos (100, 800)
            xsize 1720
            slow_abortable persistent.kg_message_mode == "instant"
            at Transform(function=_kg_partial(kg_scroll_part, "text"))

define narrator = Character(None, ctc=None)
define name_only = Character(None, ctc=None)

screen kg_dialogue_indicator():
    zorder 94
    if _window and not _menu and not main_menu and kg_story_active is not None and not preferences.afm_enable and not config.skipping:
        add kg_image("indicator") id "kg_indicator" pos (1855, 1010) at kg_indicator_breathe

screen quick_menu():
    zorder 95
    showif quick_menu and not _menu and not main_menu and kg_story_active is not None:
        fixed:
            xysize (1920, 1080)
            at kg_shortcut_motion
            key "K_F2" action ShowMenu("save")
            key "K_F3" action ShowMenu("load")
            key "K_F4" action Preference("auto-forward", "toggle")
            key "K_TAB" action ShowMenu("kg_minimenu")
            if kg_story_context is not None and kg_story_context.kind == "say" and not renpy.get_screen("choice"):
                key ["kg_cancel", "K_ESCAPE"] action Function(kg_cancel_gameplay)
                key ["K_UP", "KP_UP"] action ShowMenu("history")
                key ["anyrepeat_K_DOWN", "anyrepeat_KP_DOWN"] action QueueEvent("dismiss")
                key ["K_LEFT", "KP_LEFT"] action VoiceReplay()
                key "anyrepeat_K_BACKSPACE" action Rollback()
            imagebutton:
                id "kg_hud_auto"
                pos (1515, 48)
                idle kg_image("hud_auto")
                hover Transform(kg_image("hud_auto"), matrixcolor=ColorizeMatrix("#50555a", "#50555a"))
                selected_idle Transform(kg_image("hud_auto"), matrixcolor=ColorizeMatrix("#a0a5aa", "#a0a5aa"))
                selected_hover Transform(kg_image("hud_auto"), matrixcolor=ColorizeMatrix("#50555a", "#50555a"))
                selected preferences.afm_enable
                action Preference("auto-forward", "toggle")
                alt "AUTO"
            imagebutton:
                id "kg_hud_history"
                pos (1640, 48)
                idle kg_image("hud_history")
                hover Transform(kg_image("hud_history"), matrixcolor=ColorizeMatrix("#50555a", "#50555a"))
                action ShowMenu("history")
                alt "BACKLOG"
            imagebutton:
                id "kg_hud_menu"
                pos (1792, 53)
                idle kg_image("hud_menu")
                hover Transform(kg_image("hud_menu"), matrixcolor=ColorizeMatrix("#50555a", "#50555a"))
                action ShowMenu("kg_minimenu")
                alt "MENU"

style window is empty
style namebox is empty
style say_label is default:
    font "fonts/ui/serif_jp_medium.otf"
    color "#ffffff"
    outlines []
    drop_shadow None
    language "japanese-normal"

style say_dialogue is say_label:
    size 40
    line_spacing 14
    line_leading 0
    ruby_line_leading 18
    layout "greedy"

