import pandas as pd
from Author import Author

class Corpus:
    _instance = None

    def __new__(cls, nom):
        if cls._instance is None:
            cls._instance = super(Corpus, cls).__new__(cls)
            cls._instance.nom = nom
            cls._instance.authors = {}
            cls._instance.id2doc = {}
            cls._instance.ndoc = 0
            cls._instance.naut = 0
        return cls._instance

    def add(self, doc):
        doc_id = str(self.ndoc)
        self.id2doc[doc_id] = doc
        self.ndoc += 1

        auteur_nom = doc.auteur
        if auteur_nom not in self.authors:
            self.authors[auteur_nom] = Author(auteur_nom)
            self.naut += 1
        
        self.authors[auteur_nom].add(doc_id, doc)

    def __repr__(self):
        return f"Corpus '{self.nom}' : {self.ndoc} documents, {self.naut} auteurs."

    def afficher_par_date(self, n=5):
        docs_tries = sorted(self.id2doc.values(), key=lambda d: d.date, reverse=True)
        for doc in docs_tries[:n]:
            print(doc)

    def afficher_par_titre(self, n=5):
        docs_tries = sorted(self.id2doc.values(), key=lambda d: d.titre)
        for doc in docs_tries[:n]:
            print(doc)

    def save(self, filename="corpus.csv"):
        data = []
        for doc_id, doc in self.id2doc.items():
            data.append({
                "id": doc_id,
                "titre": doc.titre,
                "auteur": doc.auteur,
                "date": doc.date,
                "url": doc.url,
                "texte": doc.texte,
                "type": doc.type
            })
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False, sep="\t")
        print(f"Corpus sauvegardé dans {filename}")

    def load(self, filename="corpus.csv"):
        df = pd.read_csv(filename, sep="\t")
        from Document import Document
        for _, row in df.iterrows():
            doc = Document(row["titre"], row["auteur"], row["date"], row["url"], row["texte"])
            self.id2doc[row["id"]] = doc
        self.ndoc = len(self.id2doc)
        print(f"Corpus chargé depuis {filename}")