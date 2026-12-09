"""Loads HTML templates."""


class TemplateLoader:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def load(self, name):
        return self.env.get_template(name)
