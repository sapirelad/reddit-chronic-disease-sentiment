import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt
import os

with open("../data/reddit_posts_full.json", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)
df["target"] = df["sentiment"].apply(lambda x: "negative" if x == "negative" else "not_negative")

sample_df = df.sample(n=1000, random_state=42) if len(df) > 1000 else df
X = sample_df["clean_text"]
y = sample_df["target"]

X_train, X_test, y_train, y_test = train_test_split(X, y, stratify=y, test_size=0.2, random_state=42)

vectorizer = TfidfVectorizer(stop_words="english", max_features=3000)
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train_vec, y_train)
y_pred = model.predict(X_test_vec)

cm = confusion_matrix(y_test, y_pred, labels=["negative", "not_negative"])
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap="YlOrBr", xticklabels=["negative", "not_negative"], yticklabels=["negative", "not_negative"])
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix – Binary Sentiment Model")
plt.tight_layout()

os.makedirs("../results", exist_ok=True)
plt.savefig("../results/confusion_matrix_binary.png")
plt.close()
