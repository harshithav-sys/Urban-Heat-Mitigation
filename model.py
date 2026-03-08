from sklearn.feature_extraction.text import CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import nltk
from nltk.tokenize import sent_tokenize

analyzer = SentimentIntensityAnalyzer()

# Topic Modeling
def extract_topics(text):
    vectorizer = CountVectorizer(stop_words='english')
    X = vectorizer.fit_transform([text])

    lda = LatentDirichletAllocation(n_components=3, random_state=42)
    lda.fit(X)

    words = vectorizer.get_feature_names_out()
    topics = []

    for topic in lda.components_:
        top_words = [words[i] for i in topic.argsort()[-5:]]
        topics.append(top_words)

    return topics

# Sentiment Analysis
def sentiment_analysis(text):
    return analyzer.polarity_scores(text)

# Simple Extractive Summarization (No Transformers)
def summarize(text):
    sentences = sent_tokenize(text)
    return " ".join(sentences[:2])  # Return first 2 sentences as summary

# Relevance Check Function
def is_relevant(text):

    environmental_keywords = [
        "urban heat", "temperature", "climate", "green roof",
        "urban forest", "vegetation", "heat island",
        "sustainability", "cooling", "water body",
        "carbon", "environment", "tree", "heatwave"
    ]

    text_lower = text.lower()

    for keyword in environmental_keywords:
        if keyword in text_lower:
            return True

    return False