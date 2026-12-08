class Document:
    def __init__(self, titre, auteur, date, url, texte, type_doc="Inconnu"):
        self.titre = titre
        self.auteur = auteur
        self.date = date
        self.url = url
        self.texte = texte
        self.type = type_doc

    def __str__(self):
        return f"{self.titre}"

    def afficher(self):
        print(f"Titre : {self.titre}")
        print(f"Auteur : {self.auteur}")
        print(f"Date : {self.date}")
        print(f"URL : {self.url}")
        print(f"Texte : {self.texte[:100]}...")

    def getType(self):
        return self.type


class HackerNewsDocument(Document):
    def __init__(self, titre, auteur, date, url, texte, nb_commentaires):
        super().__init__(titre, auteur, date, url, texte, type_doc="Hacker News")
        self.nb_commentaires = nb_commentaires

    def __str__(self):
        return f"[HN] {self.titre} ({self.nb_commentaires} commentaires)"

    def get_nb_commentaires(self):
        return self.nb_commentaires

    def set_nb_commentaires(self, nb):
        self.nb_commentaires = nb


class ArxivDocument(Document):
    def __init__(self, titre, auteur, date, url, texte, coauteurs):
        super().__init__(titre, auteur, date, url, texte, type_doc="Arxiv")
        self.coauteurs = coauteurs

    def __str__(self):
        return f"[Arxiv] {self.titre} (Co-auteurs : {len(self.coauteurs)})"

    def get_coauteurs(self):
        return self.coauteurs

    def set_coauteurs(self, coauteurs):
        self.coauteurs = coauteurs