"""Receives document uploads and enforces the size limit."""


class UploadEndpoint:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def limit_bytes(self):
        return self.settings.max_upload_mb * 1024 * 1024

    def accepts(self, size):
        return size <= self.limit_bytes()
