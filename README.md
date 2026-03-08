
# 🌿 Urban Heat Mitigation Insight Engine

## 📌 Project Overview

The **Urban Heat Mitigation Insight Engine** is a web-based application designed to analyze environmental text and generate meaningful insights related to urban heat and sustainability.
The system processes user-provided text, performs sentiment analysis, extracts key topics, and generates eco-friendly recommendations to help address urban environmental challenges.

This project aims to support awareness and promote **green practices for sustainable urban environments**.

---

## 🚀 Features

* 🔍 **Text Preprocessing** – Cleans and tokenizes environmental text data.
* 📊 **Sentiment Analysis** – Determines whether the text sentiment is positive, negative, or neutral.
* 🧠 **Topic Extraction** – Identifies key topics related to urban heat and environmental issues.
* 🌱 **Green Recommendations** – Provides suggestions for environmentally sustainable actions.
* ☁ **Word Cloud Visualization** – Displays frequently occurring words visually.
* 🌐 **Web Interface** – Interactive interface built with Flask.

---

## 🛠 Technologies Used

* **Python**
* **Flask**
* **NLTK**
* **Matplotlib**
* **WordCloud**
* **HTML / CSS**
* **Machine Learning Concepts**

---

## 📂 Project Structure

```
Urban-Heat-Mitigation
│
├── static/
│   ├── style.css
│   └── wordcloud.png
│
├── templates/
│   └── index.html
│
├── app.py
├── preprocess.py
├── model.py
├── insight_engine.py
├── requirements.txt
└── README.md
```

---

## ⚙ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/harshithav-sys/Urban-Heat-Mitigation.git
```

### 2️⃣ Navigate to the project folder

```bash
cd Urban-Heat-Mitigation
```

### 3️⃣ Install required dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Download NLTK resources

Run Python and execute:

```python
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('vader_lexicon')
```

---

## ▶ Running the Application

Run the Flask app:

```bash
python app.py
```

Then open in your browser:

```
http://127.0.0.1:5000
```

---

## 📊 Example Output

The application provides:

* Sentiment analysis results
* Topic insights
* Word cloud visualization
* Green recommendations for sustainable practices

---

## 🌍 Future Improvements

* Advanced NLP models for deeper insights
* Real-time environmental data integration
* Dashboard with interactive visualizations
* Deployment to cloud platforms

---

## 👩‍💻 Author

Harshitha V

---

## 📜 License

This project is created for educational and research purposes.
