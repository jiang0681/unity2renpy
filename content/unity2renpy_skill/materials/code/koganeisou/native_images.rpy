# Standard Ren'Py image/at/show front end. Only calibrated Sprite geometry and
# effects use the compositor; there is no exported command interpreter.
init -15 python:
    class KGImage(renpy.display.layout.MultiBox):
        def __init__(self, *assets):
            self.kg_assets = tuple(assets)
            child, blend, size = kogane_image_group(self.kg_assets)
            super(KGImage, self).__init__(layout="fixed", xysize=(int(size[0]), int(size[1])))
            self.add(child)

    class KGTransform(Transform):
        """A reusable native at transform with the original animation recipe."""
        def __init__(self, **motion):
            self.kg_motion = motion
            # Standard Transform identity provides Ren'Py's prediction/type
            # contract; the scene compositor applies the source projection.
            super(KGTransform, self).__init__()

    def kg_apply_sprite(tag, assets, motion, *, hiding=False, moving=False, stopping=False):
        seconds = motion.get("time", 0.0)
        scene, wait = kogane_scene.update_sprite(kogane_scene_state, tag, assets,
            motion, seconds, kg_group_started, hiding=hiding, moving=moving, stopping=stopping)
        store.kogane_scene_state = scene
        store.kogane_group_wait = max(kogane_group_wait, wait)
        kogane_show_stage(scene)

    def kg_move_sprite(tag, transform):
        kg_apply_sprite(tag, (), transform.kg_motion, moving=True)

    def kg_hide_sprite(tag, transform):
        kg_apply_sprite(tag, (), transform.kg_motion, hiding=True)

    def kg_stop_sprite(tag):
        kg_apply_sprite(tag, (), {}, stopping=True)

    _kg_native_show = config.show
    _kg_native_hide = config.hide

    def kg_show_image(name, at_list=(), layer=None, what=None, zorder=None,
                      tag=None, behind=(), atl=None, **kwargs):
        image_name = tuple(name.split()) if isinstance(name, str) else name
        image = what if isinstance(what, KGImage) else renpy.get_registered_image(image_name)
        if isinstance(image, KGImage):
            motion = next((t.kg_motion for t in at_list if isinstance(t, KGTransform)), {})
            key = tag or image_name[0]
            kg_apply_sprite(key, image.kg_assets, motion)
            # Native attributes/seen-image tracking stay native. The scene
            # compositor draws the visual on its existing layer, once only.
            return _kg_native_show(name, layer=layer, tag=tag, what=Null(),
                at_list=[Transform()], zorder=zorder, behind=behind)
        return _kg_native_show(name, at_list=at_list, layer=layer, what=what,
            zorder=zorder, tag=tag, behind=behind, atl=atl, **kwargs)

    def kg_hide_image(name, layer=None):
        tag = name if isinstance(name, str) else name[0]
        if any(s.key == tag for s in kogane_scene_state.slots):
            kg_apply_sprite(tag, (), {}, hiding=True)
        return _kg_native_hide(name, layer)

    config.show = kg_show_image
    config.hide = kg_hide_image
