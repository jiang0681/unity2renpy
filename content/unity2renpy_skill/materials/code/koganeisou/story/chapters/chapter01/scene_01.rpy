# Japanese original. Native script; reusable definitions live in story/definitions.

label kg_chapter01_p00000 hide:
    pass
    $ kg_flags['title_no'] = '"第一章","第一章","第一章","第一章"'

    # Chapter01:2
    $ kg_begin('Chapter01', 2)
    $ kg_clear_sprites('Bg')
    $ kg_end()

    # Chapter01:3
    $ kg_begin('Chapter01', 3)
    show bg white as Bg at kg_background
    $ kg_end()
    jump kg_chapter01_p00004
