import json
from textblob import TextBlob

with open("../data/reddit_posts_with_topics.json", encoding="utf-8") as f:
    data = json.load(f)

for post in data:
    blob = TextBlob(post["clean_text"])
    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity
    sentiment = (
        "positive" if polarity > 0.1 else
        "negative" if polarity < -0.1 else
        "neutral"
    )

    post["polarity"] = polarity
    post["subjectivity"] = subjectivity
    post["sentiment"] = sentiment

# שמירה
with open("../data/reddit_posts_full.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ ניתוח רגשות הושלם. נשמר בקובץ reddit_posts_full.json")
