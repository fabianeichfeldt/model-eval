"""Browser sessions."""


class SessionStore:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def ttl(self):
        return self.settings.session_ttl_minutes * 60

    def create(self, user):
        return self._new(user, self.ttl())
