init -30 python:
    import json as _manosaba_data_json
    from collections.abc import Mapping as _ManosabaMapping
    from functools import lru_cache as _manosaba_data_cache
    from threading import Lock as _ManosabaArchiveLock
    from zipfile import ZipFile as _ManosabaZipFile

    @_manosaba_data_cache(maxsize=16)
    def manosaba_read_json(path):
        with renpy.file("story_assets/" + path) as stream:
            return _manosaba_data_json.load(stream)

    class _ManosabaPackedArchives:
        lock = _ManosabaArchiveLock()
        opened = {}

    def manosaba_read_packed(archive, key):
        with _ManosabaPackedArchives.lock:
            handle = _ManosabaPackedArchives.opened.get(archive)
            if handle is None:
                stream = renpy.file("story_assets/on_demand/" + archive + ".zip")
                try:
                    records = _ManosabaZipFile(stream)
                except Exception:
                    stream.close()
                    raise
                handle = (records, stream)
                _ManosabaPackedArchives.opened[archive] = handle
            return handle[0].read(key)

    def _manosaba_close_packed_archives():
        with _ManosabaPackedArchives.lock:
            for records, stream in _ManosabaPackedArchives.opened.values():
                records.close()
                stream.close()
            _ManosabaPackedArchives.opened.clear()

    config.quit_callbacks.append(_manosaba_close_packed_archives)

    def manosaba_read_packed_json(archive, key):
        return _manosaba_data_json.loads(manosaba_read_packed(archive, key))

    class ManosabaJsonTable(_ManosabaMapping):
        def __init__(self, path):
            self.path = path

        def __getitem__(self, key):
            return manosaba_read_json(self.path)[key]

        def __iter__(self):
            return iter(manosaba_read_json(self.path))

        def __len__(self):
            return len(manosaba_read_json(self.path))
