"""Skips blobs that are already stored."""


class Deduplicator:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def seen(self, digest):
        return self.store.exists(digest)
