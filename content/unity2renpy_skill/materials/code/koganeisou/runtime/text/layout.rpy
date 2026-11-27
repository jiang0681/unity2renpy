init -4 python:
    @_kogane_cache(maxsize=16)
    def kg_dialogue_layout(scale):
        result = Style(style.say_dialogue)
        result.line_spacing = int(14 * scale)
        result.ruby_line_leading = int(18 * scale)
        return result

    @_kogane_cache(maxsize=32)
    def kg_dialogue_ruby(scale, family):
        ruby = Style(style.ruby_style)
        ruby.size = int(16 * scale)
        ruby.font = kg_font(family=family)
        ruby.color = "#ffffff"
        ruby.outlines = []
        ruby.drop_shadow = None
        ruby.yoffset = -int(40 * scale)
        return ruby


    def kg_dialogue_shift(st):
        """Read native typeout layout; no VM/store writes from rendering.

        Original MessageText scrolls on the first visible glyph of each row,
        over 0.1s. Background offsetMax extends upward; its bottom stays fixed.
        This small adapter uses the pinned 8.6.2 Text layout so Ruby,
        explicit newlines and Japanese wrapping share the actual say geometry.
        """
        widget = renpy.get_widget("say", "what")
        if widget is None:
            return 0.0, False
        layout = widget.get_layout()
        if layout is None or not hasattr(layout, "lines"):
            return 0.0, True
        lines = layout.lines
        capacity = max(1, int(3 / kg_text_scale()))
        offset, moving = 0.0, bool(widget.slow)
        for index in range(capacity, len(lines)):
            glyph_times = [g.time for g in lines[index].glyphs if g.time >= 0]
            if not glyph_times:
                continue
            begins = min(glyph_times)
            if widget.slow and begins > st:
                break
            target = max(0.0, (lines[index].y - lines[capacity - 1].y) / layout.oversample)
            fraction = min(1.0, max(0.0, (st - begins) / 0.1)) if widget.slow else 1.0
            offset += (target - offset) * fraction
            moving |= fraction < 1.0
        return offset, moving

    def kg_scroll_part(part, trans, st, at, opacity=None):
        offset, moving = kg_dialogue_shift(st)
        trans.yoffset = -offset
        if part == "background":
            # Keep background geometry and opacity on one transform.
            trans.xpos = 0
            trans.ypos = 705
            trans.xsize = 1920
            # Ren'Py treats a float size as a fraction of the viewport.
            # Use logical pixels, otherwise 521.0 becomes 521 screen heights.
            trans.ysize = int(round(375 + offset))
            # A new say resets this transform's st. Opacity belongs to the
            # visible window, not the current line's typeout clock.
            trans.alpha = persistent.kg_opacity if opacity is None else opacity
        return 1.0 / 60.0 if moving else None

