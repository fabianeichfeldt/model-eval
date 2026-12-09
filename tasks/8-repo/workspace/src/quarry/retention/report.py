"""Lists documents that are past retention."""


class RetentionReport:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def expired(self, now):
        return [d for d in self.repo.all() if self.policy.is_expired(d, now)]
