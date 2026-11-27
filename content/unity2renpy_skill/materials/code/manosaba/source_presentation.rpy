# Original prefab images, sorting, activation and authored 60 Hz 2D curves.
# Unity particle and procedural material shading are not run by this renderer.
init -4 python:
    from functools import lru_cache as _source_cache
    from renpy.display.position import absolute as _source_absolute
    manosaba_source_presentation_index = ManosabaJsonTable("on_demand/timelines.json")

    @_source_cache(maxsize=2)
    def _manosaba_source_track(key):
        return manosaba_read_packed_json("timelines", key)

    class _ManosabaTimelineTable(_ManosabaMapping):
        def __getitem__(self, key):
            return _manosaba_source_track(key)

        def __iter__(self):
            return iter(manosaba_source_presentation_index)

        def __contains__(self, key):
            return key in manosaba_source_presentation_index

        def __len__(self):
            return len(manosaba_source_presentation_index)

    manosaba_source_presentations = _ManosabaTimelineTable()
    if renpy.loadable('story_assets/presentation/source_presentation_movies.json'):
        manosaba_source_presentation_movies = ManosabaJsonTable("presentation/source_presentation_movies.json")
    else:manosaba_source_presentation_movies={}

    def manosaba_source_presentation_displayable(key):
        movie=manosaba_source_presentation_movies.get(key)
        if movie and renpy.loadable(movie):
            return Movie(play=movie,side_mask=True,loop=False,size=(config.screen_width,config.screen_height),
                         start_image=Null(config.screen_width,config.screen_height))
        return ManosabaSourceTimeline(key)

    class ManosabaTimelineClock:
        def __init__(self, key):
            self.key, self.time, self.rows, self.row_time = key, 0.0, {}, None
            self.data = manosaba_source_presentations[key]
        def row(self,index):
            if getattr(self,'row_time',None)!=self.time:
                self.rows={};self.row_time=self.time
            if index in self.rows:return self.rows[index]
            data=self.data
            image=data["images"][index]
            frames=image["frames"]
            position=min(len(frames)-1,max(0.,self.time*data["fps"]))
            first=min(len(frames)-1,int(position+1.e-7));second=min(first+1,len(frames)-1);p=max(0.,position-first)
            if second == data.get("story_frame"):
                p = 0.
            # Activation/visibility is discrete; geometry and colour are smooth.
            values=[a+(b-a)*p for a,b in zip(frames[first],frames[second])]
            if "skin" in image:
                # The pose and its scale are baked into the crop. Move it
                # between samples while both poses are visible.
                values[2:5]=frames[first][2:5]
                if not (image["skin"][first] and image["skin"][second]
                        and frames[first][5]>.00001 and frames[second][5]>.00001):
                    values[:2]=frames[first][:2]
            if "map_hide_duration" not in data and (frames[first][5]==0.0 or frames[second][5]==0.0):
                values[5]=frames[first][5]
            self.rows[index]=values
            return values

    class ManosabaTimelineMotion:
        def __init__(self,clock,index): self.clock,self.index=clock,index
        def __call__(self,trans,st,at):
            x,y,sx,sy,roll,alpha,r,g,b=self.clock.row(self.index)
            trans.xpos,trans.ypos=_source_absolute(x),_source_absolute(y)
            trans.xzoom,trans.yzoom=sx,sy
            trans.rotate=roll
            trans.alpha=min(1.,max(0.,alpha))
            colour=tuple(min(1.,max(0.,value)) for value in (r,g,b))
            if getattr(self,'colour',None)!=colour or trans.matrixcolor is None:
                trans.matrixcolor=TintMatrix(Color(rgb=colour))
                self.colour=colour
            return 0.0 if self.clock.time<self.clock.data["duration"] else None

    @_source_cache(maxsize=512)
    def _manosaba_skin_crop(path,x,y,w,h):
        return Crop((x,y,w,h), path)

    class ManosabaTimelineSkin:
        def __init__(self,clock,index):
            self.clock,self.index=clock,index

        def __call__(self,st,at):
            data=self.clock.data
            frames=data["images"][self.index]["skin"]
            tile=frames[min(len(frames)-1,int(self.clock.time*data["fps"]+1.e-7))]
            return (_manosaba_skin_crop(*tile) if tile else Null()), 0.0 if self.clock.time<data["duration"] else None

    class ManosabaTimelineSprite(renpy.Displayable):
        def __init__(self,clock,index):
            super(ManosabaTimelineSprite,self).__init__()
            self.clock,self.index=clock,index
            self._build_picture()
        def _build_picture(self):
            data=self.clock.data["images"][self.index]
            self.language = _preferences.language
            self.has_skin="skin" in data
            picture=DynamicDisplayable(ManosabaTimelineSkin(self.clock,self.index)) if self.has_skin else _manosaba_source_sized_image(data["path"])
            self.picture=Transform(picture,anchor=tuple(data["anchor"]),
                function=ManosabaTimelineMotion(self.clock,self.index),subpixel=True,rotate_pad=False,transform_anchor=True)
        def visible(self): return self.clock.row(self.index)[5]>.00001
        def visit(self):
            # Ren'Py synchronously prepares visited images on scene entry.
            # Reenactment textures are prepared by the rolling loader.
            if self.clock.key.startswith("Reenact_"):
                return []
            return [self.picture] if self.clock.key.startswith("Map_") or self.visible() else []
        def per_interact(self):
            if not hasattr(self,"has_skin") or (not self.has_skin and getattr(self,"language",None) != _preferences.language):
                self._build_picture()
            renpy.redraw(self,0)
        def render(self,w,h,st,at):
            # A cached empty render must wake when the timeline activates the
            # sprite later. Updating only the parent clock leaves it invisible.
            if self.clock.time<self.clock.data['duration']:
                renpy.redraw(self,0)
            if not self.visible():return renpy.Render(0,0)
            renpy.redraw(self.picture,0)
            return renpy.render(self.picture,w,h,st,at)
        def get_placement(self): return self.picture.get_placement()

    class ManosabaReenactTextures:
        def __init__(self, data):
            self.fps = data["fps"]
            self.lead = max(4, round(self.fps * .47))
            self.loop = round(data["loop_start"] * self.fps) if "loop_start" in data else None
            pages_by_path = {}
            self.frames = [dict() for unused in range(round(data["duration"] * self.fps) + 1)]
            for sprite in data["images"]:
                skin = sprite.get("skin")
                still_path = sprite["path"]
                for index, row in enumerate(sprite["frames"]):
                    if row[5] > .00001:
                        if skin is None:
                            path = still_path
                        elif skin[index]:
                            path = skin[index][0]
                        else:
                            continue
                        if path not in pages_by_path:
                            pages_by_path[path] = renpy.easy.displayable(path)
                        self.frames[index][path] = pages_by_path[path]
            self.frames = [tuple(pages.values()) for pages in self.frames]
            self.nearby = set()
            self.pending = None
            self.requested_at = {}
            self.late_since = None
            self.head = tuple(dict.fromkeys(page for pages in self.frames[:4] for page in pages))

        @staticmethod
        def ready(cache, page):
            entry = cache.cache.get(page)
            return entry is not None and entry.texture is not None

        def update(self, cursor, st, looping, previous=0.):
            cache = renpy.display.im.cache
            first = min(len(self.frames) - 1, int(cursor * self.fps + 1.e-7))
            last = min(len(self.frames) - 1, int(previous * self.fps + 1.e-7))
            end = len(self.frames) - 1
            # Keep the current frame and a short rolling window, prioritizing
            # the pages that will be drawn first, including across the loop.
            future = {}
            nearby = set(self.frames[last])
            for offset in range(self.lead):
                index = first + offset
                if index >= end:
                    if not looping:
                        index = end
                    else:
                        index = self.loop + (index - end) % (end - self.loop)
                pages = self.frames[index]
                future.update(dict.fromkeys(pages))
                if offset < 4:
                    nearby.update(pages)
                if index == end:
                    break
            for page in (self.nearby | future.keys()) - nearby:
                entry = cache.cache.get(page)
                if entry is not None:
                    # These pages can be evicted even if a long line of
                    # dialogue keeps Ren'Py in the same cache generation.
                    entry.time = min(entry.time, cache.time - 1)
            self.nearby = nearby
            for page in nearby:
                entry = cache.cache.get(page)
                if entry is not None:
                    entry.time = cache.time

            if self.pending is not None:
                page, requested, generation = self.pending
                if self.ready(cache, page) or generation != cache.time:
                    self.pending = None
                elif st - requested >= .12 and page not in cache.preloads:
                    self.pending = None
            if self.pending is None:
                # Distant pages may be evicted under pressure. Retry them
                # less often until they are close to being drawn.
                page = next((page for page in future
                    if not self.ready(cache, page)
                    and st - self.requested_at.get(page, -1.) >= (.08 if page in nearby else .22)), None)
                if page is not None:
                    if page not in cache.preloads:
                        # A request dropped under pressure can be retried
                        # without queuing the rest of the atlas.
                        cache.added.discard(page)
                        cache.preload_image(page)
                    self.requested_at[page] = st
                    self.pending = (page, st, cache.time)

            if all(self.ready(cache, page) for page in self.frames[first]):
                self.late_since = None
                return True
            if self.late_since is None:
                self.late_since = st
            # If a page is still decoding, keep the last ready pose for a
            # short interval. Native loading remains the fallback on timeout.
            return st - self.late_since >= .15 or not all(
                self.ready(cache, page) for page in self.frames[last])

        def ready_to_start(self):
            return all(self.ready(renpy.display.im.cache, page) for page in self.head)

    class ManosabaSourceTimeline(renpy.Displayable):
        nosave = ["canvas", "clock", "reenact_textures"]

        def __init__(self,key,finish=None):
            super(ManosabaSourceTimeline,self).__init__()
            self.key=key
            self.finish=finish
            self._build_canvas()

        def after_setstate(self):
            # Baked renderer indexes can change when a prefab is re-exported.
            self._build_canvas()

        def _build_canvas(self):
            self.clock=ManosabaTimelineClock(self.key)
            data=self.clock.data
            self.reenact_textures = ManosabaReenactTextures(data) if self.key.startswith("Reenact_") else None
            sprites=[ManosabaTimelineSprite(self.clock,i) for i in range(len(data["images"]))]
            masks=[s for s,d in zip(sprites,data["images"]) if d["mask"]]
            mask=Fixed(*masks,xysize=(config.screen_width,config.screen_height)) if masks else None
            children=[]
            for sprite,item in zip(sprites,data["images"]):
                if item["mask"]:continue
                if item["clipped"]==1 and mask is not None:
                    children.append(AlphaMask(Fixed(sprite,xysize=(config.screen_width,config.screen_height)),mask))
                else:children.append(sprite)
            self.canvas=Fixed(*children,xysize=(config.screen_width,config.screen_height))
            if getattr(self, "finish", None) == "map_exit":
                self.canvas=manosaba_story_map_dissolve(data["map_hide_duration"])(self.canvas)
        def visit(self): return [self.canvas] if self.canvas is not None else []
        def per_interact(self): renpy.redraw(self,0)
        def render(self,w,h,st,at):
            data=manosaba_source_presentation_index[self.key]
            duration=data["duration"]
            finish=getattr(self,"finish",None)
            if finish is None and "map_hide_duration" in data:
                # A cold icon upload must not consume the opening frames.
                if getattr(self, "map_started", None) is None:
                    self.map_started = st
                st = max(0., st - self.map_started)
            lifetime = data["map_hide_duration"] if finish == "map_exit" else duration
            if finish in ("clear", "map_exit") and st>=lifetime:
                self.canvas = None
                self.clock = None
                return renpy.Render(w,h)
            if self.canvas is None:
                self._build_canvas()
            loop_start=self.clock.data.get("loop_start")
            looping=loop_start is not None and duration-loop_start > 1.00001/data["fps"] and finish is None
            textures = self.reenact_textures
            if textures is not None and finish is None:
                if getattr(self, "reenact_started", None) is None:
                    if st < .25:
                        textures.update(0., st, looping)
                        if not textures.ready_to_start():
                            renpy.redraw(self, 0)
                            return renpy.Render(w, h)
                        self.reenact_started = st
                    else:
                        self.reenact_started = .25
                elapsed = max(0., st - self.reenact_started)
            else:
                elapsed = st
            if looping and elapsed>=duration:
                cursor=loop_start+(elapsed-loop_start)%(duration-loop_start)
            else:
                cursor=duration if finish in ("freeze", "map_exit") else min(duration,max(0.,elapsed))
            ready = textures is None or finish is not None or textures.update(cursor, st, looping, self.clock.time)
            if ready:
                self.clock.time = cursor
            if not ready or looping or (elapsed<lifetime and finish!="freeze"):
                renpy.redraw(self,0)
            return renpy.render(self.canvas,w,h,elapsed,at)

    def manosaba_story_spawn(key):
        name=key.partition(":")[0]
        renpy.hide(name,layer="trial_stage_effects")
        timeline = ManosabaSourceTimeline(key)
        renpy.show(name,what=timeline,layer="trial_stage_effects",zorder=60)
        return timeline

    def manosaba_story_despawn(key):
        name=key.partition(":")[0]
        if not renpy.showing(name,layer="trial_stage_effects"):
            return
        renpy.hide(name,layer="trial_stage_effects")
        picture=ManosabaSourceTimeline(key,"map_exit" if name.startswith("Map_") else "clear")
        renpy.show(name,what=picture,layer="trial_stage_effects",zorder=60)

    def _manosaba_plot_map_wait_finished(timeline):
        if timeline.clock.time >= manosaba_source_presentation_index[timeline.key]["duration"]:
            return True

    def manosaba_source_presentation_paths(key):
        if key is None or key in manosaba_source_presentation_movies:
            return ()
        track = manosaba_source_presentation_index.get(key, {})
        return tuple(track.get("paths", ()))

    def manosaba_source_presentation_prepare(key):
        paths=manosaba_source_presentation_paths(key)
        manosaba_source_prediction_playing(paths)
        return paths

    def manosaba_source_presentation_clear():
        renpy.hide_screen("manosaba_source_presentation_screen")
        manosaba_source_prediction_playing()
        _manosaba_source_track.cache_clear()
        for channel in ("source_effect_0","source_effect_1","source_effect_2"):
            renpy.music.stop(channel=channel)
        for channel in _source_objection_voice_channels:
            renpy.music.stop(channel=channel)

    def manosaba_source_play_objection_voices(*paths, volume=1.0):
        # Dialogue voice callbacks run at every interaction, including the
        # movie's first frame. Keep the source cue on its own voice mixer tracks.
        renpy.music.stop(channel="voice")
        for channel, path in zip(_source_objection_voice_channels, paths):
            renpy.music.play(manosaba_story_audio_path(path + ".ogg"), channel=channel,
                loop=False, relative_volume=volume, synchro_start=False)

    def manosaba_story_source_actor_motion(tag,fields):
        keys={};curves={};durations=_scene_numeric_list(fields.get("Duration",.35)) or [.35]
        for source,key in (("ScenePositionX","x"),("ScenePositionY","y"),("Scale","size")):
            values=_scene_numeric_list(fields.get(source))
            if not values:continue
            if key=="x":values=[v/100. for v in values]
            elif key=="y":values=[1.-v/100. for v in values]
            else:values=[v*_manosaba_actor_defaults_for(tag)["size"] for v in values]
            keys[key]=tuple(values)
            curves[key]=(_scene_curve(fields.get("EasingTypeNameForPos"+key.upper(),fields.get("EasingTypeName","Linear"))),)
            if key=="size":keys["size_y"]=keys[key];curves["size_y"]=curves[key]
        manosaba_actor_animate(tag,keys,durations=tuple(durations),curves=curves)
        if renpy.showing(tag,layer="story_actors"):_scene_show(tag)

    for _source_channel in ("source_effect_0","source_effect_1","source_effect_2"):
        renpy.music.register_channel(_source_channel,mixer="sfx",loop=False)
    _source_objection_voice_channels = ("source_objection_voice_0", "source_objection_voice_1")
    for _source_channel in _source_objection_voice_channels:
        renpy.music.register_channel(_source_channel, mixer="voice", loop=False)

transform manosaba_story_map_dissolve(duration=.5):
    alpha 1.
    linear duration alpha 0.

screen manosaba_plot_map_wait(timeline):
    modal True
    key "dismiss" action NullAction()
    timer .02 repeat True action Function(_manosaba_plot_map_wait_finished, timeline, _update_screens=False)

label manosaba_story_spawn_effect(key, wait=False):
    if key.startswith("Map_"):
        $ renpy.dynamic(_source_timeline=manosaba_story_spawn(key))
        if wait:
            call screen manosaba_plot_map_wait(_source_timeline)
    else:
        $ manosaba_story_spawn(key)
        if wait:
            $ renpy.pause(manosaba_source_presentation_index[key]["duration"])
    return

label manosaba_plot_map_hide(key):
    $ manosaba_story_despawn(key)
    $ renpy.pause(manosaba_source_presentation_index[key]["map_hide_duration"], hard=True)
    $ renpy.hide(key.partition(":")[0], layer="trial_stage_effects")
    return

label manosaba_story_reenact_close(key):
    $ renpy.dynamic(_reenact_next_node=next(reversed(renpy.game.context().return_stack), None))
    $ _reenact_lock_before = manosaba_trial_presentation_locked
    $ manosaba_trial_lock_presentation(True)
    $ manosaba_story_spawn(key)
    # Show the fully closed curtain before the next scene takes over.
    $ renpy.pause(manosaba_source_presentation_index[key]["duration"] + .25, hard=True)
    $ renpy.hide(key.partition(":")[0], layer="trial_stage_effects")
    $ manosaba_trial_lock_presentation(_reenact_lock_before)
    if manosaba_trial_state.get("expired"):
        $ manosaba_trial_prepare_timeout()
        jump story_System_Subroutine__TimeIsUp
    return "complete"

screen manosaba_source_presentation_screen(key):
    zorder 120
    default timeline=manosaba_source_presentation_displayable(key)
    add timeline
    for index,cue in enumerate(manosaba_source_presentation_index[key]["audio"]):
        timer max(.001,cue["time"]) action Play("source_effect_"+str(index%3),cue["path"],relative_volume=cue["volume"])

label manosaba_source_presentation(key, voice_path=None, volume=1.0):
    python:
        manosaba_trial_lock_presentation(True)
        _presentation_window = _window
        _window = False
        try:
            manosaba_source_presentation_prepare(key)
            renpy.show_screen("manosaba_source_presentation_screen", key)
            if voice_path:
                manosaba_source_play_objection_voices(voice_path, volume=volume)
            renpy.pause(manosaba_source_presentation_index[key]["duration"], hard=True)
        finally:
            renpy.hide_screen("manosaba_source_presentation_screen")
            manosaba_source_prediction_playing()
            _manosaba_source_track.cache_clear()
            _window = _presentation_window
            manosaba_trial_lock_presentation(False)
    return

label manosaba_source_objection(kind,index,voice_path=None,volume=1.0):
    $ objectionCutInSpawnPath="ObjectionCutIn_"+kind
    # The source passes Index directly to the prefab's zero-based object library.
    # Some routes request index 3 despite only three exported portraits.
    $ objectionCutInIndex = max(0, min(2, int(index)))
    call story_System_Subroutine__EndDebate_CutIn(voice_path, volume)
    return
