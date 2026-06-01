import json
import os
import re
from spellchecker import SpellChecker

spell = SpellChecker()


CUSTOM_STOPWORDS = ["im", "ive", "dont", "doesnt", "didnt", "cant", "wont", "youre", "theyre", "thats", "whats"]

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    tokens = text.split()
    cleaned_tokens = [t for t in tokens if t not in CUSTOM_STOPWORDS]
    return cleaned_tokens

with open("../data/reddit_posts.json", encoding="utf-8") as f:
    all_data = json.load(f)

cleaned_posts = []

for post in all_data:
    text = f"{post['title']} {post['text']}".strip()
    tokens = clean_text(text)
    misspelled = spell.unknown(tokens)
    misspelled_count = len(misspelled)

    cleaned_posts.append({
        "subreddit": post.get("subreddit", ""),
        "title": post["title"],
        "text": post["text"],
        "clean_text": " ".join(tokens),
        "misspelled_count": misspelled_count
    })

os.makedirs("../data", exist_ok=True)

with open("../data/reddit_posts_cleaned.json", "w", encoding="utf-8") as f:
    json.dump(cleaned_posts, f, ensure_ascii=False, indent=2)

print("✅ ניקוי טקסט + איתור מילים שגויות הושלם (pyspellchecker)")
