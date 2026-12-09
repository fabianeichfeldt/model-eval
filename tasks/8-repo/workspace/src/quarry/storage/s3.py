"""Object storage blob backend."""


class S3Backend:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def write(self, key, data):
        self.client.put_object(Key=key, Body=data)

    def read(self, key):
        return self.client.get_object(Key=key)['Body'].read()
