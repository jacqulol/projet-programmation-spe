from Corpus import Corpus
from Document import HackerNewsDocument, ArxivDocument
from SearchEngine import SearchEngine

def afficher_menu():
    print("\n" + "="*40)
    print("   MOTEUR DE RECHERCHE DOCUMENTAIRE")
    print("="*40)
    print("1. Afficher les statistiques du corpus")
    print("2. Afficher les documents triés par date")
    print("3. Afficher les documents triés par titre")
    print("4. Rechercher un mot-clé")
    print("5. Quitter")
    print("="*40)

def lancer_interface():
    # 1. Initialisation du corpus (comme dans main.py)
    mon_corpus = Corpus("Mon Corpus de Spé")
    
    # On ajoute les mêmes données de test
    donnees_test = [
        {"type": "HN", "titre": "L'IA va-t-elle nous remplacer ?", "auteur": "Jean Dupont", "date": "2026-01-15", "url": "http://hn.com/1", "texte": "Un long texte sur l'intelligence artificielle...", "nb_commentaires": 42},
        {"type": "Arxiv", "titre": "Deep Learning pour les nuls", "auteur": "Marie Curie", "date": "2026-02-20", "url": "http://arxiv.org/1", "texte": "Résumé de l'article scientifique...", "coauteurs": ["Albert Einstein", "Isaac Newton"]},
        {"type": "HN", "titre": "Python 4.0 est sorti", "auteur": "Jean Dupont", "date": "2026-03-10", "url": "http://hn.com/2", "texte": "La nouvelle version de Python apporte...", "nb_commentaires": 150}
    ]

    for data in donnees_test:
        if data["type"] == "HN":
            doc = HackerNewsDocument(data["titre"], data["auteur"], data["date"], data["url"], data["texte"], data["nb_commentaires"])
        else:
            doc = ArxivDocument(data["titre"], data["auteur"], data["date"], data["url"], data["texte"], data["coauteurs"])
        mon_corpus.add(doc)

    # 2. Initialisation du moteur de recherche
    moteur = SearchEngine(mon_corpus)

    # 3. Boucle principale de l'interface
    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            print("\n--- Statistiques ---")
            mon_corpus.stats(5)
            
        elif choix == "2":
            n = input("Combien de documents afficher ? (ex: 5) : ")
            try:
                n = int(n)
                print(f"\n--- Top {n} par date ---")
                mon_corpus.afficher_par_date(n)
            except ValueError:
                print("Erreur : veuillez entrer un nombre valide.")

        elif choix == "3":
            n = input("Combien de documents afficher ? (ex: 5) : ")
            try:
                n = int(n)
                print(f"\n--- Top {n} par titre ---")
                mon_corpus.afficher_par_titre(n)
            except ValueError:
                print("Erreur : veuillez entrer un nombre valide.")

        elif choix == "4":
            mots_clefs = input("Entrez votre recherche : ")
            print(f"\n--- Résultats pour '{mots_clefs}' ---")
            resultats = moteur.search(mots_clefs, n_resultats=5)
            if resultats.empty:
                print("Aucun résultat trouvé.")
            else:
                print(resultats)

        elif choix == "5":
            print("Au revoir !")
            break
        else:
            print("Choix invalide. Veuillez réessayer.")

if __name__ == "__main__":
    lancer_interface()