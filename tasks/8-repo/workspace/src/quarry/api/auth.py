"""Token authentication for the API."""


class AuthMiddleware:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def check(self, token):
        return self.tokens.verify(token)

    def reject(self, reason):
        return {'error': reason, 'status': 401}
