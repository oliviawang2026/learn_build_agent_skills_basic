# 04 - Skill + Script: Giving AI a "Deterministic-Work Assistant"

> In this lesson, the skill you build **doesn't run on AI alone** — it carries a Python script along with it. Inside the skill, AI and code **split the work**: AI handles semantic judgment and creative expression; the script handles **anything that needs to be precise, stable, and repeatable** — not just arithmetic, but also rule-following, file operations, API calls, and processing at scale. This is the step from "using AI" to **"using AI like an engineer."**

---

## Overview

Let's put the pain we're solving today right on the table:

> **AI is good at judgment and understanding, but bad at anything that needs to be precise, deterministic, and byte-for-byte repeatable. Scripts are the opposite: good at precision, bad at reading natural language. Tasks where **neither alone** does the job — together they nail it.**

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

**If you make AI do this alone:** it'll **nail the first half** (extracting *title / rating / genre / themes* out of these messy notes), and **then fall apart in the second half** — when it tries to compute average rating per genre across 12 entries, it **will almost certainly miscount**. It's not stupid; it's just that LLMs don't execute multi-step deterministic operations reliably — they autoregress.

**If you make Python do this alone:** the script can stably compute averages, sort, find patterns — **but the first half is impossible**. How many points is "★★★★"? Does "bailed at 25 min" count as a DNF? Is "that one made me cry" a 9 or a 7? You can't regex any of that.

**This lesson's tool glues the two together**: a skill called [/watchlog-insights](.claude/skills/watchlog-insights) — **AI translates the prose into structured records, Python aggregates the numbers deterministically, AI translates the numbers back into a human-friendly report.** A sandwich. Each layer does what it's actually good at.

**But this lesson is about way more than "AI can't do math."** Keep reading and you'll see that AI's weakness at arithmetic is just the tip of the iceberg — **the real dividing line is "deterministic domain vs. fuzzy domain"** — and putting code inside a skill unlocks a **second, much bigger killer effect: scale leverage**. Get both of these straight and your ability to handle "thousands of similar inputs" jumps an entire order of magnitude.

---

## Learning Objectives

By the end of this lesson, you'll be able to:

1. **See the real dividing line between AI and scripts** — it's not "arithmetic vs. text," it's **"things that need determinism vs. things that need understanding."** Arithmetic is just the most visible example of the deterministic domain; rule-following, file operations, API calls, and state machines all belong there too.
2. **Read the "AI sandwich" structure fluently** — fuzzy input → AI extracts structure → script processes → AI interprets → human-friendly output. **This is the engineering shape of a serious skill.**
3. **Run a full sandwich end to end** — use [/watchlog-insights](.claude/skills/watchlog-insights) on the bundled sample notes and watch the AI → script → AI flow play out.
4. **Verify "AI drifts in the deterministic domain" firsthand** — you'll run a **controlled experiment**: ask AI to compute the *same* aggregates **without** the script and watch it miss. **That moment of "oh, it really did miscount" is one of the most valuable things you'll take away today.**
5. **Master the "scale leverage" pattern** — let AI read 2–3 samples to **figure out the pattern**, encode the pattern **into a script**, then run the script on **thousands** of inputs. **This is the single most valuable thing in this lesson.**
6. **Use a clear framework to decide "what should be a script vs. what shouldn't"** — a simple test that'll save you from the two common mistakes (over-engineering trivial stuff and under-engineering deterministic stuff).
7. **Develop the seed of "engineering judgment"** — when you see a new task, your first thought stops being "can AI do this?" and becomes **"which part of this is AI's, and which part is a script's?"**

---

## What You'll Build / Experience

All the code for today is **already in the repo** — you don't need to write Python yourself. The thing you're doing instead is **worth more than writing code:**

1. **Run [/watchlog-insights](.claude/skills/watchlog-insights)** on the bundled sample notes — [examples/04-Skill-Plus-Python-Script/watchlog](examples/04-Skill-Plus-Python-Script/watchlog) (12 deliberately-inconsistent watch-log notes) — and watch the full AI → script → AI flow.
2. **Run the counter-demo** — have Claude compute one of the same aggregates **without** the script, save its answer, and **compare it to the script's output**. **99% of the time you'll find at least one mistake** — that's the moment "why we need a script" stops being theory.
3. **Read SKILL.md and analyze.py** — feel the shape of an "AI + script" skill from the inside. That shape is **your template** when you build one of your own.
4. **Train the "division-of-labor eye"** — start seeing which tasks in your own life and work should be done by a script vs. by AI.

---

## Key Concepts

### 1. The Real Dividing Line: Deterministic vs. Fuzzy (Not Just "Math")

Let me un-do something I implied in the Overview right away:

> **What AI is bad at isn't just arithmetic. It's **anything that needs to be precise, deterministic, and byte-for-byte repeatable**.**

What's "deterministic"? An **operational definition:**

> **Same input + same state, run 10,000 times, **identical** output every single time — not one character of drift.**

If your expectation of a task is "running it twice should produce the same answer," that task lives in the **deterministic domain.**

What lives there — **way more than just arithmetic:**

- **Arithmetic / stats / aggregation** (the classic example, but only the tip of the iceberg)
- **Multi-step rule-following** — "if A then do X, otherwise do Y, then always call Z; if anything fails roll back to the previous step"
- **Parsing strictly-formatted files** — CSV, JSON, fixed-field logs, structured invoices
- **Calling external APIs** — URLs can't be misspelled, tokens can't be dropped, parameter order matters
- **File system operations** — moving, renaming, deleting; one wrong character in a path and you're done
- **Generating deterministic artifacts** — PDFs, HTML, Excel files, charts, SQL queries
- **Time/date arithmetic, state machines, cryptographic hashes, checksums** — all of it

For **any** of these, **using AI = drift** — not "wrong every time," but "9 out of 10 times correct, and you have no way to know which time was the bad one." **In engineering, "99% right" = "100% unusable."**

What AI **is** good at — the **fuzzy domain:**

- **Reading natural language** (prose, emails, chat logs, messy notes in any shape)
- **Recognizing that "different surface forms" mean the same thing** ("★★★★" = "8/10" = "absolutely loved it")
- **Inferring things not on the page** (sentiment, intent, implied preferences)
- **Expression** — turning data into insight, turning a situation into a well-tuned email
- **Making taste judgments among options** (recommend, rank, filter)

> **The key reframe:** this lesson isn't "AI can't do math." It's "**there's a clean line between the deterministic domain and the fuzzy domain — and you need to know which side each task is on.**" Arithmetic is just the most visible task in the deterministic domain. **The whole domain belongs to scripts.**
>
> **Analogy:** You're renovating your kitchen. You **don't** ask the electrician to pick the design style; you **don't** ask the designer to wire the outlets. **Not because either is stupid** — because the two jobs require fundamentally different skill sets.
>
> Arithmetic is just the most visible piece of the electrician's work. **Today's lesson is about drawing that "electrician vs. designer" line cleanly** — and giving you the tools to keep each on their own side.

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
│ Layer 2: Python processing                    │   ← Script's strength: precision, stability, repeatability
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

- **Layer 1 has to be AI** — twelve notes, each formatted differently. No regex on earth extracts these reliably. **This is fuzzy-domain work.**
- **Layer 2 has to be a script** — once the data is in JSONL form, the rest is "group, sum, sort, threshold." A script does it in one second with **completely stable results**. **This is deterministic-domain work.**
- **Layer 3 has to be AI** — turning "drama avg 8.1, thriller avg 6.7" into *"you tell yourself you like thrillers, but your actual taste is in literary drama"* — **that's expression, not calculation. Back to the fuzzy domain.**

> **That's the AI sandwich**: fuzzy → structured → fuzzy. **The bread is AI; the beef in the middle is the script.**

---

### 3. Anatomy of [/watchlog-insights](.claude/skills/watchlog-insights): What a Sandwich Skill Looks Like Inside

Open both files side by side:

- [.claude/skills/watchlog-insights/SKILL.md](.claude/skills/watchlog-insights/SKILL.md)
- [.claude/skills/watchlog-insights/scripts/analyze.py](.claude/skills/watchlog-insights/scripts/analyze.py)

A few things to notice:

1. **SKILL.md is explicitly labeled Phase 1 / Phase 2 / Phase 3** — the instructions tell the AI, "you handle layers 1 and 3; the script handles layer 2; don't cross the line."
2. **SKILL.md gives a clear extraction schema** — `title / year / kind / watched_at / rating / finished / rewatch / who_with / genres / themes`, with **normalization rules for the variants** ("★★★★" → 8, "DNF after 25 min" → null). **This schema is the contract between AI and script** — AI's output has to satisfy it so the script can do its job.
3. **SKILL.md says, in so many words, *"Never compute aggregates yourself."*** This line is critical. Without it, AI will *helpfully* try to do the work on its own — **and miscount.** This rule forces the deterministic work into the script.
4. **analyze.py does exactly one thing**: read JSONL → write JSON to stdout. **No file side-effects, no log spam, no questions back to the AI** — pure `input → output`. This pure-function shape is what makes the script stable, testable, and trivially debuggable.

The whole skill is ~300 lines total (SKILL.md 113 + analyze.py 182) — **and that's enough to make it work end-to-end.**

> **This lesson's aggregation example is a fairly gentle case.** Swap in "classify and archive 1,000 files by strict rules," "call six APIs to settle a wire transfer with rollback," or "generate a compliance PDF from structured inputs" — those "complex but every-step-is-deterministic" tasks **need scripting even more**, because there's no way to run them reliably otherwise. **The example is small, but the pattern's reach is enormous.**

---

### 4. Two Killer Effects of Putting Code Inside a Skill

This section gives you two insights that **actually raise the ceiling of what you can do.** **Both matter.**

#### Killer effect 1: The script's source code doesn't enter context (saves tokens)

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

If you forced AI to do this aggregation **inside the prompt**: dump the notes into context (thousands of tokens) + explain the algorithm (hundreds more) + AI reads and computes simultaneously (may still miscount).

With a script: the algorithm is **encapsulated inside the .py file — Claude doesn't have to read that code to invoke it.** Even if your script were 5,000 lines, it wouldn't cost a single extra token compared to a 50-line one. **That's engineering-grade elegance.**

#### Killer effect 2: AI learns the pattern from 2 samples → the script applies it to 10,000 (scale leverage)

**This is the single most valuable insight in this lesson.**

Picture a realistic scenario:

Your company archives **8,000 PDF reports per month**. Each one came from a different department's Word export — totally different layouts, different field positions, some with headers, some without. You want to extract a handful of key fields (reporter name, date, dollar amount, conclusion) from each one into a single spreadsheet.

**The naive approach:** dump all 8,000 PDFs into AI and let it read each one and extract.

Watch what happens:

- **Context explodes** — a single PDF is several thousand tokens; 8,000 of them is tens of millions of tokens. **Won't run.**
- **Re-figuring out the format every single time** — for each PDF, AI has to decide all over again "is this the reporter name?" — slow, expensive, unstable.
- **Drift kicks in midway** — LLM attention is finite; by PDF 4,000 it's quietly losing track of things.

**The right approach:**

1. **Let AI read 2–3 representative PDFs.** It'll **see the pattern instantly** — "reporter name always appears in the first-page header; the date is in the top-right; dollar amount is always formatted as `Total: $X`…"
2. **AI writes the pattern into a script** `extract.py`. The script is deterministic: "find the first-page header text, match `Total: \$([\d,]+)` for amounts, use `strptime` on the date stamp…"
3. **Run the script 8,000 times.** Every PDF is processed by **the same stable code.**

> **This is scale leverage:** **AI uses its intelligence once** (to recognize the pattern) and **the script uses its stability tens of thousands of times** (to apply it).
>
> Trying to do everything with AI is like **hiring a PhD to work on a factory floor** — expensive, slow, and they'll still mess up. **AI should be building the factory line — not standing on it.**

**How important is this pattern?**

> Any task that "looks like many inputs but has internal regularity" should follow this path. 10 similar meeting notes, 100 customer emails, 1,000 invoices, 10,000 product reviews — **none of them should go through AI one-by-one. AI should read 3 to write a script, and the script should run on all of them.**
>
> **Once this pattern is wired into your brain, your ability to handle "scaled structured extraction" jumps an entire order of magnitude.** This is the single most valuable thing in this lesson.

> **Analogy:** Onboarding new hires at a company.
>
> - **The insane way:** Every new hire, the CEO personally spends 3 days walking them through everything. For 1,000 new hires, that's 3,000 days.
> - **The normal way:** The CEO walks the first 3 hires through everything, and they write the rules into an Employee Handbook. Every hire after that reads the handbook.
>
> **AI = the CEO. The script = the handbook. Making the CEO personally onboard 8,000 hires one-by-one is the insane version.**

---

### 5. What Should Be a Script — and What Shouldn't

After the last four sections you should have a feel for it. This section makes the **"should this be a script?"** decision crisp — **come back here every time you build a new skill.**

**Good candidates to script:**

- **Complex but deterministic** — the steps can be many (5, 10, even 50), but **each step has clear rules.** Things like "extract these 7 fields from this PDF format and aggregate" or "settle a transaction across these systems by these exact rules" — many steps, each writable. **Once scripted, you've built an infinitely-repeatable, stable machine.** This is where scripts earn their highest ROI.
- **High frequency / scale** — anything that runs many times, or processes many similar inputs. **The higher the frequency, the higher the payoff** of scripting — AI pays a token cost per run and might drift each time; a script is written once and runs forever.
- **Must be exact** — work where a single character matters: dollar amounts, dates, file paths, API tokens, SQL queries, report numbers. **This is the electrician's work.**
- **Talking to external systems** — anything that has to follow a strict protocol with the outside world (HTTP APIs, databases, file systems, email services). AI improvising URLs and parameters is a high-risk move; a wrapped script is stable.

**Bad candidates to script:**

- **Rules that sound clean but actually aren't** — you tell yourself "this task has rules," but every week you find yourself adding another exception. A year later, your script is `if title.startswith("xxx") elif "yyy" in body elif description.contains("zzz") elif ...` — **that's AI's work jammed into code.** The signal: if you keep needing to add "except when…" clauses, the task isn't deterministic.
- **Each instance is genuinely different** — one-off, shape-varying tasks (drafting a customer-facing email, summarizing a new contract, writing your boss an update). Forced scripting makes the code brittle, hard to maintain, and ignored.
- **The task is too small** — if a prompt nails it, wrapping it in a script just adds maintenance overhead. **A script is a tool, not a ritual.**

#### The one-line test

> **Ask yourself two questions:**
>
> 1. **Can I write the rule as `if X then exactly Y` in a sentence or two, without needing to add "except when..."?**
> 2. **Will this task run many times, or process many similar inputs?**
>
> - **Yes + Yes:** **Script it immediately.** This is the determinism × scale double-buff — biggest possible payoff.
> - **Yes + occasionally:** Script if you want, but it's optional. Weigh maintenance.
> - **No (to question 1) + anything:** **Leave it with AI.** **Don't try to jam fuzzy rules into code** — you'll end up with a 500-line `if-elif` hellscape that nobody can maintain.

---

### 6. The Rule of Thumb

Compress everything in this lesson into one line:

> **Want it "right" — script it. Want it "understood" — AI it.**
>
> - **"Right"** = anything that has to be **exact, repeatable, and stable.** Arithmetic is just the visible tip; rule-following, file operations, API calls all belong here.
> - **"Understood"** = anything that has to be **interpreted, judged, or expressed.**

Before you write any skill, **draw that line first** — what belongs to AI, what belongs to a script, where the line crosses back and forth. **The cleaner that line, the better, cheaper, and more stable your skill.**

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

4. **Phase 2 (watch the script process):** tell Claude "continue." It'll run `python .claude/skills/watchlog-insights/scripts/analyze.py /tmp/watchlog_extracted.jsonl` and **print the script's stdout JSON for you to inspect**. **Read it carefully** — you'll see `by_genre`, `recurring_themes`, `underrated_seeds`, `longest_gap_days` — **every number computed by the script, not by AI.** **Note:** aggregation is just one kind of deterministic work — swap in "archive by rules / call APIs / generate a PDF" and it's the same pattern: **anything deterministic, hand to the script.**

5. **Phase 3 (watch AI interpret):** once the script's output is in, Claude writes a **human-readable taste-profile report**. Notice that it's **not just restating the data** — it turns "drama avg 8.1, thriller avg 6.7" into an actual insight like *"you say you like thrillers, but…"*. **That's the AI doing what only AI can do at the top of the sandwich.**

#### What you'll notice

- **AI is excellent at Layer 1** — across 12 inconsistently-formatted notes, it pulls out title / rating / themes from each one. **No regex could do that.**
- **The script is rock-solid at Layer 2** — the monthly cadence, the per-genre averages, the "high-rated but rare theme" seed recommendations — **every number is correct and would be identical on a second run.**
- **AI is alive at Layer 3** — same data, but it produces a taste profile, surfaces undervalued directions, and gives you one specific next-month pick. **No script could do that.**

#### Key insight

> You just watched **three tools each doing what they're actually good at**. AI didn't try to do deterministic work; the script didn't try to write prose. **That's what "right" looks like in this lesson.**

---

### Exercise 2: The Counter-Demo — Make AI Compute Without the Script

> **Goal:** Verify firsthand that AI drifts in the deterministic domain. That moment of "oh, it really did miss something" is the most durable thing you'll take from this lesson.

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
- **When you actually see AI drop a movie from its averages, that moment is worth remembering forever.** From today on, you'll have a **gut-level resistance** to "let AI just do the deterministic work."
- You'll understand why the *"Never compute aggregates yourself"* line inside SKILL.md is **absolutely non-negotiable.** Without it, AI will *helpfully* take the script's job — and miss.

#### Key insight

> **What you saw with arithmetic is just the visible tip.** The same kind of drift hits any deterministic task — applying strict rules, exact file operations, API calls, generating byte-stable artifacts. **Arithmetic is the easiest version to demonstrate, but it's not a special case — it's just the iceberg's tip. Remember this picture and generalize it to every "precision-required" scenario you encounter** — that's what this lesson is really trying to install.

---

## Reflection: What Did We Learn?

Compressed to a few bullets:

- **The real dividing line:** not "arithmetic vs. text" — **"deterministic domain vs. fuzzy domain."** Arithmetic is just the most visible piece of the deterministic domain; rule-following, file operations, API calls, state machines all belong there too. **The whole domain belongs to scripts.**
- **The "AI sandwich":** fuzzy input → AI extracts structure → script processes → AI interprets → human-friendly output. **Bread is AI; beef in the middle is script.**
- **The critical instruction:** put *"Never compute aggregates yourself"* explicitly into SKILL.md — without it, AI will helpfully take the script's job and miscount.
- **Two killer effects:** (1) **Source code doesn't enter context** — arbitrary code complexity at near-zero token cost. (2) **AI reads 2 samples → the script runs on 10,000** — this is the core pattern for scaling structured work.
- **The decision test:** **can you write the rule as `if X then exactly Y` without exceptions, AND will it run many times? → script it immediately.** Otherwise leave it to AI.
- **The mental shift:** you've moved from "using AI" to "**using AI like an engineer**" — every new requirement, you now **draw the line first.**

---

## Mentor's Note

**What I really want you to walk away with:**

Not *"I can build skills with scripts now."*
Not even *"I know AI drifts in the deterministic domain."*

What I want is this:

> **The next time you see a new requirement, your first thought stops being "can AI do this?" and becomes: (1) *is any part of this deterministic — writable as a rule, repeatable?* Send that part to a script. (2) *Will this run many times?* If yes, AI should appear **once** (to learn the pattern); the rest belongs to the script.**

That's the upgrade from user to engineer. **It's not a flex — it saves you time, accidents, and embarrassment.** The earlier you install this "division-of-labor eye," the more elegant every skill you build from here will be.

---

**Why I broadened the framing past "AI can't do math":**

I'll be honest — the first take of this lesson framed it too narrowly. "AI is bad at arithmetic" makes the whole lesson sound like it's about averaging numbers. That's not it.

> AI drifts on **everything** that needs to be precise, deterministic, and repeatable. **Arithmetic is just the easiest example to demonstrate.**
>
> The same kind of drift hits: archiving 5,000 files by strict rules, settling a multi-step financial transaction across APIs, generating a strictly-formatted compliance report… **anything where "99% right" equals "100% unusable"** should be wrapped in a script.

If you only remember this lesson as "AI can't do math, so write a script," the best skills you can build are taste-profile reports. **If you remember it as "the entire deterministic domain belongs to scripts" — you can build skills an order of magnitude more powerful.**

---

**Why "scale leverage" is the single most valuable insight here:**

Most people stop their AI usage at "**give AI one input at a time.**" They think AI is powerful, so **they hand everything to AI** — and the moment they hit hundreds or thousands of similar inputs, they freeze up.

> **The right pattern isn't "let AI process all the data" — it's "let AI process the *rule*."** AI reads 2–3 samples, recognizes the pattern, writes a script. The script then runs on thousands.
>
> AI's intelligence → **understand the rule once.** The script's stability → **apply the rule infinitely.** Once you've internalized this division of labor, your processing capacity steps up a whole dimension.

This is the most valuable thing in this lesson. **Remember it. Apply it the next time you have a "lots of similar inputs" task.**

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
**Never do anything deterministic yourself. Hand it to the script.**

## Phase 1 — Extract structured records (AI)
[Instructions for turning fuzzy input into structured JSON + schema]
[Write results to /tmp/xxx.jsonl]
[Pause for user sanity check]

## Phase 2 — Run the script (deterministic)

`python .claude/skills/your-skill/scripts/analyze.py /tmp/xxx.jsonl`


## Phase 3 — Interpret the stats (AI)
[Turn the script's JSON + original records into a human-readable report]
```

**The "should this be a script?" two-question test:**

1. Can I write the rule as `if X then exactly Y`, **without "except when..."**?
2. Will this run many times?

Both "yes" → **script it now.** Otherwise leave it to AI.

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
