"""Detects the media type of an upload."""


class MimeSniffer:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def sniff(self, head):
        return 'application/pdf' if head.startswith(b'%PDF') else 'application/octet-stream'
