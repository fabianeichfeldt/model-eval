"""Serves bundled static assets."""


class StaticFiles:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def path(self, name):
        return self.root / name
