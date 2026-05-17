Here are topics that fit the CS 108 vibe and work well in the observation-based format:

**Already in your toolkit (natural extensions)**
- **Computer vision** — edge detection, convolution filters, Sobel/Canny on images with `opencv` or `PIL` + `numpy`. Very visual, same "math produces art" feel as reaction-diffusion.
- **3D graphics from scratch** — ray casting or ray marching in `matplotlib`/`numpy`. Build a renderer that produces an image pixel by pixel. High wow factor.
- **Shader-style effects** — procedural textures (Perlin noise, marble, wood grain) purely from math. Connects to generative art week.

**New territory that fits CS 108's vibe**
- **Network visualization** — generate random graphs with `networkx`, observe how structure emerges from connection rules. Connects to social networks, the internet, contagion.
- **Cellular automata** — Conway's Game of Life and Rule 110. Similar emergence story to reaction-diffusion but simpler code, easier to reason about.
- **Language models from scratch** — build a tiny character-level RNN or n-gram model that generates text. "The model learned to write like Shakespeare" is a strong hook.
- **Fractal geometry** — Mandelbrot set, Julia sets, L-systems. Pure math → infinite visual complexity.
- **Data sonification** — turn a dataset (weather, stock prices, earthquake data) into sound using the sound lab's tools. Bridges data science and audio.
- **Face filters / AR effects** — `mediapipe` + `opencv` for real-time landmark detection and drawing overlays on webcam feed. Students immediately want to play with it.
- **Genetic algorithms** — evolve a population of "creatures" toward a goal. Observation questions write themselves: why did that survive? what got selected out?

**Ones that could be a full week on their own**
- **Physics simulation** — cloth, fluid, or soft-body using `numpy`. More math-heavy but very satisfying.
- **Procedural world generation** — terrain from Perlin noise, biome assignment, rendered as a top-down map. Natural Minecraft connection.
- **Neural style transfer** — apply the "style" of one image to another using a pretrained VGG. Connects to the SD lab conceptually.

The strongest candidates for CS 108 specifically, given your "games & creative coding / AI front and center / 3D & immersive" pillars, are probably **cellular automata** (low floor, deep ceiling), **fractals** (pure math beauty), and **face filters** (instant engagement, real-time feedback). Any of those worth building out?


---

# Music Part 2
- Live audio visualizer — pyaudio + FFT → real-time frequency bars that react to music or mic input. Always gets a reaction.
- Algorithmic music with mido — generate MIDI from rules (scales, randomness, fractals). Students compose by writing code.

# Huh?
- Cellular automata — Conway's Game of Life, then Brian's Brain, then their own rules. Surprisingly deep.


# Daily Dose of Internet
- Live Social Media/Reddit scraper → word cloud — pull recent posts on a topic, visualize frequency. praw + wordcloud.
- Wikipedia graph — pick any topic, follow links N levels deep, draw the graph with networkx. Beautiful and surprising.
- Any other exploring the internet models you can think of

# Math made visual
- Mandelbrot / Julia set explorer — zoom into infinite complexity. Students pick their own color map.
- Fourier drawing machine — draw any shape with rotating circles (epicycles). The math behind MP3, JPEG, MRI. Genuinely magical to watch.
- Strange attractors — Lorenz, Rössler — plot the trajectory, color by speed. Chaos theory in 20 lines.