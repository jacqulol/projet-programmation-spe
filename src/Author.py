class Author:
    def __init__(self, name):
        self.name = name
        self.ndoc = 0
        self.production = {}

    def add(self, doc_id, doc):
        self.production[doc_id] = doc
        self.ndoc = len(self.production)

    def __str__(self):
        return f"Auteur: {self.name} - {self.ndoc} document(s) publié(s)"
    
    def __repr__(self):
        return self.__str__()