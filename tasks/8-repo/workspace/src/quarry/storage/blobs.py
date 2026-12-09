"""Content-addressed blob storage."""


class BlobStore:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def put(self, data):
        return self.backend.write(self.digest(data), data)

    def get(self, digest):
        return self.backend.read(digest)

    def digest(self, data):
        import hashlib; return hashlib.sha256(data).hexdigest()
