# Native Character objects keep original-language metadata for the existing UI.
init -10 python:
    import re as _kg_story_re
    class KGCharacter(renpy.character.ADVCharacter):
        def __init__(self, name, **kwargs):
            self.kg_original_name = name
            expression = "renpy.translate_string(" + repr(name) + ")" if name else None
            super(KGCharacter, self).__init__(expression, dynamic=bool(name), **kwargs)

        def __call__(self, what, *args, **kwargs):
            identifier = renpy.get_translation_identifier() or ""
            if store.kg_story_active:
                origin = _kg_story_re.fullmatch(r"kg_chapter(\d+)_d(\d+)", identifier)
                if origin:
                    position = ("Chapter" + origin[1], int(origin[2]))
                else:
                    chapter = kg_story_context.position[0] if kg_story_context else "native"
                    position = (chapter, identifier or renpy.get_filename_line())
                if kg_story_context is None or kg_story_context.position != position:
                    kg_begin(*position)
            if store.kg_story_active and store.kg_story_context is not None:
                original = renpy.game.script.translator.default_translates.get(identifier)
                source = original.what if isinstance(original, renpy.ast.Say) else (
                    next((node.what for node in original.block if isinstance(node, renpy.ast.Say)), what) if original else what)
                voice_path = getattr(store._voice, "play", None) or (
                    kg_story_context.voice if kg_story_context.identifier == identifier else "")
                store.kg_story_context = StoryContext(kg_story_context.position, "say",
                    (self.kg_original_name, source, kwargs.get("interact", True)), voice_path,
                    self.kg_original_name, source, identifier)
            try:
                result = super(KGCharacter, self).__call__(what, *args, **kwargs)
            except (renpy.game.JumpException, renpy.game.CallException) as control:
                # Native Language restarts this translation block. Keep its
                # control exception free of live Text/render traceback frames.
                control.__traceback__ = None
                control.__context__ = None
                raise
            if store.kg_story_active:
                kg_end()
            return result

    def kogane_message_text(context):
        return context.text_source

style ruby_style:
    size 16
    yoffset -34
    font None
    color None
