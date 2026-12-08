import pandas as pd
from scipy.sparse import csr_matrix
import numpy as np

class SearchEngine:
    def __init__(self, corpus):
        self.corpus = corpus
        self.vocab = {}
        self.mat_TF = None
        self.mat_TFxIDF = None
        self._construire_matrice()

    def _construire_matrice(self):
        vocab_set = set()
        for doc in self.corpus.id2doc.values():
            texte_propre = self.corpus.nettoyer_texte(doc.texte)
            for mot in texte_propre.split():
                vocab_set.add(mot)
        
        vocab_trie = sorted(list(vocab_set))
        for i, mot in enumerate(vocab_trie):
            self.vocab[mot] = {"id": i, "tf": 0, "df": 0}

        lignes, colonnes, valeurs = [], [], []
        for i, doc in enumerate(self.corpus.id2doc.values()):
            texte_propre = self.corpus.nettoyer_texte(doc.texte)
            mots = texte_propre.split()
            for mot in mots:
                if mot in self.vocab:
                    j = self.vocab[mot]["id"]
                    lignes.append(i)
                    colonnes.append(j)
                    valeurs.append(1)
                    self.vocab[mot]["tf"] += 1

        self.mat_TF = csr_matrix((valeurs, (lignes, colonnes)), shape=(self.corpus.ndoc, len(self.vocab)))

        for i in range(self.corpus.ndoc):
            doc_ligne = self.mat_TF[i, :]
            for j in doc_ligne.indices:
                self.vocab[list(self.vocab.keys())[j]]["df"] += 1
        
        self.mat_TFxIDF = self.mat_TF.copy().astype(float)
        for i in range(self.corpus.ndoc):
            for j in self.mat_TFxIDF[i, :].indices:
                df = self.vocab[list(self.vocab.keys())[j]]["df"]
                if df > 0:
                    idf = np.log(self.corpus.ndoc / df)
                    self.mat_TFxIDF[i, j] = self.mat_TFxIDF[i, j] * idf

    def search(self, mots_clefs, n_resultats=5):
        requete_vecteur = np.zeros(len(self.vocab))
        texte_requete = self.corpus.nettoyer_texte(mots_clefs)
        for mot in texte_requete.split():
            if mot in self.vocab:
                j = self.vocab[mot]["id"]
                requete_vecteur[j] = 1 

        scores = []
        for i in range(self.corpus.ndoc):
            doc_vecteur = self.mat_TFxIDF[i, :].toarray().flatten()
            dot_product = np.dot(requete_vecteur, doc_vecteur)
            norme_req = np.linalg.norm(requete_vecteur)
            norme_doc = np.linalg.norm(doc_vecteur)
            
            if norme_req > 0 and norme_doc > 0:
                cos_sim = dot_product / (norme_req * norme_doc)
            else:
                cos_sim = 0
            scores.append((i, cos_sim))

        scores.sort(key=lambda x: x[1], reverse=True)
        
        resultats = []
        for index, score in scores[:n_resultats]:
            if score > 0:
                doc_id = list(self.corpus.id2doc.keys())[index]
                doc = self.corpus.id2doc[doc_id]
                resultats.append({
                    "Titre": doc.titre,
                    "Score": round(score, 4),
                    "Auteur": doc.auteur
                })
        
        return pd.DataFrame(resultats)