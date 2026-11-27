init -20 python:
    renpy.music.register_channel("music", mixer="music", loop=True,
        stop_on_mute=False, synchro_start=False)
    renpy.music.register_channel("kogane_movie", mixer="movie", loop=False, movie=True,
        stop_on_mute=False, buffer_queue=False, synchro_start=False, framedrop=True)
    _kogane_channels = {"Bgm0": "kogane_bgm0", "Bgm1": "kogane_bgm1",
                        "Streamse0": "kogane_ambience", "Streamse1": "kogane_ambience1",
                        "Se0": "kogane_se0", "Se1": "kogane_se1"}
    for _index in range(7):
        _kogane_channels["Voice" + str(_index)] = "voice" if _index == 0 else "kogane_voice" + str(_index)
    for _slot, _channel in _kogane_channels.items():
        if _channel == "voice":
            continue
        _mixer = "music" if _slot.startswith("Bgm") else ("voice" if _slot.startswith("Voice") else "sfx")
        renpy.music.register_channel(_channel, mixer=_mixer, loop=False,
            stop_on_mute=_mixer != "music", synchro_start=False)

    def kg_play_audio(channel, path, *, volume=1.0, loop=False, fadein=0.0):
        renpy.music.set_pause(False, channel=channel)
        renpy.music.set_volume(volume, channel=channel)
        if channel == "voice":
            renpy.store.voice(path)
        else:
            # Reapplying a continuing music cue must not seek back to zero.
            # One-shot effects deliberately retain their retrigger behavior.
            renpy.music.play(path, channel=channel, loop=loop, fadein=fadein,
                if_changed=loop, synchro_start=False)

    def kg_voice_gain(volume=1.0):
        renpy.music.set_pause(False, channel="voice")
        renpy.music.set_volume(volume, channel="voice")

    def kogane_audio_poll(channels):
        if config.skipping or all(not renpy.music.is_playing(channel=c) for c in channels):
            return True

    def kg_wait_audio(channels, can_skip=False):
        if not config.skipping:
            if any(renpy.music.is_playing(channel=c) for c in channels):
                renpy.call_screen("kogane_audio_wait", channels=channels,
                    can_skip=can_skip)

    def kogane_audio_stop():
        for channel in _kogane_channels.values():
            renpy.music.set_pause(False, channel=channel)
            renpy.music.stop(channel=channel)
        renpy.music.stop(channel="kogane_movie")

screen kogane_audio_wait(channels, can_skip):
    modal True
    timer 0.05 repeat True action Function(kogane_audio_poll, channels, _update_screens=False)
    key "game_menu" action ShowMenu("kg_minimenu")
    if can_skip:
        key "dismiss" action Return()
