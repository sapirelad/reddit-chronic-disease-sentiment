import json
import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import os

with open("../data/reddit_posts_full.json", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)

os.makedirs("../results", exist_ok=True)


def generate_wordcloud(text, sentiment_label):
    wordcloud = WordCloud(
        width=800, height=400,
        background_color='white',
        colormap='Reds' if sentiment_label == "negative" else 'Greens'
    ).generate(text)

    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title(f"WordCloud for {sentiment_label} posts")
    plt.tight_layout()
    plt.savefig(f"../results/wordcloud_{sentiment_label}.png")
    plt.close()


for sentiment in ["positive", "negative"]:
    filtered = df[df["sentiment"] == sentiment]

    sample_texts = (
        filtered["clean_text"].dropna().sample(n=500, random_state=42)
        if len(filtered) > 500 else filtered["clean_text"].dropna()
    )

    text = " ".join(sample_texts)
    generate_wordcloud(text, sentiment)

print("✅ נוצרו WordClouds לפי רגש. שמורים בתיקייה results/")
