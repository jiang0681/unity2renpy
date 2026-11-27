# Share desktop screens without replacing native touch/platform flags.
init 5 python:
    # SDL Android Back means cancel/menu, never narrative rollback.
    _kg_back_keys = ["K_AC_BACK"]
    _kg_back_rollback = ["K_AC_BACK"]
    if renpy.android:
        # The SDK phone/tablet emulator uses PageUp as its Back button.
        _kg_back_keys.append("K_PAGEUP")
        _kg_back_rollback.extend(("anyrepeat_K_PAGEUP", "anyrepeat_KP_PAGEUP"))
    config.keymap["rollback"] = [key for key in config.keymap["rollback"]
        if key not in _kg_back_rollback]
    config.keymap["game_menu"] = list(config.keymap["game_menu"])
    for _kg_back_key in _kg_back_keys:
        if _kg_back_key not in config.keymap["game_menu"]:
            config.keymap["game_menu"].append(_kg_back_key)

    # HELP follows the original controls, not the template Space/Tab keys.
    config.keymap["kg_cancel"] = ["K_SPACE"]
    config.keymap["dismiss"] = [key for key in config.keymap["dismiss"] if key != "K_SPACE"]
    config.keymap["toggle_skip"] = [key for key in config.keymap["toggle_skip"] if key != "K_TAB"]
    config.keymap["hide_windows"] = list(config.keymap["hide_windows"]) + ["K_SPACE", "K_ESCAPE"]
    renpy.clear_keymap_cache()

    config.game_menu_action = ShowMenu("kg_minimenu")
    config.always_shown_screens.append("kg_settings_shortcut")
    config.quit_action = Function(kg_confirm, "ゲームを終了しますか？", Quit(confirm=False))
