# CS 108 Lab — The Living Map: Geospatial Data and the World Wide Web

**Name:** _______________________________ **Date:** _____________

---

## Submission

> Submit only [OBSERVE] questions. Do not submit [REFLECT]s!!

---

## Overview

Maps have always been political objects. A map is never just geography — it is a claim
about what matters, what is happening, and where power is concentrated.

In this lab you will build four tools that treat the world itself as a data source.
Each model pulls live data from a different corner of the internet and projects it
onto a map. Taken together, they show you the same planet through four very different
lenses: breaking news, cultural knowledge, seismic activity, and online conversation.

You will work with four models:

1. **News Heatmap** — scrape GDELT for live headlines, light up countries by
   news activity, click for the actual stories
2. **WikiGuessr** — a GeoGuessr-style game: read a Wikipedia extract, guess the
   country on a world map
3. **Earthquake Globe** — visualize every earthquake on Earth in the past 24 hours
   (or week, or month) on a spinning D3 globe
4. **Reddit World Map** — scan subreddit titles for country mentions, produce a
   choropleth of which nations dominate the conversation

All four tools run entirely in the browser. No Python, no install, no API keys.

**Open each file directly:**

```
open news_heatmap.html
open wikiguessr.html
open earthquake_globe.html
open reddit_worldmap.html
```

---

## Part 1: News Heatmap

### Background

The **GDELT Project** (Global Database of Events, Language, and Tone) monitors news
media in over 100 languages and publishes a real-time feed of events, articles, and
their geographic origins. It is one of the largest open datasets in the world, updated
every 15 minutes.

In this tool, GDELT's article search API returns up to 250 recent headlines for any
topic. Each article carries a `sourcecountry` field — where it was published. The tool
counts how many articles per country match your topic, then colors the world map
accordingly: dark = few mentions, red = many. Clicking a country shows you the actual
headlines.

The globe spins in real time via D3's orthographic projection. You can drag to rotate
it manually.

### The Tool

Open `news_heatmap.html`. Choose a topic from the dropdown and click **Fetch**.
The globe will color itself as results arrive. Click any highlighted country to see
its headlines in the sidebar.

**[OBSERVE1]** Choose the **War / Conflict** topic. Which three countries light up
brightest? Are they where the fighting is happening, where the news *about* the
fighting is being published, or both? How can you tell?

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE2]** Switch to the **Climate** topic. Which regions are most covered?
Which regions produce almost no articles despite being most vulnerable to climate
change (hint: look at sub-Saharan Africa and Southeast Asia)? What does that gap
suggest about the global news ecosystem?

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE3]** Pick two topics that you would expect to produce very different
geographic patterns. Run both. Describe how the maps differ — not just which
countries are highlighted, but the *shape* of the distribution (concentrated
vs. spread out, northern vs. southern hemisphere, etc.).

&nbsp;

&nbsp;

&nbsp;

**[REFLECT]** GDELT measures where news is *published*, not where events *happen*.
A bombing in a small country covered only by local outlets would appear faint on
the map. A minor political scandal in a major media hub might glow brightly. What
would a truly "fair" news map look like, and is it even possible to build one?

&nbsp;

&nbsp;

---

## Part 2: WikiGuessr

### Background

Wikipedia's API exposes the opening paragraph of any article on request. These
extracts are dense with geographic clues — but also with the place name itself,
which would make the game trivial. The tool automatically **redacts** the article
title and the country name, replacing them with `█████`, so you must reason from
context alone.

The underlying data structure is a curated list of geographically unambiguous
Wikipedia articles (rivers, mountains, cities, deserts) paired with their country
and approximate coordinates. After you guess, the tool reveals the correct answer
by highlighting the target country in gold and dropping a pin at the precise
location.

### The Tool

Open `wikiguessr.html`. Click **New Round** to load a Wikipedia extract in the
sidebar. Read it, click the country you think it describes on the map, then click
**Confirm Guess**. Try to get as high a score as possible over multiple rounds.

**[OBSERVE4]** Play at least five rounds. Record your guesses and results below:

| Round | Article (revealed after) | Your guess | Correct? |
|-------|--------------------------|------------|----------|
| 1     |                          |            |          |
| 2     |                          |            |          |
| 3     |                          |            |          |
| 4     |                          |            |          |
| 5     |                          |            |          |

&nbsp;

**[OBSERVE5]** What kinds of clues in the Wikipedia extract were most useful for
narrowing down the location? List at least three specific types of textual signals
(not just "it mentioned the country name").

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE6]** Find one round where you were confident but wrong. What misled you?
Was it a feature that multiple countries share (climate, river type, historical
period), or something else?

&nbsp;

&nbsp;

**[REFLECT]** Wikipedia articles are written by humans with particular cultural
perspectives. An article about a river in central Africa might emphasize its role
in colonial history, while an article about a river in Europe might emphasize
its role in trade. How might that bias affect what clues are available — and make
some countries easier to guess than others?

&nbsp;

&nbsp;

---

## Part 3: Earthquake Globe

### Background

The **United States Geological Survey (USGS)** publishes a live GeoJSON feed of every
earthquake detected worldwide, updated continuously. At any given moment, the feed
for the past 24 hours typically contains between 50 and 500 events — the Earth is
constantly moving.

The feed includes:

- **Magnitude** (M) — logarithmic scale; M6 releases ~30× the energy of M5
- **Depth** — shallow quakes (< 70 km) tend to cause more surface damage than deep ones
- **Place** — a text description of the location
- **Tsunami flag** — whether a tsunami warning was issued
- **Felt reports** — how many people reported feeling the shaking

Dots on the globe are sized and colored by magnitude. Dots for M≥5 events pulse.
Clicking a dot snaps the globe to that location and shows full details.

### The Tool

Open `earthquake_globe.html`. The past 24 hours of M≥2.5 earthquakes load
automatically. Drag the globe to rotate it; click any dot to see details.
Use the dropdowns to change the time period or minimum magnitude.

**[OBSERVE7]** Look at the globe for 30 seconds without clicking anything. Describe
the *spatial pattern* you see. Where are earthquakes clustered? Do they follow any
obvious geographic lines?

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE8]** Switch to **Past 7 Days** and **All magnitudes**. How many earthquakes
are in the feed? Click the largest-magnitude event in the set. What is its depth?
Is there a tsunami warning? Where is it located?

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE9]** Find a cluster of many small earthquakes close together (often
visible as a dense spray of dots). Click a few of them. Are they all at similar
depths, or do depths vary widely within the cluster? What might a tight cluster at
uniform depth suggest versus a cluster with wildly varying depths?

&nbsp;

&nbsp;

**[REFLECT]** The USGS detects thousands of earthquakes that humans never feel.
What does it mean that we can visualize this in a browser in real time, for free,
with no account required? Name one scientific, one civic, and one commercial use
case for this kind of open public data.

&nbsp;

&nbsp;

---

## Part 4: Reddit World Map

### Background

Most Reddit posts are not explicitly tagged with a location. But language carries
geography: a post titled *"Flooding in Jakarta forces 10,000 to evacuate"* mentions
Indonesia whether or not Indonesia is a formal metadata field. By scanning post
titles for country names and aliases, you can reconstruct a rough map of which
nations dominate any subreddit's attention.

The tool scans three subreddits simultaneously, looks for country mentions using a
lookup table of ~35 countries and their common aliases, and paints a choropleth
map — light blue = rare mentions, red = many mentions. Clicking a country shows
the actual posts that triggered the count, and a bar chart shows which subreddit
contributed the most mentions.

The word strip at the bottom shows the 24 most frequent non-stopword terms across
all fetched posts.

### The Tool

Open `reddit_worldmap.html`. The default subreddits are `r/worldnews`,
`r/news`, and `r/geopolitics`. Click **Map It** to fetch and analyze.

**[OBSERVE10]** With the default subreddits, which country has the most mentions?
Click it — what are the top 2–3 posts driving its count? Do they all cover the
same event, or different ones?

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE11]** Look at the word strip at the bottom. List the five most frequent
words. Do they match the countries that are most highlighted on the map, or is
there a mismatch? Give a specific example of a word in the strip that doesn't
correspond to any highlighted country, and explain why.

&nbsp;

&nbsp;

&nbsp;

**[OBSERVE12]** Replace the three default subreddits with three communities focused
on a specific region or interest — for example `r/europe`, `r/africa`,
`r/southasiasocial`, or `r/LatinAmerica`. How does the map change? Which countries
appear that were invisible before? Which dominant countries from the default
fetch disappear?

&nbsp;

&nbsp;

&nbsp;

**[REFLECT]** The country lookup table has about 35 entries. The world has 195
countries. What systematic bias does this introduce into the map? Which types of
countries are most likely to be undercounted, and why?

&nbsp;

&nbsp;

---

*CS 108 — The Art and Practice of Computer Science | Walla Walla University*