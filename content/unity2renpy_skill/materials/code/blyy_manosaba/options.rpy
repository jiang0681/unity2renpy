define config.name = "魔法少女的魔女审判"
define config.version = "2.0.2b-port.0.40"
define config.window_icon = 'assets/port-branding/window_icon.png'
define config.save_directory = "WitchTrials-RenPy-20261018"
define config.window_title = "魔法少女的魔女审判 · Ren'Py 移植测试版"
define config.screen_width = 2560
define config.screen_height = 1440
define config.history_length = 1000
define config.rollback_length = 300
define config.has_sound = True
define config.has_music = True
define config.has_voice = True
define config.default_text_cps = 35
define config.default_afm_time = 15.
define config.default_music_volume = 0.7
define config.default_sfx_volume = 0.8
define config.default_voice_volume = 1.0
define config.autosave_on_choice = True
define config.autosave_on_quit = True
define config.autosave_slots = 12
define config.quicksave_slots = 12
define config.thumbnail_width = 480
define config.thumbnail_height = 270
define config.window = "auto"
define config.developer = True
define config.transparent_tile = False

default vm = None
default port_event = None
default port_current_author = ""
default port_current_text = ""
default port_ui_hidden = False
default port_menu_open = False
default port_overlay_ready_at = 0.
default port_view_mode = "Default"
default persistent.port_globals = {}
default persistent.port_gallery = {}
default persistent.port_read = {}
default persistent.port_hint = True
default persistent.port_unlimited_mistakes = True
default persistent.port_debate_skip_mode = 'hold'
default port_debate_fast = False
default port_debate_held = False
default port_debate_playback = None
default port_debate_session_script = None
default port_debate_voice_rate = 1.
default persistent.port_frame_rate = 60
default persistent.port_resolution = (1280, 720)
default persistent.port_language = "zh-Hans"

init -100 python:
    import os
    import json
    import math
    import re
    import functools
    import sys
    sys.dont_write_bytecode = True
    if renpy.config.gamedir not in sys.path:
        sys.path.insert(0, renpy.config.gamedir)
    import port_vm
    from port_vm import VM, plain, audio_path
    PORT_FONT = "assets/general-fonts-sourcehanserifsc_assets_all/SourceHanSerifSC.otf"
    PORT_UI_FONT = 'assets/port-fonts/NotoSansCJKsc-Medium.otf'
    PORT_NAME_FONT = 'assets/port-fonts/NotoSerifCJKsc-Regular.otf'
    PORT_DB = {}
    for _port_data in ("scripts", "images", "sprites", "backgrounds", "characters", "actor_meta", "audio", "audio_durations", "movies", "managed", "master", "defaults", "ui", "materials", "managed_locales", "localizations", "presentation"):
        with renpy.file("data/" + _port_data + ".json") as _port_file:
            PORT_DB[_port_data] = json.load(_port_file)
    with renpy.file('data/restored_presentation.json') as _port_file:
        PORT_PRESENTATION=json.load(_port_file)
    with renpy.file('data/debate_audio.json') as _port_file:
        PORT_DEBATE_AUDIO=json.load(_port_file)
    PORT_IMAGE_META = {entry["file"]: entry for entry in PORT_DB["images"].values()}
    PORT_DB["audio_aliases"] = {}
    for _port_name, _port_path in PORT_DB["audio"].items():
        if not _port_name.endswith("_Intro"):
            PORT_DB["audio_aliases"][port_vm.normalize_audio(_port_name)] = _port_path

    PORT_LEGACY_AUDIO = {path[:-4] + ".wav": path for path in PORT_DB["audio"].values() if path.endswith(".ogg")}
    def port_audio_filename(filename):
        filename=PORT_LEGACY_AUDIO.get(filename, filename)
        if store.port_debate_fast and vm and vm.debate and not vm.trial_paused and not store._menu:
            return PORT_DEBATE_AUDIO['voices'].get(filename,filename)
        return filename
    def port_legacy_audio_loadable(filename):
        target = PORT_LEGACY_AUDIO.get(filename)
        return bool(target and renpy.loadable(target))
    config.audio_filename_callback = port_audio_filename
    config.loadable_callback = port_legacy_audio_loadable
    port_vm.install(PORT_DB)
    config.main_menu_music = audio_path("Bgm_36_1")
    config.keymap["game_menu"] = ["K_ESCAPE", "mouseup_3"]
    config.keymap["hide_windows"] = ["K_h", "K_SPACE"]
    config.keymap["rollback"] = ["K_PAGEUP", "repeat_K_PAGEUP"]
    config.keymap["rollforward"] = ["K_PAGEDOWN", "repeat_K_PAGEDOWN"]
    config.keymap["toggle_afm"] = ["K_a"]
    config.keymap["self_voicing"] = []
    config.keymap["clipboard_voicing"] = []
    renpy.music.register_channel("port_ambient", mixer="music", loop=True)
    renpy.music.register_channel("port_ui", mixer="sfx", loop=False)
    renpy.music.register_channel("port_loop_sfx", mixer="sfx", loop=True)
    config.overlay_screens.append("port_overlay")
    _port_locale = persistent.port_language or "zh-Hans"
    PORT_DB["managed"] = PORT_DB["managed_locales"].get(_port_locale,PORT_DB["managed"])
    port_vm.DB["managed"] = PORT_DB["managed"]
    port_vm.DB["_language"] = _port_locale

style port_ruby is default:
    size 24
    yoffset -48
    color None
    outlines []

style port_small_ruby is port_ruby:
    size 18
    yoffset -36

style port_debate_ruby is port_ruby:
    size 48
    yoffset -96

style default:
    font PORT_FONT
    size 40
    color "#ffffff"
    language "unicode"
    ruby_style style.port_ruby
    ruby_line_leading 24

style port_say_text is default:


    ruby_line_leading 0

style port_simple_text is port_say_text:
    ruby_style style.port_ruby
    ruby_line_leading 0

style port_debate_text is default:
    ruby_style style.port_debate_ruby
    ruby_line_leading 48



style hyperlink_text:
    color "#ff92b4"
    idle_color "#ff92b4"
    hover_color "#ff92b4"
    underline False

style button:
    padding (0, 0)
    background None
    hover_background None
    insensitive_background None

style button_text:
    font PORT_FONT
    color "#f6e9dd"
    hover_color "#fb89a2"
    insensitive_color "#73686a"
    selected_color "#fb89a2"
    size 40

style port_text is default:
    outlines [(1, "#120e19c0", 0, 1)]

style bar:
    xsize 800
    ysize 32
    left_bar Solid("#eb8fa1")
    right_bar Solid("#38303c")
    thumb Solid("#fff1ed", xsize=20, ysize=44)
    thumb_offset 10

style port_slider is bar:
    xsize 800
    ysize 32
    left_bar Frame(PORT_DB["sprites"]["SliderFiller_Default"],0,0)
    right_bar Frame(PORT_DB["sprites"]["SliderBase"],0,0)


    thumb Composite((46,32),(0,-7),Transform(PORT_DB['sprites']['Handle_Default'],xysize=(46,46)))
    hover_thumb Composite((46,32),(0,-7),Transform(PORT_DB['sprites']['Handle_Highlighted'],xysize=(46,46)))
    thumb_offset 23
    thumb_shadow None
    bar_resizing True

style vscrollbar:
    xsize 18
    unscrollable "hide"
    base_bar Solid("#3a2e3d")
    thumb Solid("#d69bad")

style port_music_slider is bar:
    ysize 64
    left_bar Solid('#bba3b1',ysize=8)
    right_bar Solid('#443943',ysize=8)
    thumb Transform(PORT_DB['sprites']['Handle_Default'],xysize=(46,46))
    hover_thumb Transform(PORT_DB['sprites']['Handle_Highlighted'],xysize=(46,46))
    thumb_offset 0
    thumb_align .5
    thumb_shadow None
    bar_resizing True

style port_music_scrollbar is vscrollbar:
    xsize 24
    base_bar Solid('#443943',xsize=6)
    thumb Solid('#bba3b1',xsize=14)
    bar_resizing True
    thumb_align .5
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
