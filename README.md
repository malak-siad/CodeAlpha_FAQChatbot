# CodeAlpha_FAQChatbot

A simple FAQ chatbot developed as part of the **CodeAlpha AI Internship — Task 2**.

## Overview

The chatbot answers frequently asked questions by finding the most similar question in a predefined FAQ dataset.

The system uses:

* **NLTK** for text preprocessing
* **TF-IDF** for text vectorization
* **Cosine similarity** for question matching
* **Streamlit** for the web interface

## Project Structure

```text
CodeAlpha_FAQChatbot/
├── app.py
├── chatbot_logic.py
├── faq_data.csv
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone https://github.com/<your-username>/CodeAlpha_FAQChatbot.git
cd CodeAlpha_FAQChatbot
pip install -r requirements.txt
streamlit run app.py
```

## Customization

Edit `faq_data.csv` to add or modify questions and answers.

## Technologies

Python, Streamlit, NLTK, scikit-learn, and pandas.

## Author

Developed as part of the **CodeAlpha AI Internship**.
