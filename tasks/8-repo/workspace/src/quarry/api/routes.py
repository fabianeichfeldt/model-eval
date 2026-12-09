"""HTTP route table."""


class Routes:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def register(self, path, handler):
        self._routes[path] = handler

    def resolve(self, path):
        return self._routes.get(path)
