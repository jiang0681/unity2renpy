init offset = 1

screen history():
    tag menu
    # Its content changes with every say. Speculative ShowMenu prediction
    # would retain a second, hidden copy of the entire live history tree.
    predict False
    default scroll = ui.adjustment()
    default kg_entries = tuple(_history_list[-config.history_length:])
    default kg_closing = False
    default kg_jumping_exit = False
    key ["game_menu", "kg_cancel"] action (NullAction() if kg_jumping_exit else (SetScreenVariable("kg_closing", True) if preferences.transitions else Jump("kg_history_return")))
    on ("hide", "replaced") action [Stop("kg_preview"), Function(kg_release_menu_resources)]
    add Solid("#0006") at kg_backlog_background
    showif not kg_closing and not kg_jumping_exit:
        fixed:
            id "kg_page_contents"
            xysize (1920, 1080)
            at kg_backlog_motion
            kg_history_viewport:
                id "kg_history"
                pos (0, 0)
                xysize (1758, 1080)
                yadjustment scroll
                yinitial 1.0
                mousewheel True
                draggable True
                for index, entry in enumerate(kg_entries):
                    use kg_history_entry(index, entry, index == len(kg_entries) - 1)
            kg_vbar adjustment scroll style "kg_vscrollbar" pos (1840, 190) ysize 830
            use kg_close_help("BACKLOG", close_action=(SetScreenVariable("kg_closing", True) if preferences.transitions else Jump("kg_history_return")))
    if kg_closing and not kg_jumping_exit:
        timer max(0.01, kg_motion(1.0 / 6.0)) action Jump("kg_history_return")

style kg_history_ruby is ruby_style:
    size 14
    yoffset -30

style kg_history_text is kg_text:
    ruby_line_leading 18
    hover_color "#505050"

# Native hover changes only this button's background. Controls are siblings,
# so the row never takes focus away from voice/register/jump buttons.
screen kg_history_entry(index, entry, latest=False):
    $ voice_file = kg_history_voice(entry)
    $ target = getattr(entry, "rollback_identifier", None)
    fixed:
        fit_first True
        button:
            id "kg_history_row_" + str(index)
            style "kg_history_row"
            action NullAction()
            hbox:
                fixed:
                    xysize (430, 150)
                    if entry.who:
                        text kg_history_name(entry):
                            font kg_font("history_name")
                            style "kg_text"
                            pos (170, 2)
                            size 34
                            xsize 220
                            color "#505050"
                            hover_color "#505050"
                            substitute False
                text kg_history_text(entry):
                    style "kg_history_text"
                    font kg_font()
                    xsize 1240
                    size 28
                    line_spacing 16
                    ruby_style style.kg_history_ruby
                    substitute False
        fixed:
            xysize (430, 210)
            imagebutton:
                id "kg_history_voice_" + str(index)
                xpos (108 if latest else 148)
                ypos (135 if entry.who else 103)
                anchor (0.5, 0.5)
                idle kg_image("play_voice")
                hover Transform(kg_image("play_voice"), alpha=0.5)
                action (Play("kg_preview", voice_file) if voice_file else NullAction())
                sensitive bool(voice_file)
                insensitive Transform(kg_image("play_voice"), alpha=0.2)
                alt "ボイス再生"
            if latest:
                imagebutton:
                    id "kg_history_register_" + str(index)
                    pos (215, 135 if entry.who else 103)
                    anchor (0.5, 0.5)
                    idle kg_image("register")
                    hover Transform(kg_image("register"), alpha=0.5)
                    insensitive Transform(kg_image("register"), alpha=0.2)
                    sensitive bool(voice_file)
                    action Function(kg_register_voice, entry)
                    alt "ボイス登録"
            imagebutton:
                id "kg_history_back_" + str(index)
                xpos (322 if latest else 280)
                ypos (135 if entry.who else 103)
                anchor (0.5, 0.5)
                idle kg_image("back")
                hover Transform(kg_image("back"), alpha=0.5)
                insensitive Transform(kg_image("back"), alpha=0.2)
                action Function(kg_confirm, "クイックジャンプしますか？", KoganeHistoryJump(target))
                sensitive not latest and target is not None and RollbackToIdentifier(target).get_sensitive()
                alt "この場面へ戻る"

screen kg_history_jump_blackout(pending):
    modal True
    zorder 250
    key ["game_menu", "kg_cancel", "dismiss", "rollback"] action NullAction()
    add Solid("#000") at kg_confirm_blackout_motion(KG_LOAD_FADE_OUT)
    timer kg_motion(KG_LOAD_FADE_OUT) action Function(kg_confirm_dispatch, "kg_history_jump_blackout", pending, True)

style kg_history_row is empty:
    xsize 1758
    yminimum 210
    padding (0, 30)
    background Solid("#e5ebefbb")
    hover_background Solid("#bec3c8bb")
