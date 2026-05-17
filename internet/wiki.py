import requests
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import time

SEED  = "Octopus"   # ← starting article
DEPTH = 2           # 2 = fast, 3 = dramatic (slow)
MAX_LINKS_PER_PAGE = 15   # keeps the graph readable

API     = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "cs108-lab/1.0 (cs108@wallawalla.edu)"}

def get_links(title):
    params = {
        "action": "query", "titles": title,
        "prop": "links", "pllimit": MAX_LINKS_PER_PAGE,
        "plnamespace": 0, "format": "json",
    }
    resp = requests.get(API, params=params, headers=HEADERS, timeout=10)
    if not resp.text.strip():
        print(f"  [warn] empty response for '{title}', skipping")
        return []
    page = next(iter(resp.json()["query"]["pages"].values()))
    return [lnk["title"] for lnk in page.get("links", [])]

G     = nx.DiGraph()
queue = deque([(SEED, 0)])
seen  = {SEED}

while queue:
    title, depth = queue.popleft()
    if depth >= DEPTH:
        continue
    for link in get_links(title):
        G.add_edge(title, link)
        if link not in seen:
            seen.add(link)
            queue.append((link, depth + 1))
    time.sleep(0.1)

print(f"Graph: {G.number_of_nodes()} nodes, {G.number_of_edges()} edges")

plt.figure(figsize=(16, 12))
pos = nx.spring_layout(G, k=0.6, seed=42)

node_size = [300 if n == SEED else 80 for n in G.nodes()]
node_color = ["#e63946" if n == SEED else "#a8dadc" for n in G.nodes()]

nx.draw_networkx(
    G, pos,
    node_size=node_size, node_color=node_color,
    font_size=6, font_color="#1d3557",
    edge_color="#ccc", arrows=True, arrowsize=8,
    with_labels=True,
)
plt.title(f"Wikipedia link graph — '{SEED}' depth {DEPTH}", fontsize=14)
plt.axis("off")
plt.tight_layout()
plt.savefig("wiki_graph.png", dpi=150)
plt.show()
print("Saved wiki_graph.png")