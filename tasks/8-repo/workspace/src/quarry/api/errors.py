"""Maps exceptions to HTTP errors."""


class ErrorMapper:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def status_for(self, exc):
        return self._map.get(type(exc), 500)
