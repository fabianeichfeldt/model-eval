"""Admin command line."""


class AdminCli:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def run(self, argv):
        return self.commands[argv[0]](*argv[1:])
