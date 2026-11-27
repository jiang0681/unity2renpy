init offset = 1

screen preferences(from_title=False, display_height=None):
    tag menu
    on ("hide", "replaced") action [Stop("kg_check_se"), Stop("kg_check_voice"), Function(kg_release_menu_resources)]
    default scroll = ui.adjustment()
    default kg_resolutions = kg_resolution_options(display_height)
    default kg_closing = False
    default kg_background_closing = False
    default kg_ready = not preferences.transitions
    if not kg_ready:
        timer kg_motion(0.5 if from_title else 1.0 / 3.0) action SetScreenVariable("kg_ready", True)
    key ["game_menu", "kg_cancel"] action kg_page_close()
    use kg_menu_background("SYSTEM", closing=kg_closing, animated=True, ready=kg_ready, background_closing=kg_background_closing, retract_contents=True)
    # Original level10 Frame@757 is a sibling of ScrollView@1143, never
    # inside its Viewport/Content@1140. Its edges stay fixed during pulls.
    showif not kg_background_closing:
        add kg_image("settings_frame") pos (0, 165) xysize (1790, 854) alpha (217.0 / 255.0) at kg_background_motion
    if kg_ready:
        showif not kg_closing:
            fixed:
                id "kg_page_contents"
                xysize (1920, 1080)
                at kg_contents_motion
                kg_viewport:
                    id "kg_settings"
                    pos (0, 165)
                    xysize (1790, 853)
                    yadjustment scroll
                    mousewheel True
                    draggable True
                    fixed:
                        xysize (1790, 3165)
                        use kg_settings_heading("SCREEN SETTINGS", 50)
                        use kg_setting_choice("ウィンドウモード", 170, (("WINDOW", Preference("display", "any window")), ("FULL SCREEN", Preference("display", "fullscreen"))))
                        use kg_setting_label("ウィンドウサイズ", 265)
                        for index, (resolution, caption) in enumerate(kg_resolutions):
                            fixed:
                                pos (588 + (index % 3) * 392, 265 + (index // 3) * 95)
                                xysize (342, 60)
                                use kg_setting_control(caption, [SetField(persistent, "kg_window_resolution", resolution), Preference("display", resolution / 1080.0 if resolution else "any window")], identifier="kg_resolution_" + str(index), three=True, chosen=kg_resolution_selected(resolution, kg_resolutions))
                        # Separators and the sixth empty resolution frame are
                        # decorative images, with no action/focus binding.
                        for x, y in ((944, 294), (1336, 294), (944, 389), (1336, 389)):
                            add Solid("#9fa6ab") pos (x, y) xysize (25, 3)
                        if len(kg_resolutions) < 6:
                            add Frame(kg_image("three_outline"), 3, 3) pos (1372, 360) xysize (342, 60) alpha 0.3
                        use kg_setting_choice("確認ウィンドウの表示", 455, (("ON", SetField(persistent, "kg_confirm", True)), ("OFF", SetField(persistent, "kg_confirm", False))), info="確認ウィンドウの表示")
                        use kg_setting_choice("テキスト表示中のメッセージ送り", 550, (("最後まで瞬間表示", SetField(persistent, "kg_message_mode", "instant")), ("ページ送り", SetField(persistent, "kg_message_mode", "page"))), info="テキスト表示中のメッセージ送り")
                        use kg_setting_choice("言語設定", 645, (("简体中文", KoganeLanguageAction("schinese")), ("日本語", KoganeLanguageAction(None))), info="言語設定")
                        use kg_setting_choice("フォント", 740, (("明朝", KoganeFontAction("mincho")), ("ゴシック", KoganeFontAction("gothic"))))
                        use kg_setting_slider("テキストサイズ", 835, FieldValue(persistent, "kg_text_size", range=10.0, step=1, force_step=True))
                        use kg_setting_slider("テキストウィンドウ表示速度", 930, FieldValue(persistent, "kg_window_speed", range=10.0, step=1, force_step=True))
                        use kg_setting_slider("テキスト表示速度", 1025, FieldValue(persistent, "kg_text_speed", range=10.0, step=1, force_step=True, action=Function(kg_apply_text_speed)))
                        use kg_setting_slider("テキスト表示後のウェイト", 1120, FieldValue(persistent, "kg_auto_wait", range=10.0, step=1, force_step=True, action=Function(kg_apply_auto_wait)), info="テキスト表示後のウェイト")
                        use kg_setting_slider("ボイス再生後のウェイト", 1215, FieldValue(persistent, "kg_voice_wait", range=10.0, step=1, force_step=True), info="ボイス再生後のウェイト")
                        use kg_setting_slider("テキストウィンドウ濃度変更", 1310, FieldValue(persistent, "kg_opacity", range=1.0, step=0.1, force_step=True), info="テキストウィンドウ濃度変更")
                        use kg_setting_choice("オートモード動作", 1405, (("モード解除", SetField(persistent, "kg_auto_continue", False)), ("モード継続", SetField(persistent, "kg_auto_continue", True))), info="オートモード動作")
                        use kg_setting_choice("カーソル自動消去", 1500, (("ON", SetField(persistent, "kg_cursor_hide", True)), ("OFF", SetField(persistent, "kg_cursor_hide", False))), info="カーソル自動消去")
                        use kg_setting_choice("カーソル自動移動", 1595, (("ON", SetField(persistent, "kg_cursor_move", True)), ("OFF", SetField(persistent, "kg_cursor_move", False))), info="カーソル自動移動")
                        use kg_setting_choice("スキップモード動作方式", 1690, (("すべて", Preference("skip", "all")), ("既読のみ", Preference("skip", "seen"))), info="スキップモード動作方式")
                        fixed:
                            pos (413, 1830)
                            xysize (921, 75)
                            use kg_setting_control("初期設定に戻す", Function(kg_confirm, "初期設定に戻しますか？", Function(kg_reset_settings, False)), identifier="kg_reset_screen", reset=True)
                        use kg_settings_heading("SOUND SETTINGS", 1980)
                        use kg_setting_slider("全体の音量", 2102, KoganeVolumeValue("main"))
                        use kg_setting_slider("BGMの音量", 2197, KoganeVolumeValue("music"))
                        use kg_setting_slider("効果音の音量", 2292, KoganeVolumeValue("sfx"))
                        use kg_setting_slider("ムービーの音量", 2387, KoganeVolumeValue("movie"))
                        use kg_setting_slider("ボイスの音量", 2482, KoganeVolumeValue("voice"))
                        fixed:
                            pos (413, 2617)
                            xysize (921, 75)
                            use kg_setting_control("初期設定に戻す", Function(kg_confirm, "初期設定に戻しますか？", Function(kg_reset_settings, True)), identifier="kg_reset_sound", reset=True)
                        use kg_settings_heading("ABOUT", 2785)
                        use kg_setting_choice("原作ゲームを購入", 2905, (("DMM", OpenURL("https://dlsoft.dmm.com/detail/sprite_ge6y3b71/")), ("animate games", OpenURL("https://www.animategames.jp/home/detail/44988"))))
                        use kg_setting_label("移植情報", 3000)
                        fixed:
                            pos (588, 3000)
                            xysize (539, 60)
                            use kg_setting_control("移植について", Show("kg_port_info"), identifier="kg_port_info_open")
                kg_vbar adjustment scroll style "kg_vscrollbar" pos (1840, 165) ysize 853
    if kg_ready:
        use kg_close_help("SYSTEM", animated=True, closing=kg_closing)
    if kg_closing:
        use kg_page_exit(kg_background_closing, retract_contents=True)

