"""Tokenises text into trigrams."""


class TrigramAnalyzer:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def __call__(self, text):
        return {text[i:i+3] for i in range(len(text) - 2)}
