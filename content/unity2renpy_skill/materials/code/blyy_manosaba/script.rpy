define _game_menu_screen = "port_pause"
define port_speaker = Character("port_current_author", dynamic=True)
default port_last_say_event = None

label main_menu:
    call screen main_menu
    jump main_menu

label start:
    hide screen main_menu
    $ config.skipping = None
    $ port_stop_story_audio()
    $ vm = VM(persistent_vars=persistent.port_globals or {}, read=persistent.port_read, unlocked=persistent.port_gallery)
    $ port_set_language(persistent.port_language or "zh-Hans")
    $ port_ui_hidden = False
    $ port_menu_open = False
    $ port_current_author = ""
    $ port_current_text = ""
    $ port_last_say_event = None
    $ port_debate_fast = False
    $ port_debate_held = False
    $ port_debate_playback = None
    $ port_debate_session_script = None
    $ renpy.hide_screen('port_debate_hold')
    $ renpy.checkpoint(hard=True)
    scene expression Solid("#000")
    jump port_loop

label port_loop:
    while True:
        $ vm.unlimited_mistakes = persistent.port_unlimited_mistakes
        $ port_debate_reset_idle()
        $ port_event = vm.next_event(now=port_now())
        $ port_sync_trial_pause()
        if port_loading_active and (port_event['type'] in ('say','choice','map','evidence','movie','load','book','title','quit','stopped','retry') or (port_event['type']=='pause' and port_event['duration'] is None)):
            $ port_loading_end()
        if port_event["type"] == "say":
            $ renpy.hide_screen('port_printer_exit')
            if not port_event.get('debate'):
                $ port_debate_fast = False
                $ port_debate_held = False
                $ port_debate_playback = None
            $ port_last_say_event = port_event
            $ renpy.hide_screen('port_debate_hold')
            $ port_current_author = PORT_DB["managed"]["CharacterNames"].get(port_event["author"],port_event["author"])
            $ port_current_text = port_event["text"]
            $ port_event["seen"] = bool(port_event.get("seen") or persistent.port_read.get(port_event.get("text_id")))
            $ port_sync_persistent(full=False)
            $ save_name = port_chapter_title(vm.script) + (" · " + port_current_author if port_current_author else "")
            $ port_apply_input()
            $ renpy.checkpoint(hard=True)
            if not config.allow_skipping:
                $ config.skipping = None
            $ port_play_line_voice(port_event)
            if port_event.get("debate"):
                $ port_debate_begin_line()
                $ renpy.say(port_speaker if port_current_author else None,port_current_text+"{w=86400}{nw}")
            elif not port_event.get("wait",True):
                $ renpy.say(port_speaker if port_current_author else None,port_current_text,interact=False)
            elif port_current_author:
                port_speaker "[port_current_text]"
            else:
                "[port_current_text]"
            if port_event.get('hold') and vm.debate and not vm.trial_paused:



                show screen port_debate_hold(port_event,port_current_text)
                while True:
                    $ renpy.pause(hard=True)
            label port_line_finished:
                $ port_apply_input()
        elif port_event["type"] == "actor":
            $ port_render_actor(port_event["id"],duration=port_event.get("duration",0),old=port_event.get("old"),arguments=port_event.get('a'))
            $ port_actor_transition(port_event)
        elif port_event["type"] == "scene":
            $ port_render_all(port_event.get("duration",0),old=port_event.get('old'))
            if port_event.get('wait') and port_event.get('duration',0) and not config.skipping:
                $ renpy.pause(port_event['duration'],hard=True)
        elif port_event["type"] == "audio":
            $ port_audio(port_event)
        elif port_event["type"] == "pause":
            if not config.skipping or port_event['duration'] is None:
                $ renpy.pause(port_event["duration"],hard=port_event.get("hard",False))
        elif port_event["type"] == "choice":
            $ port_stop_at_choice()
            $ renpy.checkpoint(hard=True)
            call screen port_choices()
            $ vm.choose(_return,now=port_now())
        elif port_event["type"] == "map":
            $ port_stop_at_choice()
            $ renpy.checkpoint(hard=True)
            label port_map_wait:
                call screen port_map(port_event["a"])
            if _return is None:
                jump port_map_wait
            $ vm.choose_map(port_event["a"], _return)
        elif port_event["type"] == "evidence":
            $ port_stop_at_choice()
            $ renpy.checkpoint(hard=True)
            call screen port_evidence(port_event["a"])
            $ vm.variables["chosenEvidenceId"] = _return
            $ vm.variables["isEvidenceCorrect"] = (not port_event["a"].get("CorrectEvidenceId") or _return == port_event["a"].get("CorrectEvidenceId"))
        elif port_event["type"] == "movie":
            if port_event.get("path"):
                call screen port_story_movie(port_event['path'])
            else:
                $ renpy.log("Missing movie: "+port_event["name"])
        elif port_event["type"] == "toast":
            $ renpy.notify(port_event["text"])
        elif port_event["type"] == "autosave":
            $ port_sync_persistent()
            $ vm.autosave_pending = True
        elif port_event["type"] == "clear_history":
            $ _history_list = []
        elif port_event["type"] == "load":
            call screen load()
            $ vm.cancel_load()
        elif port_event["type"] == "book":
            call screen witchbook()
        elif port_event["type"] == "title":
            $ port_sync_persistent()
            $ port_return_title(port_event.get("a",{}))
            $ renpy.full_restart()
        elif port_event["type"] == "quit":
            $ renpy.quit()
        elif port_event["type"] == "stopped":
            if vm.ui.get("ExecutionUI"):
                call screen port_execution()
            else:
                $ renpy.pause(hard=True)
        elif port_event["type"] == "camera":
            $ port_camera(port_event)
        elif port_event["type"] in ["emote","animate","blur","perspective","spawn","despawn","mattes","objection","maskability","stage"]:
            $ port_effect(port_event)
        elif port_event["type"] == "damage":
            with hpunch
        elif port_event["type"] == "credits" and port_event["show"]:
            $ port_credits_start(port_event['a'].get('ActNumber',1))
        elif port_event["type"] == "ui":
            $ port_ui_event(port_event)
        elif port_event["type"] == "printer":
            $ port_printer_event(port_event)
        elif port_event["type"] == "input":
            if port_event.get('op')=='Skip' and not port_event.get('a',{}).get('Enable'):
                $ config.skipping=None
            $ port_apply_input()
        elif port_event["type"] == "reset":
            $ port_reset_event(port_event)
            $ port_loading_begin()
            $ renpy.pause(0)
        elif port_event["type"] == "retry":
            $ port_restore_choice()
        elif port_event["type"] == "credits":
            $ renpy.hide_screen("port_credits")
        elif port_event["type"] == "utility":
            $ renpy.restart_interaction()

label after_load:
    if os.environ.get("WITCH_PORT_VERIFY_SAVE"):
        $ port_verify_value = vm.variables.get("port_roundtrip") if vm else None
        $ port_verify_ok = bool(vm and port_verify_value==271828 and vm.pc==42 and len(vm.stack)==1 and vm.book.get("Profile/Ema")==2 and vm.actors.get("Ema",{}).get("x")==30)
        $ port_verify_ok = port_verify_ok and vm.variables.get('chosenAreaFlag')==5 and ('F2_1','2F') in port_map_floors() and abs(port_pose.sample(vm.actors['Ema'],None,100.5)['x']-20.)<.001
        $ open(os.path.join(config.basedir,"evidence","save_roundtrip_result.json"),"w",encoding="utf-8").write(json.dumps({"passed":port_verify_ok,"restored_variable":port_verify_value,"script":vm.script if vm else None,"pc":vm.pc if vm else None,"call_stack":list(vm.stack) if vm else [],"book":dict(vm.book) if vm else {},"actors":list(vm.actors) if vm else [],"visit_flags":vm.variables.get('chosenAreaFlag'),"motion_sample":port_pose.sample(vm.actors['Ema'],None,100.5)['x']}))
        $ renpy.quit()
    if vm:
        $ port_loading_end()
        $ port_after_load()
        $ port_render_all()
    return

screen port_credits(act=1):
    modal True
    add Solid("#090713")
    viewport:
        xalign .5 ypos 80 xsize 1800 ysize 1250
        mousewheel True
        scrollbars "vertical"
        has vbox
        spacing 30
        for key,text in PORT_DB["managed"]["CustomUI"].items():
            if key.startswith("Credits.Act"+str(act)+".") and text:
                text plain(text) xalign .5 size 40 substitute False
    textbutton "继续" xpos 2190 ypos 1320 action Return()
return
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
