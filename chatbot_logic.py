"""
chatbot_logic.py
-----------------
Ce module contient toute la logique "intelligente" du chatbot :
1. Prétraitement du texte (nettoyage, tokenisation, suppression des stopwords, lemmatisation)
2. Vectorisation TF-IDF des questions de la FAQ
3. Recherche de la question la plus proche de celle posée par l'utilisateur (cosine similarity)

L'idée : on ne compare pas les phrases telles quelles (trop de variations possibles),
on les transforme d'abord en une forme "normalisée" pour comparer l'essentiel du sens.
"""

import re
import string
import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------------------------------------------------------
# 1) Téléchargement des ressources NLTK (une seule fois nécessaire)
# ---------------------------------------------------------------
# NLTK a besoin de "dictionnaires" externes pour connaître les stopwords
# (mots vides comme "the", "is", "a") et pour lemmatiser (ramener un mot
# à sa forme de base, ex: "running" -> "run").
#
# Note : on n'utilise PAS nltk.word_tokenize() ici, car sa ressource
# "punkt"/"punkt_tab" pose parfois des problèmes de téléchargement selon
# les systèmes (notamment Windows). On utilise à la place une tokenisation
# simple par expression régulière (fonction _tokenize ci-dessous), qui est
# largement suffisante pour comparer des questions courtes.
def download_nltk_resources():
    resources = {
        "stopwords": "corpora/stopwords",
        "wordnet": "corpora/wordnet",
        "omw-1.4": "corpora/omw-1.4",
    }
    for name, path in resources.items():
        try:
            nltk.data.find(path)
        except (LookupError, OSError):
            try:
                nltk.download(name, quiet=True)
            except Exception:
                # Si le téléchargement échoue (pas d'internet, pare-feu, etc.),
                # on continue quand même : le chatbot fonctionnera avec un
                # fallback simple (voir plus bas).
                pass


download_nltk_resources()

# Si wordnet n'est pas disponible, on désactive la lemmatisation plutôt
# que de faire planter l'application.
try:
    lemmatizer = WordNetLemmatizer()
    lemmatizer.lemmatize("test")  # déclenche une erreur ici si la ressource manque
except Exception:
    lemmatizer = None

# Si stopwords n'est pas disponible, on utilise une petite liste de secours.
try:
    stop_words = set(stopwords.words("english"))
except Exception:
    stop_words = {
        "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
        "do", "does", "did", "of", "in", "on", "at", "to", "for", "with",
        "and", "or", "but", "if", "so", "than", "that", "this", "these",
        "those", "it", "its", "i", "you", "he", "she", "we", "they",
        "what", "which", "who", "whom", "how", "when", "where", "why",
        "can", "could", "will", "would", "should", "shall", "may", "might",
        "have", "has", "had", "not", "no", "yes", "my", "your", "our",
    }


def _tokenize(text: str):
    """
    Découpe un texte en mots (tokens) à l'aide d'une expression régulière.
    Alternative simple et fiable à nltk.word_tokenize(), sans dépendance
    externe supplémentaire.
    """
    return re.findall(r"\b\w+\b", text)


# ---------------------------------------------------------------
# 2) Fonction de prétraitement
# ---------------------------------------------------------------
def preprocess(text: str) -> str:
    """
    Nettoie et normalise un texte pour la comparaison.

    Étapes :
    - mettre en minuscules
    - retirer la ponctuation
    - tokeniser (découper en mots)
    - retirer les stopwords (mots sans grande valeur sémantique)
    - lemmatiser chaque mot (forme de base), si disponible

    Exemple : "What is Machine Learning?" -> "machine learning"
    """
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))

    tokens = _tokenize(text)
    tokens = [word for word in tokens if word not in stop_words]
    if lemmatizer is not None:
        tokens = [lemmatizer.lemmatize(word) for word in tokens]

    return " ".join(tokens)


# ---------------------------------------------------------------
# 3) Classe principale du chatbot
# ---------------------------------------------------------------
class FAQChatbot:
    """
    Charge une base de FAQ (CSV) et répond aux questions de l'utilisateur
    en trouvant la question de la FAQ la plus similaire.
    """

    def __init__(self, csv_path: str, similarity_threshold: float = 0.3):
        self.df = pd.read_csv(csv_path)
        self.similarity_threshold = similarity_threshold

        # On prétraite toutes les questions de la FAQ une seule fois,
        # au chargement, pour ne pas refaire ce travail à chaque question posée.
        self.df["processed_question"] = self.df["question"].apply(preprocess)

        # TF-IDF transforme chaque question (sous forme de texte) en un
        # vecteur de nombres représentant l'importance de chaque mot.
        self.vectorizer = TfidfVectorizer()
        self.faq_vectors = self.vectorizer.fit_transform(
            self.df["processed_question"]
        )

    def get_response(self, user_question: str):
        """
        Retourne (réponse, score_de_confiance, question_correspondante).
        Si aucune question n'est assez similaire, retourne un message par défaut.
        """
        processed_input = preprocess(user_question)

        # On transforme la question de l'utilisateur avec le MÊME vectorizer
        # (important : il ne faut pas re-entraîner un nouveau vectorizer ici)
        user_vector = self.vectorizer.transform([processed_input])

        # Cosine similarity entre la question de l'utilisateur et TOUTES
        # les questions de la FAQ -> on obtient un score par question.
        similarities = cosine_similarity(user_vector, self.faq_vectors)[0]

        best_index = similarities.argmax()
        best_score = similarities[best_index]

        if best_score < self.similarity_threshold:
            return (
                "Désolé, je n'ai pas trouvé de réponse correspondant à votre question. "
                "Pouvez-vous la reformuler ?",
                best_score,
                None,
            )

        answer = self.df.iloc[best_index]["answer"]
        matched_question = self.df.iloc[best_index]["question"]
        return answer, best_score, matched_question

    def get_top_matches(self, user_question: str, top_n: int = 3):
        """
        Optionnel : retourne les N questions les plus proches avec leurs scores.
        Utile pour afficher des suggestions à l'utilisateur.
        """
        processed_input = preprocess(user_question)
        user_vector = self.vectorizer.transform([processed_input])
        similarities = cosine_similarity(user_vector, self.faq_vectors)[0]

        top_indices = similarities.argsort()[::-1][:top_n]
        return [
            (self.df.iloc[i]["question"], similarities[i]) for i in top_indices
        ]
