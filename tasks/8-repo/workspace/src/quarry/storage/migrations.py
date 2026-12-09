"""Runs schema migrations at start-up."""


class Migrator:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def pending(self):
        return [m for m in self.all if m.id > self.current()]

    def apply(self):
        [m.run(self.db) for m in self.pending()]
