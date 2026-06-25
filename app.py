from flask import Flask, render_template, request
from transformers import pipeline
from pymongo import MongoClient

app = Flask(__name__)
#Load AI sentiment model 
sentiment_model = pipeline("sentiment-analysis")
#MongoDB connection 
try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["sentiment_db"]
    collection = db["reviews"]
except:
    collection = None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():

    text = request.form.get("review")
    if not text:
        return render_template("index.html")


    result = sentiment_model(text)[0]

    if result["label"] == "POSITIVE":
        sentiment = "Positive😊"
    else:
        sentiment = "Negative😢"

    score = round(result["score"] * 100, 2)

    return render_template("index.html", result=sentiment, score=score)

if __name__ == "__main__":
    app.run(host="127.0.0.1",port=5000, debug=True)
    