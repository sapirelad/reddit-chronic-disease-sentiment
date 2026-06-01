import praw, os, json
from datetime import datetime

print("Collecting posts from Reddit...")

reddit = praw.Reddit(
    client_id="GVRhw_YvTn8pUSc4AD0rVw",
    client_secret="mOG-zawFEcuCC_fMg-4TOM6O_wF1tw",
    user_agent="data-collector by /u/InterestingCut2284"
)

subreddits = ["arthritis", "rheumatoid", "ChronicIllness"]
limit = 500
total = 0

posts = []

for sub in subreddits:
    for post in reddit.subreddit(sub).hot(limit=limit):
        posts.append({
            "subreddit": sub,
            "title": post.title,
            "text": post.selftext
        })
        total += 1

# שמירה ל־data/reddit_posts.json
os.makedirs("../data", exist_ok=True)
with open("../data/reddit_posts.json", "w", encoding="utf-8") as f:
    json.dump(posts, f, ensure_ascii=False, indent=2)

print(f"✅ Data saved to ../data/reddit_posts.json ({total} posts)")
