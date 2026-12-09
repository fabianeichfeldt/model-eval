"""Scores search hits."""


class Ranker:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def score(self, hit):
        return hit.matches / max(hit.length, 1)
