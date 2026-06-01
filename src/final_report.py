import json
import pandas as pd
import os

with open("data/reddit_posts_full.json", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)

columns_to_include = [
    "subreddit", "title", "text", "clean_text",
    "misspelled_count", "topic", "sentiment", "polarity", "subjectivity"
]

columns_to_include = [col for col in columns_to_include if col in df.columns]

df_report = df[columns_to_include]

os.makedirs("results", exist_ok=True)

output_path = "results/reddit_report.xlsx"
df_report.to_excel(output_path, index=False)

print(f"✅ דו\"ח סופי נוצר בהצלחה: {output_path}")
