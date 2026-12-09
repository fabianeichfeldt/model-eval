"""Exports documents to a tar archive."""


class ExportCommand:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def execute(self, target):
        return self.exporter.write(target)
