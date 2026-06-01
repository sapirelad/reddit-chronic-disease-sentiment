import json
import pandas as pd
import matplotlib.pyplot as plt
import os

# קריאה מהקובץ
with open("../data/reddit_posts_full.json", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)

# בדיקה שהשדות קיימים
assert "topic" in df.columns and "polarity" in df.columns, "Missing required fields"

# חישוב ממוצע polarity לכל נושא
topic_sentiment = df.groupby("topic")["polarity"].mean().sort_values()

# הדפסה
print("📊 Average Sentiment by Topic:")
print(topic_sentiment)

# תיקיית תוצאה
os.makedirs("../results", exist_ok=True)

# גרף
plt.figure(figsize=(10,5))
topic_sentiment.plot(kind='barh', color='salmon')
plt.xlabel("Average Sentiment (Polarity)")
plt.title("Sentiment by Topic")
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig("../results/sentiment_by_topic.png")  # ⬅ שומר את הגרף
plt.close()
