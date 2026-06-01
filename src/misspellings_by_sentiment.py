import json
import pandas as pd
import matplotlib.pyplot as plt

with open("../data/reddit_posts_full.json", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)

assert "misspelled_count" in df.columns and "sentiment" in df.columns, "Missing fields"

avg_misspellings = df.groupby("sentiment")["misspelled_count"].mean().sort_values()

print("🔍 Average Misspelled Words per Sentiment:")
print(avg_misspellings)

plt.figure(figsize=(8, 5))
avg_misspellings.plot(kind="bar", color="purple", alpha=0.7)
plt.ylabel("Average misspelled words")
plt.title("Misspelled Word Count by Sentiment")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("../results/misspellings_by_sentiment.png")

