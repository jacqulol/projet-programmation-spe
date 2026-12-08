from Corpus import Corpus
from Document import HackerNewsDocument, ArxivDocument

def create_doc_from_dict(data):
    if data["type"] == "HN":
        return HackerNewsDocument(data["titre"], data["auteur"], data["date"], data["url"], data["texte"], data["nb_commentaires"])
    elif data["type"] == "Arxiv":
        return ArxivDocument(data["titre"], data["auteur"], data["date"], data["url"], data["texte"], data["coauteurs"])
    else:
        raise ValueError("Type de document inconnu")

if __name__ == "__main__":
    print("--- Démarrage du programme ---")
    
    mon_corpus = Corpus("Mon Corpus de Spé")

    donnees_test = [
        {"type": "HN", "titre": "L'IA va-t-elle nous remplacer ?", "auteur": "Jean Dupont", "date": "2026-01-15", "url": "http://hn.com/1", "texte": "Un long texte sur l'intelligence artificielle...", "nb_commentaires": 42},
        {"type": "Arxiv", "titre": "Deep Learning pour les nuls", "auteur": "Marie Curie", "date": "2026-02-20", "url": "http://arxiv.org/1", "texte": "Résumé de l'article scientifique...", "coauteurs": ["Albert Einstein", "Isaac Newton"]},
        {"type": "HN", "titre": "Python 4.0 est sorti", "auteur": "Jean Dupont", "date": "2026-03-10", "url": "http://hn.com/2", "texte": "La nouvelle version de Python apporte...", "nb_commentaires": 150}
    ]

    for data in donnees_test:
        doc = create_doc_from_dict(data)
        mon_corpus.add(doc)

    print(mon_corpus)
    print("\n--- Top 2 documents par date ---")
    mon_corpus.afficher_par_date(2)
    
    print("\n--- Top 2 documents par titre ---")
    mon_corpus.afficher_par_titre(2)

    print("\n--- Statistiques Auteur ---")
    auteur_demande = "Jean Dupont"
    if auteur_demande in mon_corpus.authors:
        auteur = mon_corpus.authors[auteur_demande]
        print(auteur)
        tailles = [len(doc.texte) for doc in auteur.production.values()]
        if tailles:
            print(f"Taille moyenne des documents : {sum(tailles)/len(tailles):.2f} caractères")

    mon_corpus.save("corpus_test.csv")
    print("\n--- Tests des statistiques (TD6) ---")
    mon_corpus.stats(5)
    
    print("\n--- Test du moteur de recherche (TD7) ---")
    from SearchEngine import SearchEngine
    moteur = SearchEngine(mon_corpus)
    resultats = moteur.search("python", n_resultats=5)
    print(resultats)