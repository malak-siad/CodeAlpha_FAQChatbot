# CodeAlpha_FAQChatbot

Chatbot FAQ développé dans le cadre du **CodeAlpha AI Internship — Task 2**.

## 🧠 Idée du projet

Ce chatbot répond aux questions fréquemment posées (FAQ) en trouvant, parmi une base de
questions/réponses, celle qui ressemble le plus à la question posée par l'utilisateur.

Pipeline :
1. **Prétraitement du texte** (NLTK) : minuscules, suppression de la ponctuation et des
   stopwords, lemmatisation.
2. **Vectorisation TF-IDF** (scikit-learn) : transforme chaque question en vecteur numérique.
3. **Similarité cosinus** : compare la question de l'utilisateur à toutes les questions de la
   FAQ et retourne la réponse associée à la meilleure correspondance.
4. **Interface Streamlit** : chat simple avec historique de conversation.

## 📁 Structure du projet

```
CodeAlpha_FAQChatbot/
├── app.py              # Interface Streamlit
├── chatbot_logic.py     # Logique NLP (prétraitement + matching)
├── faq_data.csv          # Base de questions/réponses (à personnaliser)
├── requirements.txt
└── README.md
```

## 🚀 Installation et lancement

```bash
git clone https://github.com/<ton-username>/CodeAlpha_FAQChatbot.git
cd CodeAlpha_FAQChatbot
pip install -r requirements.txt
streamlit run app.py
```

Le chatbot téléchargera automatiquement les ressources NLTK nécessaires (punkt, stopwords,
wordnet) lors du premier lancement.

## ✏️ Personnaliser la FAQ

Il suffit de modifier `faq_data.csv` en gardant deux colonnes : `question,answer`.
Ajoute autant de lignes que tu veux — le chatbot se met à jour automatiquement.

## 🛠️ Technologies utilisées

- Python
- Streamlit (interface)
- NLTK (prétraitement du texte)
- scikit-learn (TF-IDF + cosine similarity)
- pandas (gestion des données)

## 👩‍💻 Auteure

Projet réalisé dans le cadre du CodeAlpha AI Internship.
