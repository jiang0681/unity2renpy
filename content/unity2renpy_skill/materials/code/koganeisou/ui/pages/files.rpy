init offset = 1

screen save(from_title=False):
    tag menu
    on ("hide", "replaced") action Function(kg_release_menu_resources)
    default kg_closing = False
    default kg_background_closing = False
    default kg_ready = not preferences.transitions
    if not kg_ready:
        timer kg_motion(0.5 if from_title else 1.0 / 3.0) action SetScreenVariable("kg_ready", True)
    key ["game_menu", "kg_cancel"] action kg_page_close()
    use kg_file_list("SAVE", saving=True, closing=kg_closing, ready=kg_ready, background_closing=kg_background_closing)
    if kg_closing:
        use kg_page_exit(kg_background_closing)

screen load(from_title=False):
    tag menu
    on ("hide", "replaced") action Function(kg_release_menu_resources)
    default kg_closing = False
    default kg_loading_exit = False
    default kg_background_closing = False
    default kg_ready = not preferences.transitions
    if not kg_ready:
        timer kg_motion(0.5 if from_title else 1.0 / 3.0) action SetScreenVariable("kg_ready", True)
    key ["game_menu", "kg_cancel"] action kg_page_close()
    use kg_file_list("LOAD", closing=kg_closing or kg_loading_exit, ready=kg_ready, background_closing=kg_background_closing)
    if kg_closing:
        use kg_page_exit(kg_background_closing)

screen kg_file_list(title, saving=False, voices=False, closing=False, ready=True, background_closing=False):
    default scroll = ui.adjustment()
    # On the title screen, keep the backdrop for the dissolve back to the title.
    # In-game, fade it with the contents to reveal the scene. FileLoad alone
    # uses the black after-load transition.
    use kg_menu_background(title, closing=closing, animated=True, ready=ready,
                           background_closing=background_closing, retract_contents=main_menu)
    if ready:
        use kg_close_help(title, help=not voices, animated=True, closing=closing)
    if ready:
        showif not closing:
            fixed:
                id "kg_page_contents"
                xysize (1920, 1080)
                at kg_contents_motion(retract=False)
                kg_viewport:
                    id "kg_slots"
                    pos (52, 170)
                    xysize (1728, 848)
                    yadjustment scroll
                    mousewheel True
                    draggable True
                    vbox:
                        spacing 68
                        for row in range(10):
                            hbox:
                                spacing 53
                                for col in range(3):
                                    $ number = row * 3 + col + 1
                                    use kg_file_card(number, saving, voices)
                kg_vbar adjustment scroll thumb_limit 0.1 style "kg_vscrollbar" pos (1840, 155) ysize 865

screen kg_file_card(number, saving=False, voices=False):
    $ filled = number <= len(persistent.kg_voices) if voices else FileLoadable(number, page="1")
    $ item = persistent.kg_voices[number - 1] if voices and filled else None
    $ card = "card" if filled else "card_empty"
    fixed:
        xysize (539, 390)
        button:
            id ("kg_voice_slot_" if voices else "kg_slot_") + str(number)
            style "kg_button"
            xysize (539, 390)
            background Transform(kg_image(card), xysize=(539, 390))
            hover_background Transform(kg_image(card + "_hover"), xysize=(539, 390))
            if voices:
                action (Play("kg_preview", item["voice"]) if item else NullAction())
            elif saving:
                action Function(kg_confirm, "上書きしますか？" if filled else "セーブしますか？", Function(kg_save, number))
            else:
                action (Function(kg_request_load, number) if filled else NullAction())
            fixed:
                xysize (539, 390)
                if filled and not voices:
                    add FileScreenshot(number, page="1") pos (78, 64) xysize (384, 216)
                    kg_preview_text kg_file_text(number):
                        id "kg_slot_preview_" + str(number)
                        substitute False
                        style "kg_text"
                        size 22
                        pos (34, 302)
                        xysize (472, 76)
                        line_spacing 2
                        layout "greedy"
                elif voices and item:
                    add FileScreenshot(item["thumbnail_slot"], page="voice") pos (78, 64) xysize (384, 216)
                    kg_preview_text kg_voice_text(item):
                        id "kg_voice_preview_" + str(number)
                        style "kg_text"
                        pos (34, 302)
                        xysize (472, 76)
                        size 22
                        line_spacing 2
                        layout "greedy"
                        substitute False
                else:
                    text "EMPTY" style "kg_text" color "#ffffff" hover_color "#000000" kerning 6 size 28 xalign 0.5 xoffset 8 ypos 196
                if voices:
                    text "VOICE SLOT  [number:02d]" style "kg_slot_header" xalign 0.5 ypos 8
                elif filled:
                    $ date = FileTime(number, format="%Y/%m/%d %H:%M", page="1")
                    $ chapter = FileJson(number, "kg_chapter", page="1", missing="第一章")
                    text "[date] / [chapter]" style "kg_slot_header" font kg_slot_header_font() pos (26, 8)
                else:
                    text "SAVE SLOT  [number:02d]" style "kg_slot_header" xalign 0.5 ypos 8
        if filled:
            imagebutton:
                id ("kg_voice_delete_" if voices else "kg_delete_") + str(number)
                pos (487, 0)
                idle kg_image("delete")
                hover Transform(kg_image("delete"), matrixcolor=BrightnessMatrix(-0.15))
                action Function(kg_confirm, "削除しますか？", Function(kg_delete_voice, number - 1) if voices else FileDelete(number, confirm=False, page="1"), force=True)
                alt "削除"

style kg_slot_header is kg_text:
    font KG_HEADER_FONT
    size 22
    kerning 1
    color "#ffffff"
    hover_color "#ffffff"
    selected_color "#ffffff"
    selected_hover_color "#ffffff"

screen kg_voice_collection(from_title=False):
    tag menu
    default kg_closing = False
    default kg_background_closing = False
    default kg_ready = not preferences.transitions
    if not kg_ready:
        timer kg_motion(0.5 if from_title else 1.0 / 3.0) action SetScreenVariable("kg_ready", True)
    key ["game_menu", "kg_cancel"] action kg_page_close()
    on ("hide", "replaced") action [Stop("kg_preview"), Function(kg_release_menu_resources)]
    use kg_file_list("VOICE COLLECTION", voices=True, closing=kg_closing, ready=kg_ready, background_closing=kg_background_closing)
    if kg_closing:
        use kg_page_exit(kg_background_closing)
