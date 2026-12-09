"""Query endpoint for full-text search."""


class SearchEndpoint:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def query(self, text):
        return self.index.search(text, limit=self.settings.search_page_size)

    def suggest(self, prefix):
        return self.index.suggest(prefix)
