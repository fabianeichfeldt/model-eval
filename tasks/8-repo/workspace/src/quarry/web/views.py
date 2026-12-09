"""Server-rendered pages."""


class Views:
    def __init__(self, settings=None, **deps):
        self.settings = settings
        self.__dict__.update(deps)

    def home(self):
        return self.render('home.html')

    def document(self, doc_id):
        return self.render('document.html', doc=self.repo.find(doc_id))
