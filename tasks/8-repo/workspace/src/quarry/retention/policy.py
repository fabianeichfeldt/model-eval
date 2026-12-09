"""Computes when a document expires."""
from datetime import timedelta


class RetentionPolicy:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def days(self):
        return self.settings.retention_days

    def expires_at(self, created):
        return created + timedelta(days=self.days())

    def is_expired(self, doc, now):
        return now >= self.expires_at(doc.created)
