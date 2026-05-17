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