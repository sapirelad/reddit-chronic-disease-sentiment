import json

TOPIC_KEYWORDS = {
    "pain": ["pain", "hurt", "flare", "stiff", "joint"],
    "medication": ["medicine", "medication", "pill", "treatment", "enbrel", "methotrexate"],
    "doctor": ["doctor", "rheumatologist", "appointment"],
    "daily_life": ["work", "family", "walk", "sleep", "kids"],
    "emotional": ["depressed", "anxious", "angry", "tired", "frustrated"]
}

def classify_topic(text):
    for topic, keywords in TOPIC_KEYWORDS.items():
        if any(word in text for word in keywords):
            return topic
    return "other"

with open("../data/reddit_posts_cleaned.json", encoding="utf-8") as f:
    data = json.load(f)


for post in data:
    post["topic"] = classify_topic(post["clean_text"])

with open("../data/reddit_posts_with_topics.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ תיוג נושאים נוסף. נשמר בקובץ reddit_posts_with_topics.json")
