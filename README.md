# Reddit Sentiment Analysis — Chronic Disease Patient Communities

An end-to-end NLP pipeline that collects, cleans, and analyzes Reddit posts from arthritis-related communities to uncover emotional patterns, topic trends, and train a sentiment classifier.

**M.Sc. Data Science — Text Mining Final Project, HIT**
*Sapir Elad*

---

## Motivation

Patients with chronic conditions like rheumatoid arthritis often turn to online communities to share experiences and seek support. Mining these discussions at scale offers a unique window into the emotional burden of illness — insights that could help clinicians and researchers better understand patient-reported outcomes.

---

## Dataset

- **Source**: Reddit posts collected via [PRAW](https://praw.readthedocs.io/) from arthritis-related subreddits
- **Format**: JSON (title + body text per post)
- **Size**: Several hundred posts spanning multiple topics (pain management, medication, diagnosis, emotional support)
- **Note**: Raw data is not committed to this repo. Re-collect using `src/reddit_collector.py` with your own Reddit API credentials.

---

## Methods

### Pipeline Overview

```
reddit_collector.py → text_cleaner.py → topic_classifier.py
        ↓
sentiment_analysis.py + vader_sentiment.py
        ↓
Visualizations + sentiment_binary_negative.py → Classifier
        ↓
final_report.py → reddit_report.xlsx
```

### Key Steps

| Stage | Approach |
|---|---|
| Collection | PRAW API — subreddit posts (title + selftext) |
| Cleaning | Lowercasing, punctuation removal, stopword filtering, spell-check |
| Topic classification | Rule-based keyword matching (pain, medication, emotional support, diagnosis) |
| Sentiment scoring | TextBlob polarity + VADER compound score |
| Classification | Logistic Regression — binary (negative vs. not-negative) |
| Reporting | Excel summary + visualizations |

---

## Results

- **Classifier accuracy**: ~96% (Logistic Regression, binary sentiment)
- Posts about emotional experiences are significantly more negative on average
- Positive posts concentrate around gratitude and reported improvements
- Neutral posts show the highest spelling error rate — suggesting different writing styles
- Topic-level sentiment varies meaningfully across pain management, diagnosis, and support threads

### Visualizations

| Output | Description |
|---|---|
| `wordcloud_positive.png` | Most frequent terms in positive posts |
| `wordcloud_negative.png` | Most frequent terms in negative posts |
| `sentiment_by_topic.png` | Average sentiment score per topic |
| `misspellings_by_sentiment.png` | Misspelling rate by sentiment class |
| `confusion_matrix_binary.png` | Classifier performance |

---

## How to Run

### Requirements

```bash
pip install praw pandas nltk textblob scikit-learn vaderSentiment pyspellchecker matplotlib wordcloud seaborn openpyxl
python -m nltk.downloader stopwords punkt
```

### Steps

1. Add your Reddit API credentials to `src/reddit_collector.py`
2. Run the full pipeline:

```bash
python run_all.py
```

Or run individual scripts in order:

```bash
python src/reddit_collector.py      # Collect posts → data/reddit_posts.json
python src/text_cleaner.py          # Clean text
python src/topic_classifier.py      # Assign topics
python src/sentiment_analysis.py    # TextBlob scoring
python src/vader_sentiment.py       # VADER scoring
python src/sentiment_by_topic.py    # Visualize by topic
python src/wordcloud_by_sentiment.py
python src/misspellings_by_sentiment.py
python src/sentiment_binary_negative.py  # Train classifier
python src/confusion_matrix_plot.py
python src/final_report.py          # Export Excel report
```

---

## Project Structure

```
.
├── run_all.py
├── src/
│   ├── reddit_collector.py
│   ├── text_cleaner.py
│   ├── topic_classifier.py
│   ├── sentiment_analysis.py
│   ├── vader_sentiment.py
│   ├── sentiment_by_topic.py
│   ├── wordcloud_by_sentiment.py
│   ├── misspellings_by_sentiment.py
│   ├── sentiment_binary_negative.py
│   ├── confusion_matrix_plot.py
│   └── final_report.py
├── data/
│   └── reddit_posts.json           # Not committed — re-collect via reddit_collector.py
└── results/
    ├── wordcloud_positive.png
    ├── wordcloud_negative.png
    ├── wordcloud.png
    ├── sentiment_by_topic.png
    ├── misspellings_by_sentiment.png
    ├── confusion_matrix_binary.png
    └── reddit_report.xlsx
```

---

## Tech Stack

- **Data collection**: PRAW (Reddit API)
- **NLP**: NLTK, TextBlob, VADER, pyspellchecker
- **ML**: scikit-learn (Logistic Regression)
- **Visualization**: matplotlib, wordcloud, seaborn
- **Reporting**: pandas, openpyxl
