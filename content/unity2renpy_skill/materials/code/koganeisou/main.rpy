# Japanese original. Native script; reusable definitions live in story/definitions.

label kg_main_p00000 hide:
    pass
    $ kg_flags['lwrk0'] = 0
    $ kg_flags['lwrk2'] = 2
label kg_main_p00004 hide:
    pass
    jump kg_chapter01_p00000
label kg_main_p00006 hide:
    pass
    $ persistent.kg_story_globals['gflg10'] = True
    $ renpy.save_persistent()
label kg_main_p00008 hide:
    pass
label kg_main_p00009 hide:
    $ renpy.show_screen("kg_title_handoff")
    $ kg_finish_story()
    return
