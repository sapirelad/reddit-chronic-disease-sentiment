import subprocess
import os

steps = [
    "reddit_collector.py",
    "text_cleaner.py",
    "topic_classifier.py",
    "sentiment_analysis.py",
    "vader_sentiment.py",
    "sentiment_by_topic.py",
    "wordcloud_by_sentiment.py",
    "misspellings_by_sentiment.py",
    "confusion_matrix_plot.py",
    "sentiment_binary_negative.py",
    "final_report.py"
]

print("🚀 Starting full project pipeline...\n")

for step in steps:
    script_path = os.path.join("src", step)
    print(f"▶️ Running: {step}")
    result = subprocess.run(["python3", script_path])

    if result.returncode != 0:
        print(f"❌ Failed at: {step} – check for errors.")
        break
    print(f"✅ Finished: {step}\n")

print("🎉 All steps completed successfully (if no errors above).")
