init offset = 1

screen kg_settings_heading(caption, y):
    fixed:
        pos (0, y)
        xysize (549, 70)
        add Solid("#30383d")
        text caption font kg_font() style "kg_text" color "#e5ebef" size 32 xalign 0.5 yalign 0.5

screen kg_setting_label(caption, y, info=None):
    fixed:
        pos (49, y)
        xysize (489, 60)
        add Frame(kg_image("outline"), 3, 3)
        text caption font kg_font() style "kg_text" size 28 color "#32373c" xalign 0.5 xoffset (-20 if info else 0) yalign 0.5 id ("kg_label_" + caption)
        if info:
            imagebutton:
                id "kg_tip_" + info
                pos (439, 13)
                idle Transform(kg_image("info"), xysize=(35, 35))
                hover Transform(kg_image("info"), xysize=(35, 35))
                action Show("kg_tip", topic=info)
                xysize (35, 35)
                alt "説明"

screen kg_setting_choice(caption, y, options, info=None):
    use kg_setting_label(caption, y, info)
    for index, (label, action) in enumerate(options):
        fixed:
            pos (588 + index * 590, y)
            xysize (539, 60)
            use kg_setting_control(label, action, identifier="kg_setting_" + caption + "_" + str(index))
    add Solid("#9fa6ab") pos (1140, y + 29) xysize (25, 3)

screen kg_setting_slider(caption, y, value, info=None):
    use kg_setting_label(caption, y, info)
    fixed:
        # Include the entire endpoint handles in the native hit rectangle.
        # Original background starts at x589; handles extend past its edges.
        pos (569, y)
        xysize (1172, 60)
        # Keep original LOW/HIGH artwork; draw opaque integer-pixel marks
        # instead of reusing the antialiased texture's thin bottom rows.
        add Transform(kg_image("slider"), crop=(0, 0, 1132, 30)) xpos 20
        add kg_rule(1115, 3) pos (27, 38)
        for tick in range(11):
            add kg_rule(3, 8, snap_x=True) pos (int(round(27 + tick * 111.5)) - 1, 32)
        bar value value style "kg_slider" id ("kg_slider_" + caption)

screen kg_setting_control(caption, command, identifier, three=False, chosen=None, reset=False):
    default kg_pressed = False
    $ selected = renpy.is_selected(command) if chosen is None else chosen
    $ outline = "three_outline" if three else "outline"
    $ fill = "reset" if reset else ("three_selected" if three else "selected")
    $ background = Frame(Transform(kg_image(outline), matrixcolor=ColorizeMatrix(KG_LIGHT, KG_LIGHT)), 3, 3) if kg_pressed else Frame(kg_image(fill if selected or reset else outline), 3, 3)
    $ foreground = KG_LIGHT if kg_pressed or selected or reset else "#32373c"
    button:
        id identifier
        sensitive renpy.is_sensitive(command)
        style "kg_button"
        xysize ((921, 75) if reset else ((342, 60) if three else (539, 60)))
        background background
        hover_background background
        selected_background background
        selected_hover_background background
        action SetLocalVariable("kg_pressed", True)
        text caption:
            font kg_control_font(caption)
            style "kg_text"
            xalign 0.5
            yalign 0.5
            size (30 if reset else 28)
            color foreground
            hover_color foreground
            selected_color foreground
            selected_hover_color foreground
    if kg_pressed:
        timer 0.18 action [SetLocalVariable("kg_pressed", False), command]

style kg_setting_button is kg_button:
    xysize (539, 60)
    background Frame("images/ui/outline.png", 3, 3)
    hover_background Frame("images/ui/outline.png", 3, 3)
    selected_background Frame("images/ui/selected.png", 3, 3)
    selected_hover_background Frame("images/ui/selected.png", 3, 3)

style kg_setting_button_text is kg_button_text:
    size 28
    hover_color "#505050"
    selected_hover_color "#e5ebef"
