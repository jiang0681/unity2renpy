# Native labels, Characters, show/hide and small reusable effect functions.
# Metadata/scene recipes participate in saves; no VM state or programs exist.
define _greedy_rollback = False

init python:
    def kg_begin(chapter, position):
        store.kg_story_context = StoryContext((chapter, position))
        store.kg_group_started = renpy.get_game_runtime()
        store.kogane_group_wait = 0.0
        store.kogane_stage_save_clock = KoganeStageSaveClock((chapter, position))
        # Preserve the calibrated group's clock/release boundary even when a
        # line only changes audio/text. Active tracks retain their start times.
        store.kogane_scene_state = kogane_scene.release_finished(
            kogane_scene_state, kg_group_started)._replace(epoch=kg_group_started)
        kogane_show_stage(kogane_scene_state)

    def kg_end():
        if config.skipping:
            store.kogane_scene_state = kogane_scene.settle(kogane_scene_state, renpy.get_game_runtime())
            kogane_show_stage(kogane_scene_state)
        else:
            remaining = kg_group_started + kogane_group_wait - renpy.get_game_runtime()
            if remaining > 0:
                # A visual command must reach its endpoint before the next
                # group (notably a white chapter movie) takes ownership.
                renpy.pause(remaining, hard=True)
            scene = kogane_scene.finish_group(kogane_scene_state, renpy.get_game_runtime())
            if scene is not kogane_scene_state:
                store.kogane_scene_state = scene
                kogane_show_stage(scene)

    def kg_clear_sprites(*keep):
        slots = tuple(s if s.key in keep else kogane_scene.Slot(s.key) for s in kogane_scene_state.slots)
        store.kogane_scene_state = kogane_scene_state._replace(slots=slots, epoch=kg_group_started)
        kogane_show_stage(kogane_scene_state)
        if "Message" not in keep:
            renpy.store._window_hide(None)

    def kg_capture():
        snapshot = tuple(kogane_scene.freeze(s, kg_group_started) for s in kogane_scene_state.slots if s.visible)
        store.kogane_scene_state = kogane_scene_state._replace(capture=snapshot,
            capture_start=kg_group_started, capture_duration=-1, epoch=kg_group_started)
        kogane_show_stage(kogane_scene_state)

    def kg_crossfade(seconds):
        store.kogane_scene_state = kogane_scene_state._replace(capture_start=kg_group_started,
            capture_duration=seconds, epoch=kg_group_started)
        store.kogane_group_wait = max(kogane_group_wait, seconds)
        kogane_show_stage(kogane_scene_state)

    def kg_filter(seconds=0.0, *, bloom=0.0, threshold=0.0, scatter=0.0, dof=0.0, asynchronous=False):
        origin = kogane_scene.sample_filter_settings(kogane_scene_state, kg_group_started)
        target = (bloom, dof, threshold, scatter)
        values = (("bloom", dict(intensity=bloom, threshold=threshold, scatter=scatter)),
                  ("dof", dict(intensity=dof)))
        track = (kg_group_started, seconds, origin, target) if seconds > 0 else ()
        store.kogane_scene_state = kogane_scene_state._replace(filter_values=values,
            filter_track=track, epoch=kg_group_started)
        if not asynchronous:
            store.kogane_group_wait = max(kogane_group_wait, seconds)
        kogane_show_stage(kogane_scene_state)

    def kg_release_scene(*keep, keep_filter=False, keep_transition=False):
        keys = {key.casefold() for key in keep}
        scene = kogane_scene_state._replace(slots=tuple(s for s in kogane_scene_state.slots if s.key.casefold() in keys))
        if not keep_filter:
            scene = scene._replace(filter_values=())
        if not keep_transition:
            scene = scene._replace(capture=())
        store.kogane_scene_state = scene
        kogane_show_stage(scene)

    def kg_finish_story():
        renpy.hide_screen("kogane_movie")
        kogane_audio_stop()
        kogane_clear_stage()
        store.mouse_visible = True
        store.kg_story_active = False
        store.kg_story_context = None
        store.kogane_stage_save_clock = None

    def kg_play_movie(path, skip=0, *, cover_image, end_image=None):
        # A completed viewing is persistent, independent of rollback and the
        # active language. Ctrl becomes inert until the movie has left.
        can_skip = skip != 0 and bool(persistent.kg_watched_movies.get(path))
        previous_skipping = store._skipping
        store._skipping = False
        config.skipping = None
        result = None
        try:
            # Original VideoClipAsset.Play stops TitleScene's BGM. Static CG
            # browsing keeps it; a video must not overlap its own soundtrack.
            if renpy.music.get_playing(channel="music") in (KG_TITLE_MUSIC, "audio/ui/title_cleared.opus"):
                renpy.music.stop(channel="music", fadeout=0)
            # The native call supplies its direct shared cover path. There is
            # no runtime resource table or silently missing-cover fallback.
            cover = Image(cover_image)
            movie = Movie(channel="kogane_movie", size=(1920, 1080),
                start_image=cover, keep_last_frame=True)
            # The video is opaque; stop spending frames on the covered stage's
            # Bloom and animated sprites. Keep the immutable story recipe.
            kogane_show_stage(kogane_displayed_scene(), frozen=True)
            # Playback belongs to this function, not Movie.show callbacks.
            # Rebuilding a screen on input must never restart the decoder.
            renpy.music.play(path, channel="kogane_movie", loop=False,
                synchro_start=False, fadeout=0)
            renpy.show_screen("kogane_movie", movie=movie, cover=cover)
            result = renpy.call_screen("kogane_movie_wait", can_skip=can_skip)
            if result == "completed":
                persistent.kg_watched_movies[path] = True
                renpy.mark_label_seen("kogane:movie:" + path)
                kg_defer_persistent_save()
        finally:
            if end_image is not None and result in ("completed", "skipped"):
                # Chapter06 releases Bg before ED. Recreate its opaque end
                # frame BEFORE hiding the video. The source capture includes
                # this transient slot, then `all clear except Bg/Message`
                # removes it before the 2s crossfade to white. Using Bg here
                # would trigger an extra same-slot fade under that capture.
                # This is a direct native image alias, not a movie screenshot
                # or a persistent decoder texture.
                config.show(tuple(end_image.split()), tag="MovieEnd", at_list=[kg_background])
            renpy.hide_screen("kogane_movie")
            renpy.music.stop(channel="kogane_movie", fadeout=0)
            kogane_show_stage(kogane_scene_state)
            config.skipping = None
            store._skipping = previous_skipping

    def kogane_movie_poll():
        # 8.6.2 distinguishes natural EOF from startup/idle/paused states.
        if renpy.music.get_state(channel="kogane_movie") == "ended":
            return "completed"

default persistent.kg_watched_movies = {}

screen kogane_movie(movie, cover):
    zorder 200
    # The actual first frame covers the decoder's startup, including white
    # chapter clips. The Movie instance survives screen/input updates.
    add cover xysize (1920, 1080)
    add movie

screen kogane_movie_wait(can_skip):
    modal True
    zorder 201
    key ["skip", "toggle_skip", "fast_skip", "game_menu", "kg_cancel", "rollback"] action NullAction()
    timer 0.1 repeat True action Function(kogane_movie_poll, _update_screens=False)
    key "dismiss" action (Return("skipped") if can_skip else NullAction())

label before_main_menu:
    show screen kg_title_handoff
    $ kg_finish_story()
    if not renpy.session.get("kg_splash_seen", False):
        $ renpy.session["kg_splash_seen"] = True
        show screen kg_brand_splash
        $ renpy.pause(3.0, hard=True)
    else:
        $ renpy.session["kg_title_return_white"] = True
    return

label kg_story_start:
    $ kg_finish_story()
    scene
    $ kg_flags = {}
    $ kg_story_active = True
    jump kg_main_p00000
