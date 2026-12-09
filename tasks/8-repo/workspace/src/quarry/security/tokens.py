"""API token issue and verification."""


class TokenService:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def issue(self, user):
        return self._hash(self._random())

    def verify(self, token):
        return self._hash(token) in self.hashes
