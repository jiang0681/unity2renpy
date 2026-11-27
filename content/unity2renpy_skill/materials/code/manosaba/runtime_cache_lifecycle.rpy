# Keep Ren'Py's rasterizer, layouts and rollback. Bound disposable caches by
# their actual lifetime; never put heavy runtime trees in story state.
init 100 python:
    from collections import OrderedDict as _ManosabaOrderedDict

    class _ManosabaFontCache(_ManosabaOrderedDict):
        # A complex menu may need more than the normal dialogue working set.
        # Do not impose a small cap halfway through building that menu.
        limit = 96
        idle_interactions = 3

        def __init__(self, previous):
            super(_ManosabaFontCache, self).__init__()
            self.epoch = 0
            self.domain = "startup"
            self.used = {}
            self.domains = {}
            self.hits = self.misses = self.evictions = 0
            for key, font in previous.items():
                self[key] = font

        @staticmethod
        def raster_key(key):
            # SDK get_font passes int(size * scale) to HBFont/FTFont. The
            # original key needlessly distinguishes identical raster sizes.
            # Keep every other option, including outlines, features and axes.
            if isinstance(key, tuple) and len(key) == 13:
                return key[:1] + (int(key[1] * key[8]),) + key[2:8] + (1.0,) + key[9:]
            return key

        def _touch(self, key):
            self.used[key] = self.epoch
            self.domains.setdefault(key, set()).add(self.domain)
            self.move_to_end(key)

        def get(self, key, default=None):
            key = self.raster_key(key)
            if key not in self:
                self.misses += 1
                return default
            self.hits += 1
            self._touch(key)
            return super(_ManosabaFontCache, self).__getitem__(key)

        def __setitem__(self, key, value):
            key = self.raster_key(key)
            super(_ManosabaFontCache, self).__setitem__(key, value)
            self._touch(key)
            while len(self) > self.limit:
                self.discard(next(iter(self)))

        def discard(self, key):
            super(_ManosabaFontCache, self).pop(key, None)
            self.used.pop(key, None)
            self.domains.pop(key, None)
            self.evictions += 1

        def clear(self):
            super(_ManosabaFontCache, self).clear()
            self.used.clear()
            self.domains.clear()

        def begin(self, domain, advance=True):
            changed = domain != self.domain
            if changed:
                previous = self.domain
                for key, owners in list(self.domains.items()):
                    # Shared story/menu fonts survive. A menu-only size or
                    # outline is released as soon as that menu is left.
                    if previous.startswith("menu:"):
                        owners.discard(previous)
                    if domain == "title":
                        owners.intersection_update(("title",))
                    if not owners:
                        self.discard(key)
                self.domain = domain
            if advance:
                self.epoch += 1
            cutoff = self.epoch - self.idle_interactions
            for key, last_used in list(self.used.items()):
                # A layout can stay on screen without asking get_font again.
                # Retire other domains' idle faces, not the active dialogue's
                # rasterizer after a few pauses/clicks. Menu-only faces still
                # leave immediately; the LRU ceiling remains in force.
                if last_used < cutoff and domain not in self.domains.get(key, ()):
                    self.discard(key)
            return changed

    # Replace only the cache mapping, not get_font, the font backend or files.
    # Native resize/language/free_memory calls still clear this mapping.
    renpy.text.font.font_cache = _ManosabaFontCache(renpy.text.font.font_cache)

    def _manosaba_install_text_tick():
        text = renpy.text.text
        native_tick = text.text_tick
        # Ren'Py can retain the installed function when it re-runs init.
        if getattr(native_tick, "_manosaba_layout_cache_hook", False):
            return

        def tick():
            previous_virtual = text.virtual_layout_cache_new
            native_tick()
            # SDK 8.5.3 rotates the physical dictionary into the virtual slot.
            # Repair only that case; preserve native behavior on a fixed SDK.
            if text.virtual_layout_cache_old is text.layout_cache_new:
                text.virtual_layout_cache_old = previous_virtual

        tick._manosaba_layout_cache_hook = True
        text.text_tick = tick

    _manosaba_install_text_tick()

    class _ManosabaRuntimeCaches:
        domain = None

    def _manosaba_cache_domain():
        for name in ("save", "load", "preferences", "history", "manosaba_witchbook"):
            if renpy.get_screen(name):
                return "menu:" + name
        return "title" if renpy.get_screen("main_menu") else "story"

    def _manosaba_runtime_cache_interact(advance=False):
        domain = _manosaba_cache_domain()
        # Native MainMenu resets store state without calling the story's
        # stage_unload function. Restore the normal budget on this path too.
        stage_active = domain != "title" and store.manosaba_perspective_stage_state.get("active", False)
        upcoming_story_images = domain == "story" and bool(_ManosabaStoryPrediction.names)
        manosaba_trial_image_budget(stage_active, upcoming_story_images)
        changed = renpy.text.font.font_cache.begin(domain, advance=advance)
        if changed:
            # Dispose of layouts from the menu/context being left. Active
            # Text displayables rebuild through the native layout cache.
            renpy.text.text.layout_cache_clear()
        if domain == "title" and _ManosabaRuntimeCaches.domain != "title":
            manosaba_character_data_release()
            _Trial2DRenderCache.frames.clear()
            _Trial2DRenderCache.geometry.clear()
            _Trial2DRenderCache.projections.clear()
            manosaba_trial_clue_card.cache_clear()
            _trial2d_prefetch_clear()
            renpy.hide_screen("manosaba_trial_image_lookahead")
            _Trial2DRenderCache.clock_key = None
            manosaba_story_prediction_clear()
            manosaba_source_prediction_clear()
        _ManosabaRuntimeCaches.domain = domain

    def _manosaba_runtime_cache_after_load():
        # Recreate recipes from descriptors after loading or native rollback.
        # Story variables, return stack and rollback records are untouched.
        manosaba_character_data_release()
        renpy.text.text.layout_cache_clear()
        _ManosabaRuntimeCaches.domain = None

    def _manosaba_runtime_cache_start():
        _manosaba_runtime_cache_interact(advance=True)

    config.start_interact_callbacks.append(_manosaba_runtime_cache_start)
    # A nested menu returns by restarting the parent interaction, without
    # start_interact_callbacks. Observe that boundary too, but do not age
    # fonts again on ordinary screen restarts or timer-driven redraws.
    config.interact_callbacks.append(_manosaba_runtime_cache_interact)
    config.after_load_callbacks.append(_manosaba_runtime_cache_after_load)
