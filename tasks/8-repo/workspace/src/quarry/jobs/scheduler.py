"""Runs periodic jobs."""


class Scheduler:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def register(self, name, every):
        self.jobs[name] = every

    def due(self, now):
        return [n for n, e in self.jobs.items() if self._due(n, e, now)]
