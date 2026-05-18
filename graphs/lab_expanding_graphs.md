# CS 108 Lab — Expanding Graphs: Exploring Connected Knowledge

**Name:** _______________________________ **Date:** _____________

---

## Submission

> Submit only [OBSERVE] questions. Do not submit [REFLECT]s!!

---

## Overview

The internet is not a collection of documents — it is a collection of
*relationships*. Every film leads to its cast. Every cast member leads to
other films. Every musician is connected to bandmates, influences, and
collaborators. Every concept in human knowledge is linked to other concepts
by a web of typed, labeled relationships stretching back centuries.

In this lab you will build three tools that let you navigate those
relationships directly, one click at a time. Each tool uses a different
knowledge source and a different definition of "connection" — but all
three share the same interaction model: start with a seed, expand outward,
follow what surprises you.

1. **Movie/TV Graph** — cast and crew connections via The Movie Database (TMDB)
2. **Music Artist Graph** — artist relationships via MusicBrainz (no key needed)
3. **Wikidata Entity Graph** — structured knowledge relationships via Wikidata

All three run entirely in the browser. Open each HTML file directly:

```
open movie_graph.html
open music_graph.html
open wikidata_graph.html
```

---

## Part 1: Movie / TV Connection Graph

### Background

The **six degrees of Kevin Bacon** game is based on a real phenomenon: the
Hollywood cast network is surprisingly small and tightly connected. Any two
actors can typically be linked through fewer than six shared films. This is
a property of **small-world networks** — graphs where most nodes are not
directly connected, but can be reached in a small number of steps through
a handful of highly-connected hubs.

This tool uses **The Movie Database (TMDB)**, the largest open movie
database in the world. Each film expands to its top cast members; each
cast member expands to their most popular films. The graph is
**bipartite** — edges only connect films to people, never film-to-film
or person-to-person directly.

### Setup

This model requires a free TMDB API key.

1. Go to [themoviedb.org/signup](https://www.themoviedb.org/signup) and
   create a free account (takes about 60 seconds)
2. Under your account settings → API, request an API key (choose Developer)
3. Copy the **v3 API key** and paste it into the key field at the top of
   the page, then click **Save**

Your key is saved in your browser's local storage — you only need to
enter it once.

### The Tool

Open `movie_graph.html`. Paste your API key, enter any film or actor name,
and click **Start**. The tool fetches the top cast of the seed film
(or top credits of the seed actor) and draws the initial graph. Click any
node to see details. Click **+ Expand this node** to grow the graph from
that point.

**[OBSERVE1]** Start with any film you have seen recently. After the initial
graph loads, identify the actor node with the most connections (the most
films linked to them in the graph so far). Expand that actor. How many new
films appear? Name two films you did not expect to be connected to your
starting point.

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE2]** Pick two films you would consider completely unrelated —
different genres, different eras, different countries if possible. Start
with one, expand outward two or three times, then look for the other.
How many hops separated them? Describe the connecting path: Film A →
Person X → Film B → Person Y → Film C…

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE3]** Look at the sidebar when a film node is selected. The TMDB
rating and overview appear. Find the highest-rated film in your graph and
the lowest-rated film. Are they connected directly (sharing a cast member),
or are they in different parts of the graph?

&nbsp;

&nbsp;

**[REFLECT]** The graph only shows the top 8 cast members per film and the
top 6 film credits per person. What kinds of people are systematically
excluded by this cutoff? What would the graph look like if you used
directors instead of cast members as the connecting nodes?

&nbsp;

&nbsp;

---

## Part 2: Music Artist Graph

### Background

**MusicBrainz** is a community-maintained open music encyclopedia — think
Wikipedia, but exclusively for music metadata. It stores not just artist
names and albums, but *relationships* between artists: who was a member
of which band, who influenced whom, who collaborated with whom, who is
a tribute act for whom.

These relationships are typed and directional. "Influenced by" is
different from "member of band" is different from "collaboration." This
richness makes the MusicBrainz graph semantically meaningful in a way that
simple co-occurrence graphs are not — each edge tells you *how* two artists
are connected, not just *that* they are.

No API key is required. MusicBrainz is fully public. The tool includes a
150ms delay between requests to be a polite API citizen.

### The Tool

Open `music_graph.html`. Enter any artist name and click **Start**.
The initial graph shows the seed artist and all their direct
MusicBrainz relationships. Node color encodes genre (orange = rock,
pink = pop, purple = electronic, etc.). Click any node to see its full
metadata; expand to grow the graph further.

**[OBSERVE4]** Start with a band you know well. Look at the relationship
types shown in the sidebar when you click the seed node. List all the
distinct relationship types that appear. Which type is most common?

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE5]** Expand two or three nodes outward from your seed artist.
Do you notice any **genre clusters** forming — groups of nodes with
similar colors that are densely connected to each other but sparsely
connected to the rest of the graph? Describe one cluster you can identify.

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE6]** Find a node connected to your seed by an **"influenced by"**
edge. How much older is that artist than your seed (use the "Active" field
in the sidebar)? Expand the influence node — does it connect to any other
artists you recognize from a different genre entirely?

&nbsp;

&nbsp;

**[REFLECT]** MusicBrainz is maintained by volunteers who add and edit
relationships manually. What kinds of artists or musical traditions are
likely to be underrepresented or have sparse relationship data? What does
that say about whose musical history gets preserved in structured form?

&nbsp;

&nbsp;

---

## Part 3: Wikidata Entity Graph

### Background

**Wikidata** is the structured data backbone of Wikipedia. Where Wikipedia
stores knowledge as prose, Wikidata stores it as **triples**: subject →
property → value. For example:

```
Marie Curie → educated at → University of Paris
Marie Curie → field of work → chemistry
Marie Curie → award received → Nobel Prize in Physics
Nobel Prize in Physics → instance of → Nobel Prize
```

Every entity has a **QID** (like `Q7186` for Marie Curie) and potentially
hundreds of typed property-value pairs. When a value is itself a Wikidata
entity, it can be clicked to expand the graph further. This creates an
infinitely traversable knowledge graph covering every person, place,
concept, and work that Wikipedia covers — but with explicit, labeled
relationships instead of hyperlinks.

The **Properties** dropdown lets you choose how many property types to
fetch: *Core* is fast (9 properties), *Rich* covers ~30 of the most
interesting ones.

### The Tool

Open `wikidata_graph.html`. Enter any person, place, concept, or creative
work and click **Start**. The graph appears with the seed entity at center
and its directly connected entities as nodes. Click any node to see its
full property list in the sidebar. Click any property value that is
highlighted in green to jump to that entity; click **+ Expand** to pull
all of its connections into the graph.

**[OBSERVE7]** Start with a scientist or historical figure. After the
initial graph loads, look at the sidebar properties. List three properties
and their values that you find most surprising or that you did not already
know. For each one, note what type of value it is (another entity, a date,
a string).

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE8]** Expand two nodes outward from your seed. Find an entity that
appears as a neighbor of *two different nodes* in the graph — a shared
connection. What is that shared entity? What does it reveal about the
relationship between the two nodes it connects?

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE9]** Try starting with an abstract concept rather than a person —
try `photosynthesis`, `democracy`, `jazz`, or `black hole`. How does the
graph structure differ from a person-seed graph? Are the relationships more
hierarchical (chains of `subclass of`) or more lateral (many different
property types)?

&nbsp;

&nbsp;

**[REFLECT]** Wikidata relationships are added by human editors and reflect
editorial choices about what is worth linking. A scientist's "field of work"
is linked; their religious beliefs typically are not. A film's director is
linked; its cinematographer often is not. What political or cultural
assumptions are encoded in which relationships Wikidata chooses to
represent — and which it leaves out?

&nbsp;

&nbsp;

---

*CS 108 — The Art and Practice of Computer Science | Walla Walla University*
