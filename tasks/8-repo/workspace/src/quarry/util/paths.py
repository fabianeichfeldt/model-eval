"""Path helpers."""


class PathTools:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def safe_join(self, root, name):
        return (root / name).resolve()
