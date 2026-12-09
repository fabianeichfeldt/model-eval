"""Counters and timers."""


class Metrics:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def incr(self, name):
        self.counters[name] = self.counters.get(name, 0) + 1
