"""Streams stored documents back to clients."""


class DownloadEndpoint:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def open(self, doc_id):
        return self.store.open(doc_id)

    def headers(self, doc):
        return {'Content-Type': doc.mime, 'Content-Length': str(doc.size)}
