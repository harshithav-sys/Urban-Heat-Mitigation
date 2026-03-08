from flask import Flask, render_template, request
from preprocess import clean_text
from model import extract_topics, sentiment_analysis, summarize, is_relevant
from insight_engine import get_green_recommendations

import matplotlib.pyplot as plt
from wordcloud import WordCloud

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        text = request.form["text"]

         # 🔴 Relevance Check
        if not is_relevant(text):
            return render_template("index.html",
                                   error="Irrelevant dataset. Please provide Urban Heat or Environmental related content.")

        cleaned = clean_text(text)
        topics = extract_topics(cleaned)
        sentiment = sentiment_analysis(text)
        summary = summarize(text)
        recommendations = get_green_recommendations(cleaned)

        # Generate WordCloud
        wc = WordCloud(width=600, height=400).generate(cleaned)
        wc.to_file("static/wordcloud.png")

        # Sentiment Bar Chart
        plt.figure()
        plt.bar(["Positive", "Neutral", "Negative"],
                [sentiment['pos'], sentiment['neu'], sentiment['neg']])
        plt.title("Sentiment Distribution")
        plt.savefig("static/sentiment.png")
        plt.close()

        return render_template("index.html",
                               summary=summary,
                               topics=topics,
                               recommendations=recommendations,
                               wordcloud="static/wordcloud.png",
                               sentiment_chart="static/sentiment.png")

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)