"""Small native-story metadata records. No programs, command lists or VM."""
from typing import NamedTuple


class StoryContext(NamedTuple):
    position: tuple
    kind: str = "group"
    args: tuple = ()
    voice: str = ""
    name_source: str = ""
    text_source: str = ""
    identifier: str = ""
