"""Rebuilds the search index."""


class ReindexJob:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def run(self):
        [self.index.add(d.id, d.text) for d in self.repo.all()]
