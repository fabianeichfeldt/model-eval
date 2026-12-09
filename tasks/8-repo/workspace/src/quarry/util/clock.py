"""Time source that tests can replace."""
from datetime import datetime, timezone


class Clock:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def now(self):
        return datetime.now(timezone.utc)
