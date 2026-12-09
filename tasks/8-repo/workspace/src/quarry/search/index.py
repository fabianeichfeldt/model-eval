"""Trigram full-text index."""


class SearchIndex:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def add(self, doc_id, text):
        self._docs[doc_id] = self.analyzer(text)

    def search(self, text, limit=25):
        return self._rank(text)[:limit]

    def suggest(self, prefix):
        return [t for t in self.terms if t.startswith(prefix)][:5]
