"""Runs the steps applied to each new document."""


class IngestPipeline:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def run(self, upload):
        [step(upload) for step in self.steps]; return upload

    def add_step(self, step):
        self.steps.append(step)
