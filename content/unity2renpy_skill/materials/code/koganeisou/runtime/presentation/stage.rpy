# The stage carries recipes and paths, never screenshot pixels or the database.
init -20 python:
    import math as _kogane_math
    import weakref as _kogane_weakref
    # These are disposable render resources, outside native save/rollback data.
    # A replaced stage may still belong to an older rollback scene list.
    _kogane_cached_stages = _kogane_weakref.WeakSet()

    def kogane_release_stage_resources():
        for stage in tuple(_kogane_cached_stages):
            stage._draw_cache = {}
            stage._expression_cache = {}
            stage._capture_stage = None
        _kogane_cached_stages.clear()
    # GL_FUNC_ADD, GL_ONE, GL_ONE_MINUS_SRC_COLOR, GL_ZERO. Ren'Py already
    # supplies normal/multiply; screen needs its own premultiplied blend rule.
    config.gl_blend_func["screen"] = (32774, 1, 769, 32774, 0, 1)
    renpy.add_layer("kogane_scene", below="master", menu_clear=False)

    class KoganeStageSaveClock(renpy.python.NoRollback):
        # One tiny clock per prepared group. A manual save samples the actual
        # displayed progress during say; native rollback must not undo that
        # sample while loading the start of the same Python statement.
        def __init__(self, position):
            self.position = position
            self.elapsed = None

    @_kogane_cache(maxsize=64)
    def kogane_image_group(assets):
        layers = tuple(kogane_scene.image_layers(assets))
        sizes = [asset.size for asset, blend in layers]
        size = (max(s[0] for s in sizes), max(s[1] for s in sizes))
        children = []
        for asset, blend in layers:
            left = (size[0] - asset.size[0]) / 2.0 + asset.offset[0]
            top = (size[1] - asset.size[1]) / 2.0 + asset.offset[1]
            children.append(Transform(Image(asset.path),
                xpos=absolute(left), ypos=absolute(top), anchor=(0, 0),
                blend=(blend or "normal") if len(layers) > 1 else None))
        group = Fixed(*children, xysize=(int(size[0]), int(size[1])))
        if len(layers) == 1:
            return group, layers[0][1] or "normal", size
        return Transform(group, mesh=True), "normal", size

    def kogane_expression_render(old, new, mix, width, height, st, at):
        bottom = renpy.render(old, width, height, st, at)
        top = renpy.render(new, width, height, st, at)
        result = renpy.Render(max(bottom.width, top.width), max(bottom.height, top.height))
        # Interpolate premultiplied pixels, including alpha, once. Independently
        # fading two sprites makes an unchanged body translucent at midpoint.
        result.operation = renpy.display.render.DISSOLVE
        result.operation_alpha = True
        result.operation_complete = mix
        result.mesh = True
        result.add_shader("renpy.dissolve")
        result.add_uniform("u_renpy_dissolve", mix)
        result.add_property("mipmap", config.mipmap_dissolves)
        result.blit(bottom, (0, 0), focus=False, main=False)
        result.blit(top, (0, 0), focus=True, main=True)
        return result

    class KoganeExpressionMix(renpy.Displayable):
        """Native premultiplied dissolve before projecting a shared body."""
        def __init__(self, slot, epoch, frozen=False):
            super(KoganeExpressionMix, self).__init__()
            self.slot, self.epoch, self.frozen = slot, epoch, frozen
            old, _, _ = kogane_image_group(slot.previous[0])
            self.old = Transform(old, alpha=slot.previous[1].alpha)
            self.new, _, _ = kogane_image_group(slot.assets)
            self._alpha, self._new = None, None

        def visit(self):
            return [self.old, self.new]

        def render(self, width, height, st, at):
            now = self.epoch + (0 if self.frozen else st)
            pose = kogane_scene.sample_slot(self.slot, now)
            driven = self.slot.previous[2]
            mix = pose.alpha if driven else (now - self.slot.started) / self.slot.crossfade
            mix = max(0.0, min(1.0, mix))
            alpha = 1.0 if driven else pose.alpha
            if alpha != self._alpha:
                self._alpha = alpha
                self._new = Transform(self.new, alpha=alpha)
            result = kogane_expression_render(self.old, self._new, mix, width, height, st, at)
            if not self.frozen and mix < 1.0:
                renpy.redraw(self, 1.0 / 60.0)
            return result

    class KoganeCrossSlotExpressionMix(renpy.Displayable):
        """An existing body handed between the original expression slots."""
        def __init__(self, outgoing, incoming, epoch, frozen=False):
            super(KoganeCrossSlotExpressionMix, self).__init__()
            self.incoming, self.epoch, self.frozen = incoming, epoch, frozen
            self.old, _, _ = kogane_image_group(outgoing.assets)
            self.new, _, _ = kogane_image_group(incoming.assets)

        def visit(self):
            return [self.old, self.new]

        def render(self, width, height, st, at):
            now = self.epoch + (0 if self.frozen else st)
            mix = max(0.0, min(1.0, kogane_scene.sample_slot(self.incoming, now).alpha))
            if mix <= 0.0:
                result = renpy.render(self.old, width, height, st, at)
            elif mix >= 1.0:
                result = renpy.render(self.new, width, height, st, at)
            else:
                result = kogane_expression_render(self.old, self.new, mix, width, height, st, at)
            if not self.frozen and kogane_scene.is_moving(self.incoming, now):
                renpy.redraw(self, 1.0 / 60.0)
            return result

    def kogane_expression_handoffs(poses, now):
        groups = {}
        for slot, pose in poses:
            if slot.previous or slot.animation or len(slot.assets) < 2:
                continue
            # Exit restores the hidden slot's transform defaults. Its last
            # recipe still identifies the body being handed over until the
            # incoming expression finishes; do not use that reset Pose().
            if kogane_scene.hide_finished(slot, now):
                pose = kogane_scene.sample_track(slot.track, now - slot.started, slot.pose)
            body = slot.assets[0]
            key = (body.path, body.size, body.offset, body.blend,
                pose.x, pose.y, pose.scale, pose.rotation)
            groups.setdefault(key, []).append((slot, pose))
        result = []
        for group in groups.values():
            if len(group) != 2:
                continue
            departing = [(s, p) for s, p in group
                if (s.track[-1].target.alpha if s.track else s.pose.alpha) <= 0.0]
            arriving = [(s, p) for s, p in group
                if (s.track[-1].target.alpha if s.track else s.pose.alpha) >= 1.0]
            if len(departing) != 1 or len(arriving) != 1:
                continue
            old, old_pose = departing[0]
            new, new_pose = arriving[0]
            # Both initially transparent is an entrance, not a face change.
            # Neither simultaneous clones nor unrelated overlapping actors
            # should be forced opaque by this composition rule.
            if old.pose.alpha + new.pose.alpha < 0.999999 or old.assets == new.assets:
                continue
            low, high = sorted((old_pose.order, new_pose.order))
            if any(s.key not in (old.key, new.key) and p.alpha > 0.0
                    and low < p.order < high for s, p in poses):
                continue
            result.append((old, new, new_pose._replace(alpha=1.0, order=high)))
        return result

    def kogane_same_expression_body(slot, pose):
        if not slot.previous or len(slot.assets) < 2 or len(slot.previous[0]) < 2:
            return False
        old, new = slot.previous[0][0], slot.assets[0]
        # Identity differs for some deduplicated files, while these fields
        # describe the actual unchanged body pixels and calibrated placement.
        if (old.path, old.size, old.offset, old.blend) != (new.path, new.size, new.offset, new.blend):
            return False
        previous = slot.previous[1]
        return all(abs(getattr(previous, key) - getattr(pose, key)) < 0.000001
            for key in ("x", "y", "scale", "rotation", "order"))

    class KoganeStage(renpy.Displayable):
        nosave = list(renpy.Displayable.nosave) + ["_draw_cache", "_expression_cache", "_capture_stage", "_prediction_time"]
        def __init__(self, scene, frozen=False, **kwargs):
            super(KoganeStage, self).__init__(**kwargs)
            self.scene = scene
            self.frozen = frozen

        def visit(self):
            now = getattr(self, "_prediction_time", self.scene.epoch)
            scene = kogane_scene.release_finished(self.scene, now)
            assets = set(s.assets for s in scene.slots + scene.capture
                         if s.assets and s.visible and not kogane_scene.hide_finished(s, now))
            assets.update(s.previous[0] for s in scene.slots if s.previous)
            return [kogane_image_group(a)[0] for a in assets]

        def _draw(self, result, key, assets, pose, st, at, opacity=1.0, expression=None):
            alpha = max(0.0, min(1.0, pose.alpha * opacity))
            if alpha <= 0 or pose.scale <= 0 or not assets:
                self._draw_cache.pop(key, None)
                return
            # Placement is applied by blit, so x/y animation can reuse the
            # native transform. Keep only the latest signature per slot/role;
            # a continuous fade must never accumulate one entry per alpha.
            signature = (assets, pose.scale, pose.rotation, alpha, expression)
            cached = self._draw_cache.get(key)
            if cached is None or cached[0] != signature:
                child, blend, size = kogane_image_group(assets)
                if expression is not None:
                    child, blend = expression, "normal"
                image = Transform(child, zoom=pose.scale, rotate=-_kogane_math.degrees(pose.rotation),
                                  alpha=alpha, blend=blend, subpixel=True)
                self._draw_cache[key] = signature, image, size
            else:
                _, image, size = cached
            rendered = renpy.render(image, 1920, 1080, st, at)
            width, height = rendered.get_size()
            center_x, center_y = kogane_scene.project_center(pose, size)
            result.blit(rendered, (center_x - width / 2.0, center_y - height / 2.0))

        def render(self, width, height, st, at):
            result = renpy.Render(1920, 1080)
            now = self.scene.epoch + (0 if self.frozen else st)
            self._prediction_time = now
            if not getattr(self, "_draw_cache", None):
                self._draw_cache = {}
                _kogane_cached_stages.add(self)
            if not hasattr(self, "_expression_cache"):
                self._expression_cache = {}
            poses = [(slot, kogane_scene.sample_slot(slot, now)) for slot in self.scene.slots if slot.visible]
            draws = []
            handoff_keys = set()
            active_expressions = set()
            for old, new, pose in kogane_expression_handoffs(poses, now):
                key = (old.key, new.key)
                signature = (old, new, self.scene.epoch, self.frozen)
                cached = self._expression_cache.get(key)
                if cached is None or cached[0] != signature:
                    child = KoganeCrossSlotExpressionMix(old, new, self.scene.epoch, self.frozen)
                    self._expression_cache[key] = signature, child
                else:
                    child = cached[1]
                active_expressions.add(key)
                handoff_keys.update(key)
                for slot_key in key:
                    for role in ("current", "previous", "expression"):
                        self._draw_cache.pop((slot_key, role), None)
                draws.append((pose.order, key, "handoff", new.assets, pose, 1.0, child))
            for slot, pose in poses:
                if slot.key in handoff_keys:
                    continue
                alpha_driven = bool(slot.previous and slot.previous[2])
                if slot.previous and alpha_driven:
                    mix = max(0.0, min(1.0, pose.alpha))
                elif slot.previous and slot.crossfade:
                    mix = max(0.0, min(1.0, (now - slot.started) / slot.crossfade))
                else:
                    mix = 1.0
                if mix < 1.0 and kogane_same_expression_body(slot, pose):
                    active_expressions.add(slot.key)
                    signature = (slot, self.scene.epoch, self.frozen)
                    cached = self._expression_cache.get(slot.key)
                    if cached is None or cached[0] != signature:
                        child = KoganeExpressionMix(slot, self.scene.epoch, self.frozen)
                        self._expression_cache[slot.key] = signature, child
                    else:
                        child = cached[1]
                    self._draw_cache.pop((slot.key, "previous"), None)
                    self._draw_cache.pop((slot.key, "current"), None)
                    draws.append((pose.order, slot.key, "expression", slot.assets,
                        pose._replace(alpha=1.0), 1.0, child))
                    continue
                self._expression_cache.pop(slot.key, None)
                self._draw_cache.pop((slot.key, "expression"), None)
                if slot.previous and mix < 1.0:
                    previous_pose = slot.previous[1]
                    draws.append((previous_pose.order, slot.key, "previous", slot.previous[0],
                                  previous_pose, 1.0 - mix, None))
                else:
                    self._draw_cache.pop((slot.key, "previous"), None)
                draws.append((pose.order, slot.key, "current", slot.assets, pose,
                              1.0 if alpha_driven else (mix if slot.previous else 1.0), None))
            for key in set(self._expression_cache) - active_expressions:
                self._expression_cache.pop(key, None)
                self._draw_cache.pop((key, "handoff"), None)
            for _, key, role, assets, pose, opacity, expression in sorted(draws, key=lambda item: item[0]):
                self._draw(result, (key, role), assets, pose, st, at, opacity, expression)
            duration = self.scene.capture_duration
            opacity = 1.0 if duration < 0 else (max(0.0, 1.0 - (now - self.scene.capture_start) / duration) if duration else 0.0)
            if self.scene.capture and opacity:
                # Composite the captured stage as a group before fading it, so
                # overlapping old actors do not fade through one another.
                captured = getattr(self, "_capture_stage", None)
                if captured is None:
                    captured = self._capture_stage = KoganeStage(
                        kogane_scene.Scene(slots=self.scene.capture, epoch=now), frozen=True)
                rendered = renpy.render(Transform(captured, alpha=opacity, mesh=True), 1920, 1080, 0, at)
                result.blit(rendered, (0, 0))
            else:
                self._capture_stage = None
            active = any(kogane_scene.is_moving(s, now) for s in self.scene.slots)
            if not self.frozen and (active or (self.scene.capture and opacity and duration > 0)):
                renpy.redraw(self, 1.0 / 60.0)
            return result

    def kogane_filter_transform_update(transform, st, at):
        stage = transform.child
        bloom, dof = kogane_scene.sample_filter_levels(
            stage.scene, stage.scene.epoch + (0 if stage.frozen else st))
        # Ren'Py's transform callback keeps one transform and lets the engine
        # schedule redraws while the source filter curve is active.
        transform.blur = dof * 2.0
        track = stage.scene.filter_track
        if track and not stage.frozen and st < track[0] + track[1] - stage.scene.epoch:
            return 1.0 / 60.0

    def kogane_stage_displayable(scene, frozen=False):
        # Bloom operates on scene luminance; DOF keeps the native blur path.
        return Transform(KoganeBloom(KoganeStage(scene, frozen=frozen)),
                         function=kogane_filter_transform_update)

    def kogane_show_stage(scene, frozen=False):
        kogane_release_stage_resources()
        renpy.scene(layer="kogane_scene")
        renpy.show("kogane_stage", what=kogane_stage_displayable(scene, frozen=frozen), layer="kogane_scene")

    def kogane_displayed_scene():
        # get_game_runtime excludes the *current* input interaction until it
        # returns. Menus and save thumbnails need the displayed frame's clock.
        # Transform.st can be stale after render caching, and the optimized
        # renderer does not necessarily update its Python copy. Use the same
        # scene-list timebase as Ren'Py's get_image_bounds implementation.
        entries = renpy.game.context().scene_lists.layers["kogane_scene"]
        entry = next((e for e in entries if e.tag == "kogane_stage"), None)
        if entry is None:
            return store.kogane_scene_state
        displayed = entry.displayable
        elapsed = max(0.0, renpy.game.interface.frame_time - entry.show_time) if entry.show_time is not None else 0.0
        while displayed is not None and not isinstance(displayed, KoganeStage):
            if isinstance(displayed, renpy.display.image.ImageReference):
                displayed.find_target()
                displayed = displayed.target
                continue
            elapsed += getattr(displayed, "st_offset", 0.0) - getattr(displayed, "child_st_base", 0.0)
            displayed = getattr(displayed, "child", None)
        if displayed is None:
            return store.kogane_scene_state
        return displayed.scene._replace(epoch=displayed.scene.epoch + (0 if displayed.frozen else elapsed))

    def kogane_clear_stage():
        kogane_release_stage_resources()
        store.kogane_scene_state = kogane_scene.Scene()
        renpy.scene(layer="kogane_scene")
        kogane_image_group.cache_clear()

    def kogane_stage_after_load():
        # Preserve the saved native scene and its timebase. Discardable image
        # recipes can be rebuilt; no command group or sound cue is replayed.
        kogane_release_stage_resources()
        kogane_image_group.cache_clear()
        clock = store.kogane_stage_save_clock
        event = store.kg_story_context
        if clock is not None and clock.elapsed is not None and event is not None and clock.position == event.position:
            elapsed = max(0.0, clock.elapsed)
            store.kogane_scene_state = kogane_scene.resume_elapsed(store.kogane_scene_state, elapsed)
            store.kogane_group_wait = max(0.0, store.kogane_group_wait - elapsed)
            kogane_show_stage(store.kogane_scene_state)
            clock.elapsed = None

    config.after_load_callbacks.append(kogane_stage_after_load)

default kogane_stage_save_clock = None
