# CS 108 Lab — Daily Dose of Internet: Scraping, Graphs, and the Live Web

**Name:** _______________________________ **Date:** _____________

---

## Submission

> Submit only [OBSERVE] questions. Do not submit [REFLECT]s!!

---

## Overview

The internet is not just a place you visit — it is a data source you can query, traverse,
and visualize. Every Reddit post, every Wikipedia article, every Hacker News upvote is
a number waiting to be turned into a picture.

In this lab you will build five models that reach into the live web and pull something
back:

1. **Reddit Word Cloud** — scrape a subreddit's hot posts, visualize word frequency
2. **Wikipedia Link Graph** — follow links N levels deep, draw the structure
3. **Wikipedia Degrees of Separation** — find the shortest path between any two articles
4. **Hacker News Pulse** — chart score vs. comment count for today's top stories
5. **Subreddit Frequency Race** — compare vocabulary across multiple communities side by side

No API keys required. All five models use only public, anonymous endpoints.

**Install once:**

```bash
uv add requests beautifulsoup4 wordcloud matplotlib networkx
```

---

## Part 1: Reddit Word Cloud

### Background

Reddit exposes a read-only JSON feed for any subreddit at:

```
https://www.reddit.com/r/TOPIC/hot.json
```

No account, no OAuth. You just need to set a `User-Agent` header so Reddit knows
something is making the request. Pull the post titles, strip common words
(**stop words**), and count what is left. The result is a **word cloud**: words that
appear more often are drawn larger.

Word clouds are crude — they discard grammar and context — but they are surprisingly
good at answering the question *"what is this community talking about right now?"*

### The Code

Save as `wordcloud_reddit.py`:

```python
import requests
from wordcloud import WordCloud, STOPWORDS
import matplotlib.pyplot as plt

SUBREDDIT = "technology"          # ← change this
LIMIT     = 50                    # posts to fetch (max 100)
HEADERS   = {"User-Agent": "cs108-lab/1.0"}

url  = f"https://www.reddit.com/r/{SUBREDDIT}/hot.json?limit={LIMIT}"
resp = requests.get(url, headers=HEADERS)
data = resp.json()

titles = [post["data"]["title"] for post in data["data"]["children"]]
text   = " ".join(titles)

extra_stops = {"r", "u", "amp", "x200b", "just", "like", "new", "get"}
stops = STOPWORDS | extra_stops

wc = WordCloud(
    width=1200, height=600,
    background_color="white",
    stopwords=stops,
    max_words=80,
    colormap="plasma",
).generate(text)

plt.figure(figsize=(14, 7))
plt.imshow(wc, interpolation="bilinear")
plt.axis("off")
plt.title(f"r/{SUBREDDIT} — hot right now", fontsize=16)
plt.tight_layout()
plt.savefig("wordcloud.png", dpi=150)
plt.show()
print("Saved wordcloud.png")
```

Run it:

```bash
python wordcloud_reddit.py
```

**[OBSERVE1]** What are the three biggest words in your word cloud? Do they match
what you would have guessed before running the script?

&nbsp;

&nbsp;

**[OBSERVE2]** Change `SUBREDDIT` to a completely different community — try something
like `"cooking"`, `"dataisbeautiful"`, or `"wallawalla"`. Save both images. Do the
vocabularies overlap at all, or do they look like different languages?

&nbsp;

&nbsp;

**[REFLECT]** The word cloud drops the *structure* of language — it cannot tell
that "not good" and "very good" both contain "good". What would you lose and what
would you gain if you counted **two-word phrases** (bigrams) instead of single words?

&nbsp;

&nbsp;

---

## Part 2: Wikipedia Link Graph

### Background

Every Wikipedia article links to other Wikipedia articles. If you follow those links,
then follow *their* links, and keep going, you trace out a web of related concepts.
Visualized as a graph, this structure is often beautiful and always surprising —
topics you thought were unrelated turn out to share many neighbors.

`networkx` is Python's standard graph library. We will use `requests` to hit
Wikipedia's API and `networkx` + `matplotlib` to draw what we find.

**Depth warning:**
- `DEPTH = 2` → fast (~5 seconds, ~20–50 nodes)
- `DEPTH = 3` → slow (~30–60 seconds, ~100–300 nodes)

Start with 2. Try 3 if you want the full picture.

### The Tool

Instead of a static Python plot, this model uses an **interactive browser-based explorer**
built with D3. Open the file `wiki_explorer.html` (included with this lab) directly in
your browser — no Python, no install needed for this part.

```
open wiki_explorer.html       # macOS
start wiki_explorer.html      # Windows
xdg-open wiki_explorer.html   # Linux
```

**What you can do:**

- Type any Wikipedia article name in the seed field and click **Crawl**
- Set depth to **2** (fast, ~5–10 seconds) or **3** (slow, ~30–60 seconds)
- **Click any node** to see its Wikipedia summary, incoming/outgoing link counts, and depth in the panel on the right
- **Click "+ Expand this node"** to grow the graph outward from any leaf node — without re-running the whole crawl
- **Drag nodes** to rearrange the layout
- **Scroll/pinch** to zoom in and out
- Click **↗ Open in Wikipedia** to jump to the actual article

Node colors encode role: blue = seed or expanded, purple = second-level, dark = unexpanded leaf, gold = currently selected.

**[OBSERVE3]** Name two articles that appear in your graph that you would not have
predicted from the seed article. Does the connection make sense in hindsight?

&nbsp;

&nbsp;

**[OBSERVE4]** Change `SEED` to an abstract concept like `"Democracy"` or
`"Entropy"`. How does the graph's shape differ from a concrete noun like `"Octopus"`?
Describe the difference (dense vs. sparse? one cluster vs. many?).

&nbsp;

&nbsp;

**[REFLECT]** The graph you drew is *directed* — an edge from A to B doesn't mean B
links back to A. What would it mean about a Wikipedia article if it had many incoming
edges but few outgoing ones?

&nbsp;

&nbsp;

---

## Part 3: Wikipedia Degrees of Separation

### Background

There is a popular claim that any two Wikipedia articles are connected within a small
number of clicks. This model tests it directly using **breadth-first search (BFS)**:
starting from one article, expand layer by layer until you reach the other.

BFS guarantees the *shortest* path. The number of edges in that path is the
"degrees of separation" between the two articles.

### The Code

Save as `wiki_bfs.py`:

```python
import requests
from collections import deque
import time

API     = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "cs108-lab/1.0 (cs108@wallawalla.edu)"}

START  = "Walla Walla, Washington"
TARGET = "Ancient Rome"
MAX_LINKS = 20       # links to follow per page
MAX_DEPTH = 5        # give up after this many hops

def get_links(title):
    params = {
        "action": "query", "titles": title,
        "prop": "links", "pllimit": MAX_LINKS,
        "plnamespace": 0, "format": "json",
    }
    resp = requests.get(API, params=params, headers=HEADERS, timeout=10)
    if not resp.text.strip():
        print(f"  [warn] empty response for '{title}', skipping")
        return []
    page = next(iter(resp.json()["query"]["pages"].values()))
    return [lnk["title"] for lnk in page.get("links", [])]

# BFS: each entry is (current_title, path_so_far)
queue   = deque([(START, [START])])
visited = {START}

while queue:
    current, path = queue.popleft()
    if len(path) > MAX_DEPTH:
        print(f"Gave up — no path within {MAX_DEPTH} hops.")
        break

    print(f"Exploring: {current}  (depth {len(path)})")
    time.sleep(0.1)

    for link in get_links(current):
        if link == TARGET:
            full_path = path + [link]
            print(f"\nFound in {len(full_path)-1} hop(s):")
            for i, step in enumerate(full_path):
                print(f"  {'→ ' * i}{step}")
            exit()

        if link not in visited:
            visited.add(link)
            queue.append((link, path + [link]))

print("No path found.")
```

Run it:

```bash
python wiki_bfs.py
```

**[OBSERVE5]** How many hops did BFS find between your two articles? Write out
the full path:

&nbsp;

&nbsp;

**[OBSERVE6]** Change `START` and `TARGET` to two topics you personally find
unrelated — try a local place and an ancient civilization, or a sport and a
scientific concept. How many hops? Is the connecting article surprising?

&nbsp;

&nbsp;

**[REFLECT]** BFS explores articles in order of distance from the start.
What would change — in the path found and in the time taken — if you used
depth-first search instead?

&nbsp;

&nbsp;

---

## Part 4: Hacker News Pulse

### Background

Hacker News (HN) is a tech news aggregator. Its API is completely open and returns
clean JSON. Each story has a **score** (upvotes) and a **comment count** — two
independent signals. A story with high score but few comments might be
beautiful or fascinating but not controversial. A story with many comments but low
score might be contentious.

Plotting score vs. comments as a scatter plot reveals this structure at a glance.

### The Code

Save as `hn_pulse.py`:

```python
import requests
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe

TOP_N = 30   # stories to fetch

# Fetch top story IDs
ids    = requests.get("https://hacker-news.firebaseio.com/v0/topstories.json").json()
ids    = ids[:TOP_N]

stories = []
for sid in ids:
    item = requests.get(f"https://hacker-news.firebaseio.com/v0/item/{sid}.json").json()
    if item and item.get("type") == "story":
        stories.append({
            "title":    item.get("title", "")[:40],
            "score":    item.get("score", 0),
            "comments": item.get("descendants", 0),
        })

scores   = [s["score"]    for s in stories]
comments = [s["comments"] for s in stories]
titles   = [s["title"]    for s in stories]

fig, ax = plt.subplots(figsize=(12, 7))
sc = ax.scatter(scores, comments, s=80, c=scores, cmap="viridis",
                edgecolors="k", linewidths=0.4, zorder=3)

# Label the most-discussed and highest-scored
top_idx = sorted(range(len(stories)),
                 key=lambda i: comments[i] + scores[i],
                 reverse=True)[:6]
for i in top_idx:
    ax.annotate(
        titles[i], (scores[i], comments[i]),
        fontsize=7, xytext=(6, 4), textcoords="offset points",
        path_effects=[pe.withStroke(linewidth=2, foreground="white")],
    )

ax.axline((0, 0), slope=1, color="gray", lw=0.8, ls="--", label="score = comments")
plt.colorbar(sc, label="Score")
ax.set_xlabel("Score (upvotes)")
ax.set_ylabel("Comment count")
ax.set_title(f"Hacker News — top {TOP_N} stories right now", fontsize=14)
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig("hn_pulse.png", dpi=150)
plt.show()
print("Saved hn_pulse.png")
```

Run it:

```bash
python hn_pulse.py
```

**[OBSERVE7]** Find a story that is far above the dashed diagonal line (many more
comments than its score would predict). Read its title. What kind of story tends
to generate this pattern?

&nbsp;

&nbsp;

**[OBSERVE8]** Find a story that is far below the diagonal (high score, few
comments). What kind of content produces that pattern?

&nbsp;

&nbsp;

**[REFLECT]** Score and comment count are both proxies for "importance." Do they
measure the same thing? Can you think of a story type where the two signals would
point in opposite directions?

&nbsp;

&nbsp;

---

## Part 5: Subreddit Frequency Race

### Background

Different communities on Reddit have different vocabularies. A word that dominates
`r/science` might never appear in `r/gaming`. By scraping several subreddits and
counting word frequencies in each, you can draw a **grouped bar chart** that shows
which words are community-specific and which ones cross all boundaries.

This is a simple form of **comparative corpus analysis** — the same technique
linguists use to study how language differs across time, region, and culture.

### The Code

Save as `subreddit_race.py`:

```python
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
```

Run it:

```bash
python subreddit_race.py
```

**[OBSERVE9]** Which word appears most unevenly across your three communities —
dominant in one subreddit but nearly absent in the others? What does that word
reveal about that community's preoccupations?

&nbsp;

&nbsp;

**[OBSERVE10]** Replace `SUBREDDITS` with three communities you find personally
interesting. Pick at least one non-English or very niche subreddit. Does the
chart still work? What happens to the stop-word filter when the posts are in
another language?

&nbsp;

&nbsp;

**[REFLECT]** This model measures *what words appear*, not *how those words are
used*. Two subreddits could share the word "government" — one using it admiringly,
one critically. What technique or data source would you need to capture that
difference?

&nbsp;

&nbsp;

---

*CS 108 — The Art and Practice of Computer Science | Walla Walla University*