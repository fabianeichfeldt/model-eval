"""Document metadata in the SQL database."""


class MetadataRepo:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def insert(self, doc):
        self.db.execute('INSERT INTO documents VALUES (?)', (doc,))

    def find(self, doc_id):
        return self.db.fetch_one('SELECT * FROM documents WHERE id = ?', (doc_id,))
