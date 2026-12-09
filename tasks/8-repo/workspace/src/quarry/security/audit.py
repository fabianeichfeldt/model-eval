"""Append-only audit log (ADR 0011)."""


class AuditLog:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def record(self, actor, action):
        if self.settings.audit_log: self.sink.write({'actor': actor, 'action': action})
