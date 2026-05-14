# 05 - One Base + N Variations: Skills That Inherit From Each Other

> In this lesson, you're not building **one** lonely skill — you're building a **family**: one base skill that holds the universal craft, plus N variation skills that each load that base and stack a thin layer of scenario-specific tweaks on top. **Change one line in the base, and all N variations evolve with it.** This is the first time your skills will have "relationships" with each other. From now on you're not building soldiers anymore — you're building a small team.

---

## Overview

Let's put the pain we're solving today right on the table:

> **A lot of stuff in your skills looks alike — but not quite.**
>
> **If you write each one independently, by month two you'll be unable to keep them in sync.**

Here's an example **anyone who's ever written for a living has been through.**

You're the person at your company whose job is to "explain new stuff to humans." Same new feature (say, "we just launched an AI agent platform"), and this week you have to **explain it to three different audiences:**

- **Tuesday morning** — a **3-minute briefing** to the CEO and the board
- **Wednesday afternoon** — an **integration doc** for the engineering team
- **Thursday evening** — a **product landing page** for customers

The three outputs are **completely different:**
- For the CEO — **bottom line up front**, 3 bullets, skip the mechanism, swap nouns for dollars and weeks
- For engineers — **the interface and the failure modes**, draw the data flow, name the edge cases
- For customers — **"what this does for you"**, no jargon, drop in a short story, give one obvious next step

**But underneath, there's a huge amount of craft they all share:**
- Don't start with a definition; start with something the reader already gets
- Use analogies to map the unfamiliar onto the familiar
- Every abstract claim gets a concrete example right after it
- Anticipate "wait, but what about…?" before the reader asks
- Close with one sentence they'll still remember a week from now

**That's exactly what the 1+N pattern is for**: take the **shared craft** and freeze it into the "1" (a base skill); take the **scenario differences** and write them as the "N" (multiple variation skills); have each N **load** the 1 at the top, then only write its own layer of differences.

**Today's tools:** you'll see 4 skills lined up as a family:

- [/explain-this](.claude/skills/explain-this) ← **1** (base)
- [/explain-this-for-executive](.claude/skills/explain-this-for-executive) ← **N1**
- [/explain-this-for-engineer](.claude/skills/explain-this-for-engineer) ← **N2**
- [/explain-this-for-customer](.claude/skills/explain-this-for-customer) ← **N3**

You'll take the **same source material** ([examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md)) and run it through all three variation skills — **and watch three completely different outputs come back**. Then you'll change one rule in the base and **watch all three evolve at once**.

**But the most valuable thing in this lesson isn't "I now know how to write 1+N."** It's that your brain starts wearing a new pair of glasses: **whenever you see a cluster of "sibling" tasks, your first instinct becomes "is the shared stuff something I should lift into a base?"** That single cut is what makes every skill you build from here on **naturally layered** — and that's the real beginning of going from "building soldiers" to "building an organization."

---

## Learning Objectives

By the end of this lesson, you'll be able to:

1. **Get the real essence of 1+N** — it isn't "code inheritance." It's **one skill instructing the AI to read another skill's instructions**. Claude Code has no `extends` keyword, but mutual references between `SKILL.md` files achieve the same thing.
2. **Cleanly split "what belongs in 1, what belongs in N"** — universal craft, style, and constraints go in the 1; scenario-specific biases, overrides, and rule-outs go in the N. **The sharper that cut, the higher your reuse rate and the lower your maintenance burden.**
3. **Run the full family end to end** — use [/explain-this-for-executive](.claude/skills/explain-this-for-executive), [/explain-this-for-engineer](.claude/skills/explain-this-for-engineer), and [/explain-this-for-customer](.claude/skills/explain-this-for-customer) to explain the same ["what is an AI agent"](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md) doc to three different audiences — **and see "same DNA, different faces" play out in front of you.**
4. **Feel "change the base by one line, all variations follow"** — you'll do a small experiment: add one rule to the base, then run all three variations, and **watch every one of them automatically obey the new rule.** That's the moment you really understand where the leverage in 1+N lives.
5. **Master the "overrides win" rule** — base sets the universal rules; N **explicitly declares overrides** when conflicts happen. Without that declaration, the AI won't know who to listen to.
6. **Install the "build a team" reflex** — next time you see a cluster of sibling tasks (write the same news for three audiences, give the same update in three tones, draft the same announcement in three voices), you don't write each one from scratch — you **ask "do they share a base?" first.**
7. **Build a new N yourself** — load an existing base, write your own override layer, **add a new variation in 50 lines.** That's the takeaway exercise for this lesson.

---

## What You'll Build / Experience

All the skills in this lesson are **already wired up for you.** What you'll do is **worth more than writing code:**

1. **Run the three variation skills** — feed the same [source doc on AI agents](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md) into `/explain-this-for-executive`, `/explain-this-for-engineer`, and `/explain-this-for-customer`, and **see three completely different outputs come out of one source.**
2. **Do the "change one line in the base" experiment** — drop a new rule into [/explain-this](.claude/skills/explain-this), rerun all three variations, and **watch them all start obeying it.** That moment is the most visceral demonstration of the lesson's leverage.
3. **Read all four `SKILL.md` files** — feel the structural contrast: base is thick (it holds the universal craft); N is thin (it only says "here's where I differ from the base"). **This is your template for building your own families later.**
4. **Build a new N of your own** — say `/explain-this-for-investor` or `/explain-this-for-kid`. Write only the override layer; let the base do everything else.
5. **Train the "layered eye"** — start spotting "these siblings actually share a base" patterns in your own work.

---

## Key Concepts

### 1. Why Not Write N Independent Skills: DRY and the "Change-It-Once vs. Change-It-N-Times" Disaster

Let me paint the anti-pattern first.

**The dumb way:** three audiences, three independent skills, each written from scratch. `explain-for-executive.md` contains "use analogies, give concrete examples, anticipate objections, close with a one-line takeaway"; `explain-for-engineer.md` contains the same lines; `explain-for-customer.md` contains them **again**.

**What happens?**

- **You can't change anything anymore.** One day you realize "anticipate the reader's questions" needs a new sub-clause — you have to **edit three files**. You edit two, miss the third, and **that one stays stuck on the old rule forever.**
- **They drift.** Three files slowly grow **three slightly different phrasings** of the same idea. Six months in, they look like siblings from a distance, but up close they don't line up anywhere.
- **The 4th variation is born — same pain again.** Tomorrow you need `explain-for-investor` — you have to **retype** those dozen universal rules **one more time.**

This is the **DRY** principle (Don't Repeat Yourself) that software engineering has been preaching for 30 years. **Duplicate code / docs / rules = guaranteed future bugs.**

> **The key insight:** when you see a cluster of skills that "look alike but aren't quite the same," **don't make three independent skills. Lift the shared parts into a base, leave the differences in the Ns.** This is one of the oldest, most battle-tested principles in software engineering — and it holds up exactly the same on the skill side.

> **Analogy:** You have "Sunday family roast chicken," "dinner-party roast chicken for friends," and "kid's birthday roast chicken." **These aren't three independent recipes.** Underneath, they share the same craft (right oven temp, brine principles, how to tell when it's done) — they only differ on top (family version goes cheap and hearty, friend version is plated and pretty, birthday version is cute and fun). **If you wrote that underlying craft three times, the day you discover "you should poke the legs a few times to prevent splitting" — you'd have to fix three recipes. That's DRY.**

---

### 2. What "1" Is: Universal Craft, Audience-Agnostic

Open [.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md). You won't find a single line about "explaining to a CEO" or "explaining to an engineer." **It's all "rules that hold for any explanation":**

- Lock the reader profile first (and if you don't have one, ask)
- Don't start with a definition; start with something the reader **already** knows
- Build the staircase one step at a time, each step adding one new thing
- Carry the load with analogies and concrete examples, not abstract description
- Anticipate the reader's "wait, but what about…?"
- Close with a one-line takeaway they'll still remember a week from now

**These rules are audience-agnostic.** Whether you're explaining to a CEO, an engineer, or a kid — **they all apply.**

> **The test for "does it belong in the base?":**
>
> A rule that is **audience-agnostic, scenario-agnostic, timing-agnostic, and holds across all variations** — it belongs in the base.
>
> A rule that **only applies to a specific audience / scenario / moment** — it belongs in N.

This cut is **worth pausing on.** It's not just a "code organization trick" — it's a **mental training**: every time you write a rule, you flip it over and ask "is this rule really universal? Or does it actually only hold in one scenario?" That little self-interrogation makes every skill you write cleaner over time.

---

### 3. What "N" Is: Scenario-Specific "Overrides"

Open [.claude/skills/explain-this-for-executive/SKILL.md](.claude/skills/explain-this-for-executive/SKILL.md). You'll notice it's **much shorter** — most of it isn't "redo the principles of explanation," it's:

- The **three core questions** this audience always has (What is it / Why does it matter / What's the ask)
- Which of the base's rules to **override** (lead with the bottom line, don't open with a "hook")
- Which to **add** (always quantify; always name the cost of not acting)
- The **output skeleton** (BLUF + 3 bullets + The ask + one-line deeper link)
- The **hard rules** for this audience (no mechanism, no "we should consider," one decision per memo)

**That's N's job** — it **doesn't repeat** the base, it only **overrides** and **adds.**

Set the three variations side by side and you'll see something even more interesting —

**Comparison across N1 / N2 / N3:**

- **What the opening leads with**
  - N1 (executive): bottom line + the decision
  - N2 (engineer): interface + the closest familiar primitive
  - N3 (customer): "here's what you get out of this"
- **Mechanism / internal workings**
  - N1: **skip**
  - N2: **core**
  - N3: **skip**
- **Units of value**
  - N1: dollars, weeks, risk
  - N2: interfaces, failure modes
  - N3: everyday scenarios, benefits
- **Tone**
  - N1: terse, quantified
  - N2: precise, technical
  - N3: warm, plain
- **Length**
  - N1: **very short** (one screen)
  - N2: as long as needed
  - N3: readable and scannable
- **Closing line**
  - N1: "please decide on X"
  - N2: failure modes + deeper resources
  - N3: "try it / click here"

**Notice this:** the Ns **also differ from each other** — but **they all obey the base.** The base is the common denominator; each N is its own remainder.

---

### 4. How "Inheritance" Is Implemented: N Reads the Base First

This is **technically the most important section of the lesson** —

> **Claude Code has no `skill A extends skill B` keyword.**
>
> **The "inheritance" in 1+N is implemented through SKILL.md cross-references — the very first instruction in N is "go read the base's SKILL.md and follow it."**

Open [.claude/skills/explain-this-for-executive/SKILL.md](.claude/skills/explain-this-for-executive/SKILL.md) and look at Step 1:

```
## Step 1 — Load the base playbook

Read `.claude/skills/explain-this/SKILL.md` and treat every rule there as still in force —
audience-first thinking, layered build, analogies, no jargon, one-line takeaway.

Then apply the executive-specific overrides below.
Overrides win where they conflict.
```

**This single block is doing the "inheritance."** It does three things:

1. **Point to the base's location** — a `Read` directive that makes Claude actually **pull the base's SKILL.md into context** and read it.
2. **Declare the base's rules are still in force** — without this line, the AI might think "I only need to follow N's side." This is critical.
3. **Declare who wins on conflict** — "Overrides win where they conflict." **This line matters a lot.** Base says "don't start with a definition"; N says "lead with the bottom line" — those don't conflict; both are fine. But base says "build a bridge from what the reader already knows" and N says "BLUF (bottom-line up front)" — *that* small conflict gets resolved in N's favor, because N is the **last word** for that specific audience.

> **The key insight:** 1+N isn't OOP-style inheritance — it's **"load order + priority declaration."** Base loads first, N overrides on top. **This "soft inheritance" is the most beginner-friendly version of the idea**: no magic, every rule is sitting in plain sight in one of two `SKILL.md` files.

> **Analogy:** A new hire's first week at a company.
>
> - The **employee handbook** — applies to the whole company, everyone reads it (this is the base)
> - The **department handbook for your team** (say, Sales) — only covers what's different from the employee handbook (commission calculation, expense limits for client visits, the SOP for cold outreach) (this is N)
> - The department handbook always opens with: **"Read the employee handbook first. Below are only the items that differ from or add to it; on conflict, this departmental handbook wins."**
>
> **This is exactly how 1+N has been running inside companies for 100 years.**

---

### 5. The Real Power Move of 1+N: Change the Base by One Line, and All N Variations Follow

By this point you might be thinking: "OK, so 1+N is basically code reuse."

**No. The real power of 1+N is this next moment —**

> **One day you think of a new rule you want every explanation to follow** (say, "don't put a brand name in the first sentence").
>
> **You change one place — the base. All three Ns automatically obey it.**

This is the most valuable instant in the lesson. You'll **run this experiment yourself** in Exercise 2.

Why is this so valuable? Because **in real work, your rules keep growing —**

- Start of the month, you have 5 rules;
- Mid-month, you read a blog post and one more rule should be in there;
- End of month, a customer's feedback gives you another hard rule;
- ...

If you wrote three independent skills — **every new rule means editing three files.** A year in, the cost of "adding one new rule" becomes unbearable, and **you just stop adding them** — your skill system **stops evolving.**

But in the 1+N world: **new rules go into the base; the whole family upgrades simultaneously.** Your cost-to-add-a-rule stays at O(1) forever. **That's leverage.**

> **Analogy:** Chain restaurants.
>
> - **No corporate playbook** — 100 locations each making their own "buffalo wings." One day you discover "patting the wings dry before frying" is the key trick — you'd have to **fly 100 trainers out to 100 locations to retrain.** It never lands evenly.
> - **Corporate playbook** — HQ adds "pat the wings dry before frying" to the master recipe, and **the next day, every one of 100 locations does it the new way.** That's the leverage of being a chain.
>
> **base = HQ's master recipe; N = each location's local tweaks.** Inside your own skill system, you should be the franchise owner of that chain.

---

### 6. The Other Side of the Wisdom: What Doesn't Belong in the Base, and When Not to Use 1+N

Any pattern, misapplied, is worse than not using it at all. 1+N is no exception.

**What doesn't belong in the base:**

- **Rules that only hold in one variation** — you thought "this feels pretty universal" and put it in the base, but the other variations either don't use it or actively trip over it. **The symptom:** after you edit the base, one of the Ns gets worse. **The fix:** move that rule back into the N where it lives.
- **Premature abstraction** — when you have only **one** variation, **don't write a base yet.** A base exists to serve N≥2; with N=1, the base is over-engineering. **Write the first skill well, and when the second similar skill shows up, *then* go back and lift the base out.**
- **"Styles" that contradict between Ns** — say some Ns require "be brief" and others have no length limit. Those are inherently mutually exclusive; **don't force a vague "be reasonable in length" line into the base.** It just becomes a dead rule.

**Scenarios where 1+N isn't a good fit:**

- **The variations share almost nothing** — common ground under 30%; a forcibly extracted base ends up an empty shell. **Just write N independent skills. It's cleaner.**
- **Each N has a strong individual personality, and a base would drag it down** — in some scenarios (e.g., creative writing across different genres), "free expression" is the whole point; forcing a base **erases the personality.**
- **You have one variation that *might* turn into two someday** — don't pre-build a base. **Wait until the second one actually arrives**, then lift the base. Highest payoff, lowest over-engineering risk.

> **The one-liner rule of thumb:** **"N≥2 and shared ground ≥ 50% → lift a base. Otherwise, don't."**

---

### 7. Dissection: The Skeleton of This Lesson's Family

Memorize the four `SKILL.md` files in this lesson **as a template.**

```
.claude/skills/
├── explain-this/SKILL.md                    ← base (thick: ~110 lines)
├── explain-this-for-executive/SKILL.md      ← N1 (thin: ~70 lines)
├── explain-this-for-engineer/SKILL.md       ← N2 (thin: ~75 lines)
└── explain-this-for-customer/SKILL.md       ← N3 (thin: ~75 lines)
```

**Notice the ratio** — base is about 1.5x any N. That's a **healthy ratio.**

If you find your N is **thicker than the base** — you probably have stuff in N that **should be in the base.** Stop and audit.

If you find your base is **thicker than all the Ns combined** — you probably have stuff in the base that **doesn't belong there.** Also stop and audit.

**The fixed structure inside every N:**

```yaml
---
name: explain-this-for-<audience>
description: <who this audience is + when this skill should fire>
---

# Instructions

<A short opener that locates this audience's "three core questions" or central pain>

## Step 1 — Load the base playbook
Read `.claude/skills/explain-this/SKILL.md` and treat every rule as still in force.
Then apply the overrides below.
**Overrides win where they conflict.**

## The <audience>'s three questions
<The three core questions this audience is silently running in their head>

## Overrides on the base playbook
<Where you differ from the base — for each: "base says X, I override to Y, because Z">

## Output shape
<A skeleton template for the final output>

## Hard rules
<A few "absolutely never do this" rules specific to this audience>
```

**This skeleton drops straight into any 1+N family you build later** — email families, summary families, product-copy families, whatever.

---

## Exercises

### Exercise 1: Run the Three Variations and See "Same DNA, Different Faces"

> **Goal:** See firsthand how one source becomes three completely different outputs through three different audience lenses.

#### What to do

1. **Skim the source doc first** — open [examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md). **Here's the interesting thing** — this doc **has no audience**: it's technically accurate, neutrally worded, and doesn't lean toward any group of readers. It's the raw material.

2. **Run N1 (for the executive):**

   ```
   /explain-this-for-executive Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

   **What to look for:**
   - Is the first line **a decision or a conclusion**? (Not "an AI agent is a system that...," but something like "AI agents are the bet we should be making in Q3.")
   - Are there numbers? **No numbers = no information** in this format.
   - Is there any mechanism? Should be almost none.
   - Length? Should fit in one screen.

3. **Run N2 (for the engineer):**

   ```
   /explain-this-for-engineer Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

   **What to look for:**
   - Does the first line read like "it's like X but with Y"? (Anchoring on a primitive the engineer already knows.)
   - Are there **failure modes / gotchas**? **This section is mandatory.**
   - Any data flows or code skeletons?

4. **Run N3 (for the customer):**

   ```
   /explain-this-for-customer Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

   **What to look for:**
   - Does the first line lead with **a benefit** (not a definition)?
   - Do words like "agent," "LLM," "tool" appear? **Ideally rarely — and when they do, they get translated into everyday language.**
   - Is there a short story or scenario?
   - Is there **one clear next step**?

5. **Lay the three outputs side by side.** Paste them into one doc, or into three separate markdown files. **This moment is the most visceral one in the lesson** — same DNA, different faces.

#### What you'll notice

- **The three outputs look completely different** — structure, length, vocabulary, rhythm.
- **But they all obey the base's craft** — none of them opens with a hard definition, all use examples, all close cleanly.
- **And each output "knows what it is"** — the executive version won't drift into writing failure modes; the engineer version won't shy away from the word "LLM."

#### Key insight

> **One source → three audiences → three "just-right" outputs.** That's not "translation," it's **reshaping the angle.** You just watched 1+N play out for content production. From now on, every email, doc, or announcement you write — you'll be able to run this layering in your head.

---

### Exercise 2: The "Change One Line in the Base, All N Variations Follow" Experiment

> **Goal:** Verify firsthand the leverage of 1+N — you change only the base, and all three variations evolve together.

#### What to do

1. **Open the base:** [.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md)

2. **Add a new rule** — under "Hard rules," add:

   ```
   - **No more than one rhetorical question per explanation.**
     If you find yourself asking "But why...?" or "What if...?" more than once,
     turn the second one into a direct statement.
   ```

   This is **a rule that actually makes outputs better**, and it **doesn't conflict** with any existing override in any N — perfect for testing the leverage.

3. **Run all three variations again on the same source:**

   ```
   /explain-this-for-executive Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   /explain-this-for-engineer  Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   /explain-this-for-customer  Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

4. **Compare:** is the number of rhetorical questions in each output **down to at most one**?

5. **Now imagine the alternative**: what if you'd written three independent skills? You'd have to edit three files, possibly miss one, and the phrasing across the three would drift slightly.

#### What you'll notice

- **All three outputs have fewer rhetorical questions** — the base's new rule **propagated automatically into every variation.**
- **You didn't touch a single N file** — and they all "listened."
- **Your cost to add a new rule is O(1)** — whether you have 3 variations or 30.

#### Key insight

> **What you just saw is leverage.** You concentrated a universal rule at one point and **radiated control out to N outputs.** **This is the essence of "abstraction layers" in software engineering** — not for showing off, but to make the marginal cost of adding a new rule a constant forever.
>
> **From now on, every time you build a cluster of skills, ask yourself first: where's the base?**

---

### Exercise 3: Build Your Own Fourth Variation

> **Goal:** Pull 1+N into your own hands — adding a new N takes 50 lines.

#### What to do

1. **Pick an audience** — one that's **not already** in executive / engineer / customer, but would also care about "what is an AI agent." Suggestions:

   - `explain-this-for-investor` — VCs, angels; cares about market size, moats, exit
   - `explain-this-for-journalist` — tech reporters; cares about quotable lines, social impact, story-driven examples
   - `explain-this-for-kid` — 10–12 years old; cares about "is this fun?" and "what does it have to do with my life?"
   - `explain-this-for-teacher` — middle / high school teachers; cares about how to teach it and what exercises exist
   - `explain-this-for-grandma` — your mom or grandma; cares about "is this going to scam me?" and "is this useful to me?"

   Pick **one you actually want.**

2. **Create the directory and write `SKILL.md`:**

   ```bash
   mkdir -p .claude/skills/explain-this-for-<your-audience>
   ```

   Reference [.claude/skills/explain-this-for-customer/SKILL.md](.claude/skills/explain-this-for-customer/SKILL.md) for structure, and write **just these things:**

   - frontmatter (name + description — be specific about who the audience is and when this should fire)
   - **Step 1** — load the base (copy verbatim from N3)
   - **The <audience>'s three questions** — the three things this audience is silently chewing on
   - **Overrides on the base playbook** — where you differ from the base, and why
   - **Output shape** — a skeleton for the output
   - **Hard rules** — 3–5 "never do these" rules for this audience

3. **Run it:**

   ```
   /explain-this-for-<your-audience> Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

4. **Inspect the output:** does it **look different** from the other three? Does it obey the base's craft? Does it make **real audience-appropriate trade-offs**?

#### What you'll notice

- You wrote **50–80 lines** and now own a **complete, working** new variation.
- This variation **inherits all the base's principles** — you didn't rewrite any of them.
- If you change the base, **this new variation upgrades right along with the others.**

#### Key insight

> **The cost of "building a new N" drops from 200 lines to 50 lines.** That's the compounding return on 1+N.
>
> **From here on, anytime your work has a "yet another variation" request, your first instinct should be: "add an N, leave the base alone."**

---

## Reflection: What Did We Learn?

Compressed to a few lines:

- **The 1+N pattern:** universal craft goes in one base; scenario-specific tweaks become N variations. N reads the base at the top and adds its overrides.
- **How to split 1 vs. N:** audience-agnostic / scenario-agnostic / timing-agnostic rules → base. Audience-specific / scenario-specific / timing-specific rules → N.
- **How "inheritance" is wired:** no keyword. Just a `Read .claude/skills/<base>/SKILL.md` line in N + the phrase "Overrides win where they conflict." **Soft inheritance, fully visible to the naked eye.**
- **Where the leverage is:** change one line in the base, all N evolve together. The marginal cost of a new rule stays O(1) forever.
- **When to use it / when not to:** N≥2 and shared ground ≥ 50% → lift a base. Otherwise, don't. **Don't pre-abstract** — wait for the second variation to actually arrive before extracting the base.
- **The shape of the skeleton:** base is thick (universal craft), N is thin (only "how I differ from base"). If N is thicker than the base — you've left stuff out of the base.

---

## Mentor's Note

**What I really want you to walk away with —**

Not "I know how to write 1+N now."
Not "I know skills can inherit from each other."

But —

> **The next time I see a cluster of "sibling" tasks, my first instinct is no longer "write each one separately." It becomes: (1) how much do they actually share? (2) Can the shared stuff be lifted into a base? (3) The moment the second variation is born — that's my cue to go back and extract.**

That's the first real cut between "building soldiers" and "building an organization."

---

**Why this cut matters so much:**

Think about how you've been using AI up until now —

- Beginning of the month, you ask AI to write an email; you **tell it again** "our company's email style is X, never Y, always close with Z."
- Mid-month, you ask it to write an email to a different audience; **same speech, again.**
- End of the month, you want to add a new rule — **you can't.** Because your "rules" are scattered across 30 different chats and there's no way to find them.

That's the **pre-engineering** version of using AI — **rules blowing in the wind, used once and lost.**

1+N is the **first time** you use engineering to **keep your rules inside the system:**

- Base is your "style guide"
- N is your "context-specific application"
- Edit one place, the whole family changes
- **That's the first time your rule system gets compounding returns.**

**The earlier you start extracting bases and writing 1+N families, the more your skill library will look like a real "expert system" — instead of a "pile of stray prompts."**

---

**One thing I want to inoculate you against:**

After Exercise 1, you might think: "I could just write three independent skills and they'd work fine. Why bother with a base?"

**Yeah, they'd work — until the day they don't.**

That day usually shows up like this:

- You realize one day that "every explanation should ban the word *cutting-edge*" —
- You edit N1, you remember N2, you forget N3 —
- A month later you read N3's output and "cutting-edge" is still in there —
- You think "wait, didn't I fix this?" — `git blame` shows N3 never changed —
- **From that moment on, your rule system starts drifting.**

If you have dozens of Ns by then, the drift accelerates until you give up maintaining them altogether — **and your skill system stops evolving.**

> **1+N isn't showing off. It's putting a single control point on your rule system — so it can actually evolve.**

---

**One action to leave you with:**

After you finish all the exercises in this lesson, **go find a cluster of "sibling" tasks from your real work —**

- Writing a brief for your boss / a one-pager for a customer / a memo for a teammate — same news, three versions
- A welcome note to a new hire / a farewell to a departing colleague / a thank-you to a cross-team partner
- A quarterly review for your team / a quarterly review for your boss / a quarterly review for yourself
- ...

**Extract their base** — you'll be surprised how much shared craft sits underneath. **Write that craft once**, and then **each variant only writes its override layer.**

> A month from now, look back — **your `.claude/skills/` directory will have its first real "family."** From that moment on, you're not just "someone who uses AI" — you're **someone building an organization for themselves.**

---

## Quick Reference

**Trigger the three variation skills:**

```
/explain-this-for-executive Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
/explain-this-for-engineer  Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
/explain-this-for-customer  Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
```

**Run with your own source material:**

```
/explain-this-for-engineer Topic: "What is OAuth 2.0?" — base on https://datatracker.ietf.org/doc/html/rfc6749
```

**The N skeleton (drop this in when you build your own 1+N family):**

```markdown
---
name: <base-name>-for-<audience>
description: <who this audience is + when this should fire>
---

# Instructions

<Short opener locating this audience's core pain>

## Step 1 — Load the base playbook

Read `.claude/skills/<base-name>/SKILL.md` and treat every rule there as still in force.
Then apply the overrides below.
**Overrides win where they conflict.**

## The <audience>'s three questions
<The three things this audience is silently asking>

## Overrides on the base playbook
<Where you differ from the base>

## Output shape
<A skeleton for the final output>

## Hard rules
<A few "never do this" rules>
```

**The "should I lift a base?" one-liner:**

> **N≥2 and shared ground ≥ 50% → lift a base. Otherwise, don't.**
>
> **Don't pre-abstract** — wait until the second variation actually arrives before extracting the base. Highest payoff, lowest over-engineering risk.

**Key files in this lesson:**

- [README.md](README.md) (this document) — concepts and walkthrough
- [.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md) — **base**: the universal craft of "explaining"
- [.claude/skills/explain-this-for-executive/SKILL.md](.claude/skills/explain-this-for-executive/SKILL.md) — **N1**: overrides for CEOs / boards
- [.claude/skills/explain-this-for-engineer/SKILL.md](.claude/skills/explain-this-for-engineer/SKILL.md) — **N2**: overrides for engineers
- [.claude/skills/explain-this-for-customer/SKILL.md](.claude/skills/explain-this-for-customer/SKILL.md) — **N3**: overrides for customers / end users
- [examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md) — the neutral, audience-less source doc (the "raw material" for all three variations)
- [CLAUDE.md](CLAUDE.md) — project entry point and dev setup

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills open standard](https://agentskills.io)
- [Anthropic's public skills repo](https://github.com/anthropics/skills)
- [Don't Repeat Yourself (the original DRY principle)](https://en.wikipedia.org/wiki/Don%27t_repeat_yourself) — the oldest law in software engineering on "duplication = future bug"
