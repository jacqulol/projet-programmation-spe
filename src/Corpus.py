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

    # --- NOUVELLES MÉTHODES POUR LA V2 (TD6) ---

    def nettoyer_texte(self, texte):
        import re
        # Suppression des balises HTML et mise en minuscules
        texte_propre = re.sub(r'<[^>]+>', ' ', texte)
        texte_propre = texte_propre.lower().replace('\n', ' ')
        return texte_propre

    def stats(self, n=10):
        # Compter les mots (TD 6, 2.3 et 2.4)
        vocab = set()
        freq = {}
        for doc in self.id2doc.values():
            texte_propre = self.nettoyer_texte(doc.texte)
            mots = texte_propre.split()
            vocab.update(mots)
            for mot in mots:
                freq[mot] = freq.get(mot, 0) + 1
        
        print(f"Nombre de mots différents : {len(vocab)}")
        print(f"Les {n} mots les plus fréquents :")
        mots_tries = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        for mot, count in mots_tries[:n]:
            print(f" - {mot} : {count}")

    def search(self, mot_clef):
        # Recherche simple par expression régulière (TD 6, 1.1)
        import re
        resultats = []
        for doc in self.id2doc.values():
            if re.search(mot_clef, doc.texte, re.IGNORECASE):
                resultats.append(doc.titre)
        return resultats

    # --- FIN DES NOUVELLES MÉTHODES ---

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