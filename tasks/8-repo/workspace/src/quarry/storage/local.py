"""Filesystem blob backend."""


class LocalBackend:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def write(self, key, data):
        self.root.joinpath(key).write_bytes(data)

    def read(self, key):
        return self.root.joinpath(key).read_bytes()
