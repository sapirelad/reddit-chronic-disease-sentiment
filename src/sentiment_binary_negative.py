import json
import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.utils import resample

CUSTOM_STOPWORDS = ["im", "ive", "dont", "doesnt", "didnt", "cant", "wont", "youre", "theyre", "thats", "whats"]

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    tokens = text.split()
    tokens = [t for t in tokens if t not in CUSTOM_STOPWORDS]
    return " ".join(tokens)

with open("../data/reddit_posts_full.json", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)

df["clean_text_final"] = df["clean_text"].apply(clean_text)

df["target"] = df["sentiment"].apply(lambda x: "negative" if x == "negative" else "not_negative")

df_neg = df[df["target"] == "negative"]
df_notneg = df[df["target"] == "not_negative"]

df_neg_oversampled = resample(df_neg, replace=True, n_samples=len(df_notneg), random_state=42)

df_balanced = pd.concat([df_notneg, df_neg_oversampled])

print("📊 התפלגות לאחר איזון:")
print(df_balanced["target"].value_counts())

X = df_balanced["clean_text_final"]
y = df_balanced["target"]

X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

vectorizer = TfidfVectorizer(stop_words="english", max_features=3000, ngram_range=(1,2))
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train_tfidf, y_train)
y_pred = model.predict(X_test_tfidf)

print("\n📈 תוצאות המודל לאחר oversampling:\n")
print(classification_report(y_test, y_pred))
print("טבלת בלבול:")
print(confusion_matrix(y_test, y_pred))
