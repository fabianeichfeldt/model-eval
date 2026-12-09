"""Pre-generates thumbnails on ingest (ADR 0017)."""


class ThumbnailJob:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def size(self):
        return self.settings.thumbnail_size

    def render(self, blob):
        return self.renderer.render(blob, self.size())
