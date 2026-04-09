---
marp: true
theme: default
paginate: true
backgroundColor: #1e1e2e
color: #cdd6f4
style: |
  section {
    font-family: 'Segoe UI', sans-serif;
    padding: 50px 60px;
  }
  h1 {
    color: #cba6f7;
    font-size: 2em;
    border-bottom: 3px solid #cba6f7;
    padding-bottom: 10px;
  }
  section.lead h1 {
    font-size: 2.8em;
    text-align: center;
    border: none;
  }
  section.question {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
  }
  section.question h1 {
    border: none;
    color: #f9e2af;
  }
  section.question .prompt {
    font-size: 1.4em;
    margin-top: 20px;
    font-weight: bold;
    color: #f9e2af;
  }
    h2 {
    color: #89b4fa;
    font-size: 1.5em;
  }
  code {
    background: #313244;
    border-radius: 6px;
    padding: 2px 6px;
  }
  pre {
    background: #313244;
    border-left: 4px solid #cba6f7;
    border-radius: 8px;
    padding: 20px;
  }
  pre code {
    background: transparent;
    padding: 0;
    color: #cdd6f4;
    font-size: 0.85em;
  }
  .highlight {
    color: #a6e3a1;
    font-weight: bold;
  }
  section.lead h1 {
    font-size: 2.8em;
    text-align: center;
    border: none;
  }
  section.lead p {
    text-align: center;
    font-size: 1.2em;
    color: #89b4fa;
  }
  ul li {
    margin-bottom: 10px;
    line-height: 1.5;
  }
  .two-col {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 30px;
  }
  .box {
    background: #313244;
    border-radius: 10px;
    padding: 20px;
  }
  .callout {
    background: #45475a;
    border-left: 4px solid #f38ba8;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
  }
    .hljs-string, .hljs-doctag {
    color: #86efac;
  }
  .hljs-number, .hljs-literal {
    color: #fbbf24;
  }
  .hljs-keyword, .hljs-built_in {
    color: #c084fc;
  }
  .hljs-comment {
    color: #64748b;
    font-style: italic;
  }
  .hljs-title, .hljs-attr {
    color: #38bdf8;
  }
  table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
  }
  th {
    background: #cba6f7;
    color: #1e1e2e;
    font-weight: bold;
    padding: 10px 16px;
    text-align: left;
  }
  td {
    background: #313244;
    color: #cdd6f4;
    padding: 9px 16px;
    border-bottom: 1px solid #45475a;
  }
  tr:last-child td {
    border-bottom: none;
  }
  tr:nth-child(even) td {
    background: #3b3d52;
  }
  blockquote {
    background: #45475a;
    border-left: 4px solid #f38ba8;
    border-radius: 6px;
    padding: 15px 20px;
    margin-top: 20px;
    color: #cdd6f4;
  }
  blockquote p {
    margin: 0;
  }
---

<!-- _class: lead -->

# CPTR108 Portfolio Building

### Software Engineering • Open Source • Career Readiness

---

<!-- _class: question -->

# Why do portfolios matter?

Resumes already exist.  
Companies already interview you.

<div class="prompt">
So why do we need portfolios at all? 🤔
</div>

---

# Why Portfolios Matter

- Resumes tell → portfolios **show**
- Demonstrates:
  - Technical ability
  - Problem-solving
  - Communication

**Especially important when!**
- You lack experience
- You're switching fields
- You're competing with strong candidates

---

<!-- _class: question -->

# What actually *is* a portfolio?

Is it just a GitHub?

Is it a website?

<div class="prompt">
What counts as a portfolio?
</div>

---

# What Is a Portfolio?

A **curated collection of work** that demonstrates:

- Skills
- Growth
- Interests
- Impact

Includes:
- Projects
- Code
- Documentation
- Contributions

---

<!-- _class: question -->

# Resume vs portfolio — what's the difference?

If both exist…

<div class="prompt">
What does a portfolio do that a resume cannot?
</div>

---

# Portfolio vs Resume

| Resume | Portfolio |
|------|--------|
| Summary | Evidence |
| Static | Dynamic |
| Claims skills | Proves skills |
| Concise | Extensive |

---

<!-- _class: question -->

# What are employers actually looking for?

Imagine you're hiring.

You see 100 applicants.

<div class="prompt">
What signals would matter most to you?
</div>

---

# What Employers Look For

- Can you **build real things**?
- Can you **finish projects**?
- Can you **write readable code**?
- Can you **collaborate**?
- Can you **communicate your work**?

---

<!-- _class: question -->

# What should go in a portfolio?

You can’t include everything.

<div class="prompt">
So what *should* you include?
</div>

---

# Portfolio Components

- 3–5 high-quality projects
- GitHub
- Optional: personal website
- Open source contributions!!!
- Clear documentation

---

<!-- _class: question -->

# More projects = better?

20 projects vs 3 projects.

<div class="prompt">
Which is more impressive?
</div>

---

# Signal vs Noise

👎 20 weak projects  
👍 3 strong projects  

Focus on:
- Depth > breadth
- Completion > ideas

---

<!-- _class: question -->

# What makes a project “good”?

Lots of students build projects.

<div class="prompt">
Why are some impressive and others forgettable?
</div>

---

# What Makes a Project Good

- Solves a real problem
- Clear scope
- Actually works end-to-end! Demo!
- Well documented
- Shows intentional decisions

---

<!-- _class: question -->

# Is a README really that important?

Be honest…

<div class="prompt">
How often do you actually read READMEs?
</div>

---

# The README Is Everything

Your README answers:
- What is this?
- Why does it exist?
- How do I run it?
- What did you learn?

---

<!-- _class: question -->

# What does good code *look like*?

You can’t just say “clean code.”

<div class="prompt">
What signals quality to a reviewer?
</div>

---

# Code Quality Matters

- Clear structure
- Good naming
- Minimal but useful comments
- Consistent style

---

<!-- _class: question -->

# Is GitHub just a place to dump code?

Most students treat it that way.

<div class="prompt">
What does a *good* GitHub profile look like?
</div>

---

# GitHub Best Practices

- Meaningful commits
- Organized repos
- Pin best work
- No clutter

---

<!-- _class: question -->

# Should you build a personal website?

It’s extra work.

<div class="prompt">
Is it actually worth it?
</div>

---

# Portfolio Website

Benefits:
- Central hub
- Personal branding
- Easier navigation

---

<!-- _class: question -->

# Why does open source matter?

You can build your own projects already.

<div class="prompt">
So why contribute to someone else’s code?
</div>

---

# Open Source Value

- Real-world collaboration
- Industry workflow
- Signals initiative
- Signals breadth & discipline

---

<!-- _class: question -->

# How do you even start open source?

It feels intimidating.

<div class="prompt">
What would your *first step* be?
</div>

---

# First Contribution

1. Find beginner-friendly repo
2. Read contribution guide
3. Start small
4. Submit PR

---

<!-- _class: question -->

# What mistakes do students make?

Be brutally honest.

<div class="prompt">
What would make you reject a portfolio instantly?
</div>

---

# Common Mistakes

- Incomplete projects
- No README or documentation
- Copy-paste tutorials
- Broken code

---

<!-- _class: question -->

# Are code & software tutorials useful or harmful?

Everyone uses them.

<div class="prompt">
When do they stop being helpful?
</div>

---

# Tutorial Trap

Problem:
- Copying without understanding

Solution:
- Extend it
- Modify it
- Make it yours!

---

<!-- _class: question -->

# Does deployment matter?

If the code works locally…

<div class="prompt">
Is that enough?
</div>

---

# Deployment Matters

- Shows completeness
- Makes evaluation easy!
- Demonstrates real-world readiness

---

<!-- _class: question -->

# What story does your portfolio tell?

Not just projects…

<div class="prompt">
What does it say about *you*?
</div>

---

# Portfolio Narrative

Your portfolio answers:

> “What kind of engineer are you?”

Examples:
- Backend-focused
- Systems builder
- ML-focused

---

<!-- _class: question -->

# Should you specialize early?

Or stay general?

<div class="prompt">
Which is better—and when?
</div>

---

# Specialization vs Generalization

Early:
- Explore

Later:
- Focus deeply

---

<!-- _class: question -->

# How do you know your portfolio is good?

Hard question.

<div class="prompt">
How would you evaluate it objectively?
</div>

---

# Measuring Strength

Ask:
- Would I hire this person?
- Are projects complete?
- Is code understandable?

---

<!-- _class: question -->

# Is your portfolio ever finished?

At what point are you “done”?

<div class="prompt">
Do you ever stop improving it?
</div>

---

# Iteration Is Key

Your portfolio is:
- Never finished
- Always improving

---

<!-- _class: question -->

# What should you do *right now*?

Not someday.

<div class="prompt">
What’s your next concrete step?
</div>

---

# Final Advice

- Start now
- Build consistently
- Finish projects
- Focus on quality

---

<!-- _class: question -->

# Let’s apply this

<div class="prompt">
What 3 projects could you realistically start this quarter?
</div>

---

# Activity

- Brainstorm 3 ideas
- Define:
  - Problem
  - Stack
  - Scope

---

# Generative AI!

---

## What is a Prompt?

A **prompt** is the input text you provide to a language model to generate a specific output.

- Can include instructions, questions, or context
- The model predicts what should come next
- Quality of prompt = Quality of output

---

## Why Prompt Engineering?

You don't need to be a data scientist to write prompts, but crafting **effective prompts** requires skill.

---

**Factors that affect prompts:**
- Word choice, tone and style
- Structure and context

---

## How LLMs Work

LLMs are **prediction engines**:
1. Take sequential text as input
2. Predict the next token
3. Add predicted token to sequence
4. Repeat

Your prompt sets up the LLM to predict the right sequence.

---

## Temperature Control

**Temperature** controls randomness (0.0 - 2.0):

- **Low (0.0-0.3):** Deterministic, focused
- **Medium (0.5-0.8):** Balanced creativity
- **High (0.9-2.0):** Very creative, random

```python
"options": {
    "temperature": 0.1  # Deterministic
}
```

---

## Temperature Examples

**Temperature 0.0:** Always picks most likely token
**Temperature 1.0:** Balances probability and randomness
**Temperature 2.0:** Nearly random selection

Higher temperature = More creative but less predictable

---

## Top-K Sampling

Limits selection to top K most likely tokens:

```python
"options": {
    "top_k": 40  # Consider top 40 tokens
}
```

- Lower top-K = More focused
- Higher top-K = More variety
- top-K of 1 = greedy decoding

---

## Top-P (Nucleus Sampling)

Selects from tokens whose cumulative probability ≤ P:

```python
"options": {
    "top_p": 0.9  # Top 90% probability mass
}
```

- 0.0 = greedy (most probable only)
- 1.0 = all tokens considered

---

## Combining Parameters

Ollama applies settings in this order:
1. Top-K filters to K most likely
2. Top-P filters by cumulative probability
3. Temperature applied to remaining tokens

```python
"options": {
    "temperature": 0.2,
    "top_k": 30,
    "top_p": 0.95
}
```

---

## Recommended Starting Settings

**For factual tasks:**
```python
{"temperature": 0.1, "top_k": 20, "top_p": 0.5}
```

**For creative tasks:**
```python
{"temperature": 0.9, "top_k": 40, "top_p": 0.99}
```

**For single correct answers:**
```python
{"temperature": 0.0}
```

---


| Parameter                    | Controls...                       | Effect                                                                    |
| ---------------------------- | --------------------------------- | ------------------------------------------------------------------------- |
| **Temperature**              | Randomness / creativity           | Higher = more diverse/creative, lower = more deterministic/reliable |
| **Top-p (nucleus sampling)** | Probability mass of token choices | Smaller = only most likely tokens, Larger = more variety                  |
| **Top-k**                    | Fixed number of token choices     | Lower = more focused, Higher = more exploratory 

---

> **Temperature** and **top-p/k** are often used together. You usually *don’t* tune both top-p and top-k simultaneously — you pick one.

---

Parameters like **temperature**, **top-p**, and **top-k** control *how* a language model generates responses, and you can intentionally tune them to match the needs of **different phases of the software development lifecycle (SDLC)** — from brainstorming and design, to implementation, testing, and deployment.

---

# Temperature (Randomness / Creativity)

Scales the probability distribution before sampling.

---

# Temperature — Low

**Range:** 0.1 – 0.3  
- Highly focused  
- Deterministic  
- More factual and consistent  

---

# Temperature — High

**Range:** 0.8 – 1.5+  
- More creative  
- More varied outputs  
- Less predictable  

---

# Top-K (Fixed Pool)

Limits the candidate pool to the **K most probable tokens**.

- **K = 1** → Only the single most likely token is chosen (deterministic)  
- **K = 50** → Only the top 50 most likely tokens are considered  

---

# Top-P (Dynamic Pool)

- **P = 0.9** → Only tokens making up the top 90% of probability mass are considered  

---

# Top-P Intuition

- Smaller pool when the model is confident  
- Larger pool when the model is uncertain  
- More adaptive than Top-K  

---

# Summary

- **Temperature** → Controls randomness  
- **Top-K** → Fixed number of choices  
- **Top-P** → Flexible, probability-based pool  
---

> **BTW: All large language models (LLMs) use temperature, top-p, and top-k**

LLMs like GPT-4, Claude, and Llama all have these parameters configurable, allowing users to control the creativity and randomness of the output by adjusting how the model selects the next word or token. 

---

# In General

Everything we learn about LLMs in this course will generalize to all large language models and their APIs, not just Ollama (and qwen2.5-coder).

---

# Lab: https://github.com/abuach/108students