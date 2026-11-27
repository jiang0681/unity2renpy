# Japanese native story; standard image definitions own resource aliases.
init -40 python:
    import json as _kogane_json
    from functools import lru_cache as _kogane_cache
    import kogane_scene
    import kogane_text
    from kogane_scene import ImageAsset
    from kogane_story import StoryContext

default persistent.kg_story_globals = {}
default kg_story_active = False
default kg_story_context = None
default kg_flags = {}
default kogane_scene_state = kogane_scene.Scene()
default kg_group_started = 0.0
default kogane_group_wait = 0.0
