# 04 - Skill + Script: Giving AI a "Math-Capable Assistant"

> In this lesson, the skill you build **doesn't run on AI alone** — it carries a Python script along with it. Inside the skill, AI and code **split the work**: AI handles semantic judgment and creative expression, the script handles precise arithmetic and stable aggregation. This is the step from "using AI" to **"using AI like an engineer."**

---

## Overview

Let's put the pain we're solving today right on the table:

> **AI is good at judgment but bad at exact arithmetic. Regex is good at exact matching but bad at reading natural language. Tasks where **neither alone** does the job — together they nail it.**

Here's an example **anyone can relate to.**

Over the past few months, you've watched some movies, shows, and documentaries, and you've been jotting quick notes into a folder — twelve files sitting in `~/Documents/watchlog/`. **The notes look totally different from each other:**

- Some have the title in the filename (`2025-01-saltburn.md`), some only in a heading inside the body
- Some rate things with "★★★★ (4/5)," some with "8/10," some just say *"that one made me cry"*
- Some give a date ("Sat Jan 18"), some say "last weekend," some have no date at all
- Some files cover a single movie; some cover three ("this week's MUBI binge")
- Some are watched to the end, some are "bailed at 25 min" (DNF), some are rewatches ("third time")

Now you want answers to **a bunch of natural questions:**

- How many things have I watched in this window?
- What genres did I rate 8 or higher?
- I *say* I love thrillers, but **am I actually rating dramas higher**? Where does *stated* preference diverge from *revealed* preference?
- Which themes have I only touched once or twice — but rated highly when I did? Those are the directions I should be exploring more.

**If you make AI do this alone:** it'll **nail the first half** (extracting *title / rating / genre / themes* out of these messy notes), and **then fall apart in the second half** — when it tries to compute average rating per genre across 12 entries, it **will almost certainly miscount**. It's not stupid; it's just that LLMs don't execute deterministic arithmetic — they autoregress.

**If you make Python do this alone:** the script can stably compute averages, sort, find patterns — **but the first half is impossible**. How many points is "★★★★"? Does "bailed at 25 min" count as a DNF? Is "that one made me cry" a 9 or a 7? You can't regex any of that.

**This lesson's tool glues the two together**: a skill called [/watchlog-insights](.claude/skills/watchlog-insights) — **AI translates the prose into structured records, Python aggregates the numbers deterministically, AI translates the numbers back into a human-friendly report.** A sandwich. Each layer does what it's actually good at.

---

## Learning Objectives

By the end of this lesson, you'll be able to:

1. **Understand the natural division of labor between AI and scripts** — AI does semantics, judgment, expression; scripts do precise, stable, deterministic computation. **Tasks neither side handles alone, they handle perfectly together.**
2. **Read the "AI sandwich" structure fluently** — fuzzy input → AI extracts structure → script aggregates → AI interprets → human-friendly output. **This is the engineering shape of a serious skill.**
3. **Run a full sandwich end to end** — use [/watchlog-insights](.claude/skills/watchlog-insights) on the bundled sample notes and watch the AI → script → AI flow play out.
4. **Verify "AI math drifts" firsthand** — you'll run a **controlled experiment**: ask AI to compute the *same* aggregates **without** the script, and watch it miss. **That moment of "oh, it really did miscount" is the most valuable thing you'll take away today.**
5. **Understand why a script *not* entering context is actually an advantage** — the script's source code costs zero tokens; only its stdout enters context. This lets a skill carry **arbitrarily complex code** at **near-zero context cost**.
6. **Develop the seed of "engineering judgment"** — when you see a new task, your first thought stops being "can AI do this?" and becomes **"which part of this should be AI, and which part should be a script?"**

---

## What You'll Build / Experience

All the code for today is **already in the repo** — you don't need to write Python yourself. The thing you're doing instead is **worth more than writing code:**

1. **Run [/watchlog-insights](.claude/skills/watchlog-insights)** on the bundled sample notes — [examples/04-Skill-Plus-Python-Script/watchlog](examples/04-Skill-Plus-Python-Script/watchlog) (12 deliberately-inconsistent watch-log notes) — and watch the full AI → script → AI flow.
2. **Run the counter-demo** — have Claude compute one of the same aggregates **without** the script (e.g., "average rating per genre"), save its answer, and **compare it to the script's output**. **99% of the time you'll find at least one mistake** — that's the moment "why we need a script" stops being theory.
3. **Read SKILL.md and analyze.py** — feel the shape of an "AI + script" skill from the inside. That shape is **your template** when you build one of your own.
4. **Train the "division-of-labor eye"** — start seeing which tasks in your own life and work should be done by a script vs. by AI.

---

## Key Concepts

### 1. What AI Can't Do Well / What Scripts Can't Do Well

Let's lay both sides' blind spots out side by side.

**Things AI (LLMs) handles badly:**

- **Exact arithmetic** — give it 12 numbers and ask for the average per category and it **will miscount or skip an entry**. Not because it's dumb — because what an LLM does is "predict the most plausible next token given context," which is not the same operation as "execute deterministic math."
- **Stable repeatability** — the same input run twice might give **slightly different results**. For a narrative output, that's fine. For numbers, that's poison.
- **Bulk traversal** — hand it 200 files and ask it to walk through each one, and it'll **silently forget some in the middle**. Its attention is finite.

**Things scripts (Python / regex) handle badly:**

- **Variant recognition** — "★★★★," "8/10," "made me cry," "year's best" all mean "high rating." Try writing the regex for that. Fifty lines and you'd still miss some.
- **Semantic inference** — "bailed at 25 min" ≈ DNF; a long enthusiastic paragraph ≈ high rating; "with my wife" and "with E" refer to the same person — none of this is **on the page**; it requires understanding.
- **Noise tolerance** — when a note suddenly veers into *"Trader Joe's was out of frozen croissants today, ugh"*, a script doesn't know **to ignore that line**. AI does.

> **Analogy:** You're hiring contractors to renovate your kitchen.
>
> - You **don't** ask the electrician to design the layout (they're an executor, not a designer).
> - You **don't** ask the designer to wire the outlets (they're a thinker, not a precision-handler).
> - You **hire both** and let them divide the work.
>
> AI + script is that division. **Force one to do the other's job and you get a bad job on both ends.**

---

### 2. The "AI Sandwich": The Core Structure

The skill in this lesson is a textbook **sandwich**:

```
messy prose notes
        ↓
┌───────────────────────────────────────────────┐
│ Layer 1: AI extraction                        │   ← AI's strength: semantics, variants, inference
│ prose → structured JSON records               │
└───────────────────────────────────────────────┘
        ↓
   /tmp/watchlog_extracted.jsonl
        ↓
┌───────────────────────────────────────────────┐
│ Layer 2: Python aggregation                   │   ← Script's strength: arithmetic, stability
│ JSONL → aggregated JSON                       │
└───────────────────────────────────────────────┘
        ↓
   summary stats (JSON)
        ↓
┌───────────────────────────────────────────────┐
│ Layer 3: AI interpretation                    │   ← AI's strength: insight, expression, recommendation
│ numbers → human-friendly report               │
└───────────────────────────────────────────────┘
        ↓
   your taste-profile narrative
```

**Why each layer can only be what it is:**

- **Layer 1 has to be AI** — twelve notes, each formatted differently. No regex on earth extracts these reliably.
- **Layer 2 has to be a script** — once the data is in JSONL form, the rest is "group, sum, sort, threshold." A script does it in one second with **completely stable results**.
- **Layer 3 has to be AI** — turning "drama avg 8.1, thriller avg 6.7" into *"you tell yourself you like thrillers, but your actual taste is in literary drama"* — **that's expression, not calculation.**

> **That's the AI sandwich**: fuzzy → structured → fuzzy. **The bread is AI; the beef in the middle is the script.**

---

### 3. Anatomy of [/watchlog-insights](.claude/skills/watchlog-insights): What a Sandwich Skill Looks Like Inside

Open both files side by side:

- [.claude/skills/watchlog-insights/SKILL.md](.claude/skills/watchlog-insights/SKILL.md)
- [.claude/skills/watchlog-insights/scripts/analyze.py](.claude/skills/watchlog-insights/scripts/analyze.py)

A few things to notice:

1. **SKILL.md is explicitly labeled Phase 1 / Phase 2 / Phase 3** — the instructions tell the AI, "you handle layers 1 and 3; the script handles layer 2; don't cross the line."
2. **SKILL.md gives a clear extraction schema** — `title / year / kind / watched_at / rating / finished / rewatch / who_with / genres / themes`, with **normalization rules for the variants** ("★★★★" → 8, "DNF after 25 min" → null). **This schema is the contract between AI and script** — AI's output has to satisfy it so the script can do its job.
3. **SKILL.md says, in so many words, *"Never compute aggregates yourself."*** This line is critical. Without it, AI will *helpfully* try to do the arithmetic on its own — **and miscount.** This rule forces the math to live in the script.
4. **analyze.py does exactly one thing**: read JSONL → write JSON to stdout. **No file side-effects, no log spam, no questions back to the AI** — pure `input → output`. This pure-function shape is what makes the script stable, testable, and trivially debuggable.

The whole skill is ~300 lines total (SKILL.md 113 + analyze.py 182) — **and that's enough to make it work end-to-end.**

---

### 4. The Key Insight: Scripts Don't Enter Context, So They Can Be As Complex As You Want

This section is the **second big "oh" of the lesson.**

When Claude runs this command:

```bash
python .claude/skills/watchlog-insights/scripts/analyze.py /tmp/watchlog_extracted.jsonl
```

Here's what enters context:

- **The command line itself** (one line)
- **The script's stdout** (~50 lines of JSON)
- **The script's source code** — all 182 lines of Python — **does not enter context.**

What does that mean in practice?

> **It means you can pack arbitrarily complex Python logic into a script for near-zero token cost.**

If you forced AI to do this aggregation **inside the prompt**:

- You'd have to dump the contents of all 12 notes into context (thousands of tokens)
- You'd have to spell out the algorithm in the prompt (hundreds more)
- AI would read and compute at the same time — **and might still miscount.**

With a script:

- The note contents are read once during Layer 1, then condensed into ~50 lines of JSONL (**massively smaller after structuring**).
- The algorithm is **encapsulated inside the .py file — Claude doesn't have to read that code to invoke it.**
- The output is a clean ~50-line JSON that Layer 3 can digest cheaply.

**So skill + script isn't "writing scripts for the sake of writing scripts."** It wins on **context size, token cost, and stability** simultaneously. That's engineering-grade elegance.

> **Analogy:** You hired an accountant to do your taxes.
>
> - **The amateur version**: you make the accountant come over to your kitchen, work **in front of you**, **with your pen and paper**, **explaining every step** as they go. Slow, exhausting, error-prone.
> - **The professional version**: you hand them the records, they go back to their office and do the math with their tools, and they hand you the final numbers.
>
> A script is the accountant's office. **Don't make them work at your kitchen table.**

---

### 5. When to Use a Script vs. When to Use AI

After the first four sections you should have a feel for it. Here's the rule of thumb compressed to one line:

> **Want it "right" — script it. Want it "understood" — AI it.**

Concretely, things that **belong in a script:**

- Date/time arithmetic ("what's 35 days from now?" — the script gets it instantly; AI is often off by a day)
- Numeric stats (sum / average / group-by / sort / percentile)
- File traversal + pattern matching ("find every row in every CSV where amount > 100")
- Calling external APIs (you don't want AI fat-fingering a URL or a token)
- Producing deterministic artifacts (PDF / HTML / spreadsheets / charts)

Things that **belong in AI:**

- Parsing unstructured text (prose, emails, chat logs, messy notes of every shape)
- Tagging data semantically (sentiment, theme, intent)
- Writing human-readable output (reports, emails, justification text)
- Making taste-level choices among candidates (recommend, rank, filter)

> **Engineering-grade skill design = before you write a new skill, mentally "draw the line"** — what belongs to AI before the line, what belongs to a script after, and where the line gets crossed back and forth. **The cleaner that line, the better, cheaper, and more stable your skill.**

---

## Exercises

### Exercise 1: Run [/watchlog-insights](.claude/skills/watchlog-insights) and Watch the Full Sandwich

> **Goal:** See AI → script → AI play out end to end.

#### What to do

1. **Browse the sample notes first** — open a couple of files in your editor:

   ```
   examples/04-Skill-Plus-Python-Script/watchlog/
   ```

   You'll see 12 notes **deliberately inconsistent**: some neatly formatted, some one-liners, one file covering three movies, one DNF, two rewatches… **That messiness is the whole point of this skill — it's what justifies its existence.**

2. In Claude Code, run:

   ```
   /watchlog-insights examples/04-Skill-Plus-Python-Script/watchlog
   ```

3. **Phase 1 (watch AI extract):** the skill reads each note and writes a structured record per entry into `/tmp/watchlog_extracted.jsonl`. Then it **pauses, shows you the list of titles it extracted**, and asks if you want to sanity-check. **Actually sanity-check it** — pick two of the weirder files (e.g., `dnf-the-killer.md` or `march-mubi.md`) and ask Claude to read out the JSON it extracted from each. **You'll see its inferences are grounded** — "DNF" because the note literally says "bailed at 25 min"; `march-mubi.md` produces 3 records because one file covered 3 movies.

4. **Phase 2 (watch the script aggregate):** tell Claude "continue." It'll run `python .claude/skills/watchlog-insights/scripts/analyze.py /tmp/watchlog_extracted.jsonl` and **print the script's stdout JSON for you to inspect**. **Read it carefully** — you'll see `by_genre`, `recurring_themes`, `underrated_seeds`, `longest_gap_days` — **every number computed by the script, not by AI.**

5. **Phase 3 (watch AI interpret):** once the script's output is in, Claude writes a **human-readable taste-profile report**. Notice that it's **not just restating the data** — it turns "drama avg 8.1, thriller avg 6.7" into an actual insight like *"you say you like thrillers, but…"*. **That's the AI doing what only AI can do at the top of the sandwich.**

#### What you'll notice

- **AI is excellent at Layer 1** — across 12 inconsistently-formatted notes, it pulls out title / rating / themes from each one. **No regex could do that.**
- **The script is rock-solid at Layer 2** — the monthly cadence, the per-genre averages, the "high-rated but rare theme" seed recommendations — **every number is correct and would be identical on a second run.**
- **AI is alive at Layer 3** — same data, but it produces a taste profile, surfaces undervalued directions, and gives you one specific next-month pick. **No script could do that.**

#### Key insight

> You just watched **three tools each doing what they're actually good at**. AI didn't try to do arithmetic. The script didn't try to write prose. **That's what "right" looks like in this lesson.**

---

### Exercise 2: The Counter-Demo — Make AI Compute Without the Script

> **Goal:** Verify firsthand that AI math drifts. That moment of "oh, it really did miss something" is the most durable thing you'll take from this lesson.

#### What to do

1. **Open a brand-new chat** (not the one you ran `/watchlog-insights` in — you don't want context contamination).

2. **Manually paste the contents of the 12 sample notes into the chat** and ask Claude to **do the aggregation itself** — no scripts, no code, just AI:

   > *"Below are 12 watch-log notes. Please:
   > (1) extract `title`, `rating` (normalize to 1–10), `genres`, `themes` from each.
   > (2) compute the average rating per genre, sorted high to low.
   > (3) list every theme that appears **exactly once** and is rated ≥ 8.
   > Give me the results directly — do not write code."*

   Then paste the 12 notes.

3. **Save its answer.**

4. **Run `/watchlog-insights`** and save the Phase 2 (script) output too.

5. **Compare the two outputs.** Look especially at:
   - **Per-genre averages** — AI tends to **drop a movie, double-count one, or miss a genre by 0.1–0.3.**
   - **"Theme appears exactly once, rating ≥ 8"** — AI tends to **miss one or include a false positive.**
   - **Total record count** — if any notes cover multiple movies (like `march-mubi.md`), AI might **count the file as 1 record instead of 3.**

#### What you'll notice

- **AI isn't wrong every time — it's **unstable**.** Run it three times and you'll see three different mistakes in three different places. **The script is always right.**
- **When you actually see AI drop a movie from its averages, that moment is worth remembering forever.** From today on, you'll have a **gut-level resistance** to "let AI just do the math."
- You'll understand why the *"Never compute aggregates yourself"* line inside SKILL.md is **absolutely non-negotiable.** Without it, AI will *helpfully* take the script's job — and miss.

#### Key insight

> **This isn't "AI is bad." It's "AI is bad at this specific thing."** Like asking a brilliant novelist to do your SAT math — they're not dumb; they're being used wrong. **Understanding that distinction is what separates *using AI* from being *used by* AI's apparent omnipotence.**

---

## Reflection: What Did We Learn?

Compressed to a few bullets:

- **The core claim:** AI is stable at semantic and creative work, unstable at exact arithmetic. Scripts are the opposite. **Give each task to the tool that's good at it.**
- **The "AI sandwich":** fuzzy input → AI extracts structure → script aggregates → AI interprets → human-friendly output. **Bread is AI; beef in the middle is script.**
- **The critical instruction:** put *"Never compute aggregates yourself"* explicitly into SKILL.md — without it, AI will helpfully take the script's job and miscount.
- **The context bonus:** the script's source code **doesn't enter context** — only stdout does. **Arbitrary code complexity at near-zero token cost.** This is how skills scale to engineering complexity.
- **The rule of thumb:** **"right" → script; "understood" → AI.** The cleaner you cut that line, the better the skill.
- **The mental shift:** you've moved from "using AI" to "**using AI like an engineer**" — every new requirement, you now **draw the line first.**

---

## Mentor's Note

**What I really want you to walk away with:**

Not *"I can build skills with scripts now."*
Not even *"I know AI math drifts."*

What I want is this:

> **The next time you see a new requirement, your first thought stops being "can AI do this?" and becomes "which part of this should AI do, and which part should the script do?"**

That's the upgrade from user to engineer. **It's not a flex — it saves you time, accidents, and embarrassment.** The earlier you install this "division-of-labor eye," the more elegant every skill you build from here will be.

---

**Why I picked "analyze your watch log" as the example for this lesson:**

Because it **hits all three things at once:**

1. **Everyone watches something** — movies, TV, documentaries. Nobody can't relate.
2. **AI genuinely adds value on both ends** — translating prose into structure, then translating numbers into insight. **Regex can't do either end.**
3. **AI genuinely fails in the middle** — averaging ratings across 12 movies by genre, AI **will** drop something or miscount.

If I'd picked an example where AI could nail the math on its own, **you'd never feel why the script is necessary** — and this lesson's "oh" wouldn't happen.

> The sample data is **intentionally inconsistent** — title in the filename or in a heading; rating as stars or fraction or feeling; one file per movie or three; DNFs; rewatches; ambiguous dates. **That messiness isn't a bug — it's the feature.** It's what lets you feel, viscerally, why "AI parse beats regex parse" on this layer.

---

**One thing I want to inoculate you against:**

After Exercise 2, you might think: *"AI wasn't really *wrong*, just a little off — close enough."*

**"Close enough" is unacceptable in engineering.**

Picture using that same method to give your boss a quarterly sales summary — "close enough" translates to *"there's a 5% chance each number is off by 3%."* In the meeting, your boss asks, "wait, why is Q3 different by 1.5% from what you told me last time?" **Hello, awkward silence.**

> Skill + script's real purpose is **moving the things that can't be wrong out of AI's drift zone** and into a place that always gives the same answer. **This isn't optimization — it's the bare minimum for engineering trust.**

---

**One last action for you:**

> After you run [/watchlog-insights](.claude/skills/watchlog-insights), **actually save the taste-profile report somewhere** — Obsidian, Notion, a plain text file on your desktop, doesn't matter.
>
> **Come back in a month and run it again.** You'll have a second report. **Compare the two** — you'll see small drifts in your taste, new themes that surfaced, and whether you actually started exploring the "underrated seeds" the first report flagged.
>
> **This is the engineer's version of "talking to yourself"** — converting the fuzzy "I feel like my taste is shifting" into **two comparable datasets.**

A month from now, if your `~/Documents/watchlog/` has five new notes in it and your second report **actually captures the drift** — this lesson didn't just teach you a concept, **it gave you a new pair of eyes.**

---

## Quick Reference

**Invoke the star skill of this lesson:**

```
/watchlog-insights examples/04-Skill-Plus-Python-Script/watchlog
```

Or run it on your own notes:

```
/watchlog-insights ~/Documents/watchlog
```

**Sandwich-skill template (use this shape when you build your own):**

```markdown
---
name: your-skill
description: <what this skill does + when the user should trigger it>
---

# Instructions

You work in three phases. Phase 1 and 3 are yours. Phase 2 is the script's.
**Never compute aggregates yourself.**

## Phase 1 — Extract structured records (AI)
[Instructions for turning fuzzy input into structured JSON + schema]
[Write results to /tmp/xxx.jsonl]
[Pause for user sanity check]

## Phase 2 — Run the script (deterministic)

`python .claude/skills/your-skill/scripts/analyze.py /tmp/xxx.jsonl`


## Phase 3 — Interpret the stats (AI)
[Turn the script's JSON + original records into a human-readable report]
```

**Key files in this lesson:**

- [README.md](README.md) (this document) — concepts and walkthrough
- [.claude/skills/watchlog-insights/SKILL.md](.claude/skills/watchlog-insights/SKILL.md) — the star skill's instructions
- [.claude/skills/watchlog-insights/scripts/analyze.py](.claude/skills/watchlog-insights/scripts/analyze.py) — the aggregation script (pure stdlib, no external deps)
- [examples/04-Skill-Plus-Python-Script/watchlog](examples/04-Skill-Plus-Python-Script/watchlog) — 12 deliberately-inconsistent sample notes
- [.claude/skills/write-agent-skill/SKILL.md](.claude/skills/write-agent-skill/SKILL.md) — the mother skill (use it when you want to build your own AI + script skill)
- [CLAUDE.md](CLAUDE.md) — project entry point and dev setup

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills open standard](https://agentskills.io)
- [Anthropic's public skills repo (sample collection)](https://github.com/anthropics/skills)
