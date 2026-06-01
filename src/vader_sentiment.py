import json
import os
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

print("📂 Running from:", os.getcwd())

with open("../data/reddit_posts_full.json", encoding="utf-8") as f:
    data = json.load(f)

analyzer = SentimentIntensityAnalyzer()

for post in data:
    score = analyzer.polarity_scores(post["clean_text"])
    post["vader_score"] = score["compound"]

os.makedirs("../data", exist_ok=True)
with open("../data/reddit_posts_vader.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ ניתוח רגשות עם VADER הושלם (ללא NLTK)")
