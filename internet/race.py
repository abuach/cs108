import requests
from collections import Counter
import re
import matplotlib.pyplot as plt
import numpy as np

SUBREDDITS = ["technology", "science", "gaming"]   # ← customize freely
TOP_WORDS  = 12    # words to compare
LIMIT      = 50    # posts per subreddit
HEADERS    = {"User-Agent": "cs108-lab/1.0"}

STOPWORDS = {
    "the","a","an","and","or","but","in","on","of","to","is","it",
    "for","with","that","this","be","are","was","has","not","by",
    "at","from","as","have","you","they","we","he","she","i",
    "r","u","amp","just","get","new","like","more","how","your",
    "about","will","also","can","its","all","been","would","their",
    "do","so","if","out","one","up","what","no","than","my","into",
}

def fetch_words(subreddit):
    url  = f"https://www.reddit.com/r/{subreddit}/hot.json?limit={LIMIT}"
    resp = requests.get(url, headers=HEADERS)
    posts = resp.json()["data"]["children"]
    titles = " ".join(p["data"]["title"] for p in posts).lower()
    words  = re.findall(r"\b[a-z]{4,}\b", titles)
    return Counter(w for w in words if w not in STOPWORDS)

counters = {sub: fetch_words(sub) for sub in SUBREDDITS}

# Union of top words across all subreddits
all_words = Counter()
for c in counters.values():
    all_words.update(c)
top_words = [w for w, _ in all_words.most_common(TOP_WORDS)]

x     = np.arange(len(top_words))
width = 0.8 / len(SUBREDDITS)
fig, ax = plt.subplots(figsize=(14, 6))

colors = ["#e63946", "#2a9d8f", "#e9c46a", "#264653"]
for i, sub in enumerate(SUBREDDITS):
    counts = [counters[sub].get(w, 0) for w in top_words]
    ax.bar(x + i * width, counts, width, label=f"r/{sub}",
           color=colors[i % len(colors)], edgecolor="white")

ax.set_xticks(x + width * (len(SUBREDDITS) - 1) / 2)
ax.set_xticklabels(top_words, rotation=30, ha="right")
ax.set_ylabel("Frequency in hot titles")
ax.set_title("Word frequency across subreddits", fontsize=14)
ax.legend()
plt.tight_layout()
plt.savefig("subreddit_race.png", dpi=150)
plt.show()
print("Saved subreddit_race.png")