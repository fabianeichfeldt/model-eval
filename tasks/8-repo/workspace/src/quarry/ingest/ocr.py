"""Client for the external OCR worker."""


class OcrClient:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def enabled(self):
        return self.settings.ocr_enabled

    def submit(self, blob):
        return self.http.post('/ocr', data=blob) if self.enabled() else None
