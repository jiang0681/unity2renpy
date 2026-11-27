# Japanese is the base game. Optional packs contain native tl strings/fonts only.
define config.clear_history_on_language_change = False

init -35 python:
    import kogane_text
    from collections.abc import Mapping as _KgLanguageMapping

    def kg_read_language_packs():
        packs = {}
        for path in renpy.list_files():
            if not path.startswith("tl/") or not path.endswith("/language.json"):
                continue
            try:
                with renpy.open_file(path, encoding="utf-8") as source:
                    pack = _kogane_json.load(source)
                if not isinstance(pack, _KgLanguageMapping):
                    continue
                code = path.split("/")[1]
                fonts = pack.get("fonts", {})
                required = ("serif", "name", "bold", "caption", "sans")
                if (isinstance(fonts, _KgLanguageMapping) and pack.get("schema") == 1 and pack.get("code") == code
                        and all(key in fonts and isinstance(fonts[key], str) and fonts[key].startswith("tl/" + code + "/")
                                and renpy.loadable(fonts[key]) for key in required)):
                    packs[code] = pack
            except (OSError, ValueError, TypeError):
                renpy.log("Ignoring incomplete language pack: " + path)
        return packs

    _kg_language_packs = kg_read_language_packs()

    def kg_language_pack():
        return _kg_language_packs.get(preferences.language, {})

    def kg_guard_language():
        code = preferences.language
        if code is not None and (code not in _kg_language_packs or code not in renpy.known_languages()):
            renpy.change_language(None)

    class KoganeLanguageAction(Language):
        def __call__(self):
            if preferences.language == self.language:
                return
            # 8.6.2 change_language blocks rollback even when history is kept.
            # These two versions share the same verified native dialogue IDs
            # and control flow, so retain existing checkpoints across this
            # presentation-only switch. Do not copy or reconstruct the log.
            log = renpy.game.log
            preserve = (store.kg_story_active and preferences.language in (None, "schinese")
                and self.language in (None, "schinese") and log is not None)
            if preserve:
                limits = (log.rollback_limit, log.rollback_block)
                current = log.current
                not_greedy = current.not_greedy if current is not None else False
                context = renpy.game.context()
                force_checkpoint = context.force_checkpoint
            super(KoganeLanguageAction, self).__call__()
            kg_defer_persistent_save()
            if (preserve and renpy.game.log is log and log.current is current
                    and log.rollback_limit == 0
                    and log.rollback_block == sum(limits)):
                log.rollback_limit, log.rollback_block = limits
                log.identifier_cache = None
                if current is not None:
                    current.not_greedy = not_greedy
                context.force_checkpoint = force_checkpoint

        def get_sensitive(self):
            return self.language is None or (self.language in _kg_language_packs
                and super(KoganeLanguageAction, self).get_sensitive())

    def kg_localized_source(source):
        # Decode literal quoting once; history text uses substitute=False.
        return renpy.substitute(source)

    def kg_translated_dialogue(identifier):
        # Reuse Ren'Py's native translation registry for history/previews.
        # No duplicate per-line string table or project dialogue map is loaded.
        if not identifier:
            return None
        try:
            node, alternate = renpy.game.script.translator.lookup_translate(identifier)
        except KeyError:
            return None
        if node is None:
            return None
        if hasattr(node, "what"):
            return renpy.substitute(node.what)
        return next((renpy.substitute(item.what) for item in node.block
                     if isinstance(item, renpy.ast.Say)), None)

    def kg_history_sources(entry):
        text = getattr(entry, "kg_text_source", None)
        if text is not None:
            return getattr(entry, "kg_name_source", ""), text

    def kg_history_text(entry):
        translated = kg_translated_dialogue(getattr(entry, "kg_identifier", None))
        if translated is not None:
            return translated
        source = kg_history_sources(entry)
        return kg_localized_source(source[1]) if source else renpy.translate_string(entry.what)

    def kg_history_name(entry):
        source = kg_history_sources(entry)
        if source:
            return kg_localized_source(source[0])
        return renpy.translate_string(entry.who) if entry.who else entry.who

    def kg_voice_text(item):
        translated = kg_translated_dialogue(item.get("kg_identifier"))
        if translated is not None:
            return translated
        return kg_localized_source(item["text_source"]) if item.get("text_source") else renpy.translate_string(item["what"])

    def kg_file_text(number):
        identifier = FileJson(number, "kg_identifier", page="1", missing="", empty="")
        translated = kg_translated_dialogue(identifier)
        if translated is not None:
            return translated
        source = FileJson(number, "kg_text_source", page="1", missing="", empty="")
        if source:
            return kg_localized_source(source)
        return ""

    config.start_callbacks.append(kg_guard_language)
    config.after_load_callbacks.insert(0, kg_guard_language)
