# 06 - Skills That Call Each Other: Teaching Your Skills to Pass the Baton

> In this lesson, you're not building **a bag of independent skills** — you're building **a pipeline**: multiple skills sitting at the same level, but **each one knows who's upstream and who's downstream**. When a skill finishes its leg of the relay, it tells the user, "next, run X." Your skills stop being strangers to each other and start **handing off the work**. From now on, your `.claude/skills/` directory isn't just a "toolbox" — it's beginning to look like **a small team with a workflow.**

---

## Overview

Let's put the pain we're solving today right on the table:

> **Some things a single skill just can't do — not because it's not capable, but because the work itself genuinely needs "multiple perspectives taking turns."**
>
> **And you don't want one skill playing 5 different roles either — that turns into mush.**

Here's an example **every office worker has lived through.**

Say you have **a startup idea you haven't fully thought through.** You want to build a little tool called **LunchPilot** — every weekday at 11:30 a.m. it pushes you 3 lunch options (based on your mood, what you ate yesterday, your body signal for the week, and a 5-block radius around your office). You pick one in 30 seconds; the AI slowly learns your taste.

You tell yourself, *"That sounds pretty good."* And then what?

**You need to talk to a few different kinds of people:**

- **A VC** — who'll ask you: "Isn't this just Yelp / DoorDash with an AI layer on top? Where's the moat? What's your retention curve?"
- **A real user** — who'll say: "I already rotate the same 3 places every day, I'm not stressed. Where does this thing live? Do I have to download yet another app?"
- **A technical co-founder** — who'll squint: "Where does the cold-start data come from? An AI recommender with no data is just rolling dice."
- **And then yourself, a week later** — taking all those punches and writing a v2.

**This is a job a single skill cannot do well —**

- You **can't** have one skill play founder, VC, user, and CTO **simultaneously** — **the personas blur into each other.** The VC's "show me the numbers" sharpness gets diluted by the founder's "sell the vision" warmth, and **every voice ends up sounding the same.**
- You **also can't** have 4 independent skills **that don't know about each other** — after `/skeptical-investor` runs, **how does it know `/end-user` is next?** The user would have to memorize the order, and **one missed step and the whole stress-test breaks.**

**That's what this lesson's tooling solves:** multiple skills at **the same level**, collaborating, **each one knowing who's upstream and who's downstream.**

**The family you'll work with this lesson:** 4 role-skills + 1 shared "project state file":

- [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md) ← **shared state file** (your idea description lives here — we've pre-filled a LunchPilot example for you)
- [/founder](.claude/skills/founder) ← drafts the v1 pitch
- [/skeptical-investor](.claude/skills/skeptical-investor) ← stress-tests business logic from a VC's lens
- [/end-user](.claude/skills/end-user) ← stress-tests user value from a real customer's lens
- [/founder-revise](.claude/skills/founder-revise) ← absorbs both critiques and writes v2

**Here's what you'll see firsthand:** every time a skill finishes, **it tells you what to run next**. You don't memorize the workflow — **the workflow lives inside each skill.**

**But the most valuable thing this lesson installs isn't "I can build a pipeline now."** It's a new pair of glasses: **whenever you see a problem that needs more than one perspective to think through, your first instinct becomes "which skill runs which leg, and how do they hand off?"** That single cut means **you'll never again ask one skill to play 5 roles** — you'll **give each role its own home** and let them collaborate via a pipeline. That's the real line between "owning a toolbox" and "running a team."

---

## Learning Objectives

By the end of this lesson, you'll be able to:

1. **See the difference between "horizontal collaboration" and "vertical inheritance"** — lesson 05's 1+N is **vertical**: one base sits above N variations, and the Ns don't talk to each other. This lesson's pipeline is **horizontal**: multiple skills at the same level, but **with explicit upstream/downstream relationships.** **The two patterns solve different problems and don't replace each other.**
2. **Develop the judgment for "when to split work across multiple skills"** — one skill, one core persona, one core task. **The moment a job needs multiple personas, multiple lenses, or hand-offs between steps, it has to be split.** The earlier you make this cut, the cleaner every skill you write from there.
3. **Master the design of a "shared state file"** — `project-context.md` isn't a SKILL.md (it's not rules), it's **the current state of a project** (data). Every skill reads it; some skills write artifacts beside it — **that's how skills exchange information.**
4. **See how a skill "knows" who's downstream** — by **explicitly declaring it in `SKILL.md`**: "upstream is X, suggest the user run Y next." This is **soft invocation** — there's no programming-level function call, but the AI naturally suggests the next step when it finishes.
5. **Feel "one idea pressure-tested by four perspectives"** — you'll run the full pipeline on LunchPilot (or your own real idea) and **watch a half-baked idea get hammered into shape over four rounds.**
6. **Understand "why you can't let one skill play 5 roles"** — you'll run a **controlled experiment**: have one skill play all four roles in one go, and **feel viscerally what "personas blurring together" costs you.**
7. **Insert your own new role into the pipeline** — add a `/technical-cofounder` between `/end-user` and `/founder-revise`. **A new role just needs to know its own upstream and downstream — the whole pipeline reconnects automatically.**

---

## What You'll Build / Experience

All the skills in this lesson are **already wired up for you.** What you'll do is **worth more than writing code:**

1. **Fill out a `project-context.md`** — use the bundled **LunchPilot** example, or **fill out one for an idea you actually have** (highly recommended — this lesson will then literally help you stress-test something real).
2. **Run the four skills in order** — `/founder` → `/skeptical-investor` → `/end-user` → `/founder-revise`. As each finishes, **it'll suggest the next one to run.**
3. **Read all four `SKILL.md` files** — feel how each one declares its upstream / downstream. This is your **template for writing pipeline skills of your own.**
4. **Run the "one skill plays every role" counter-experiment** — and **see for yourself** how much each voice gets diluted when you cram them all into one prompt.
5. **Add your own `/technical-cofounder` to the pipeline** — 50 lines is enough. You'll discover that **adding one new leg** costs you an order of magnitude less than "redo the whole pipeline."
6. **Train the "relay eye"** — start seeing "this thing is really a pipeline" patterns in your own work.

---

## Key Concepts

### 1. This Lesson vs. Lesson 05: Horizontal Collaboration vs. Vertical Inheritance

Let me draw the boundary with lesson 05 first — **this is the easiest thing to confuse.**

**Lesson 05's 1+N is "vertical inheritance":**

- One base sits above, governing N variations
- The N variations **don't know each other exists**
- You can run N1 without knowing where N2 and N3 live
- **The relationship is one-way: N reads the base; the base doesn't know N**

**Lesson 06's pipeline is "horizontal collaboration":**

- Multiple skills at **the same level** — no one is governing anyone else
- But **there's a relay relationship from front to back**: A finishes, B picks up, B finishes, C picks up
- Each skill **explicitly knows**: "my upstream is X, my downstream is Y"
- **The relationship is a two-way chain: A → B → C → A'**

> **Key insight:** **1+N solves "lots of skills look similar"; the pipeline solves "one job needs multiple skills relaying."** They **don't replace each other** — and **they're often used together** — each leg in your pipeline might itself be a variation in some 1+N family. But today, we're focused only on the horizontal-collaboration cut.

> **Analogy:** Lesson 05's 1+N is like **"corporate HQ + franchise locations"** — HQ sets the rules, each location executes. **Lesson 06's pipeline is like a 4x100m relay team** — four runners, **no coach in the middle**, but **each runner knows exactly who they're handing the baton to**. The first pattern enforces "rule consistency"; the second enforces "smooth hand-offs."

---

### 2. Why You Can't Let One Skill Play Every Role: Persona Blur + Perspective Decay

You might be thinking: "Writing 4 skills feels like overkill. Why not have one skill play founder, VC, user, and CTO **section by section** in a single output?"

**Sounds efficient. It's actually the cautionary tale of this lesson.** Three things happen:

**(1) Persona blur** — one skill playing 4 roles **unconsciously averages them out.** The VC's edge and the founder's warmth **cancel each other**, and **every voice ends up sounding "moderately reasonable."** **The sharp parts get sanded smooth** — and the stress-test is gone.

**(2) Perspective decay** — when an AI writes 4 perspectives in one output, **it phones in the later ones.** The first persona (founder) gets the most attention; by the fourth (CTO) you usually get two or three perfunctory lines. **It's not laziness — attention is a finite resource.** Cram 4 personas into one response and each gets 1/4 of the model's "thinking budget."

**(3) Context contamination** — in the same conversation, after the founder has already laid out the pitch in glowing terms, **the AI playing VC next has been "half-sold by itself"** — it **unconsciously avoids the sharpest questions.** **The very parts most worth challenging get politely skipped.**

> **Splitting them isn't "for elegance" — it's "so each role can commit 100% to its own persona":**
>
> - One skill, one core persona → the AI commits fully to that one voice → the role's output is **complete, sharp, distinctive**
> - Multiple skills, one each → **separated by conversation boundaries** → the VC doesn't get infected by the founder's enthusiasm (it **never saw** the founder's process; it only sees the finished pitch artifact)

> **Analogy:** A brainstorming meeting at your company.
>
> - **The bad version** — you ask one person to play "investor / user / engineer / founder" in turn. That person **plays it safe** — they know they're about to play the founder, so they don't dare push the VC voice too hard, lest they have to argue with themselves a minute later.
> - **The normal version** — you bring in **4 different people** for the 4 roles. **The investor actually pushes hard** — because they're not also responsible for defending the founder.
>
> **That's why stress-testing has to be "split across people" — not because it looks nicer, but because each voice has to actually have an edge.**

---

### 3. The Shared State File: `project-context.md` Isn't a Base — It's "Current Project State"

You might wonder: "So how do multiple skills exchange information? Surely I shouldn't have to retype my idea every time?"

**Right — that's what `project-context.md` is for.** But first let me draw the line between it and lesson 05's base:

**Lesson 05's base `SKILL.md`: shared "rules"**

- Content: *how to explain* (universal principles for explaining clearly)
- Who writes it: you (the skill designer)
- Who reads it: every N reads it at runtime
- Nature: **rules** — telling the AI **"how to do it"**

**Lesson 06's `project-context.md`: shared "state"**

- Content: *what the project is* (what your idea looks like, who the user is, current stage, what you want feedback on)
- Who writes it: **the user** (you) — fill it out by hand before running anything
- Who reads it: all four skills read it
- Nature: **data** — telling the AI **"what the work is about"**

> **The clean cut:** the base is **"the script for how to do something"**; project-context is **"the briefing on the thing you're doing it to."** Both are "shared," but **what they share is fundamentally different in kind.**

**What does `project-context.md` look like?** See the example we pre-filled for you at [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md):

```markdown
# Project Context: LunchPilot

## The idea (one paragraph)

A daily AI lunch recommender for office workers. Every day at 11:30,
it pushes 3 lunch options based on: today's mood, yesterday's lunch
(no repeats), this week's body signal (light/heavy), and a 5-block
radius from your office. You pick one in 30 seconds; the AI learns.

## Target user
- Urban office workers, ages 25–40
- Eat out for lunch 3–5 days a week
- "Decision fatigue" — 5–15 min daily on what to eat

## Current stage
Idea-stage. No code, no users. Just a hunch.

## What I want feedback on
- Is "lunch decision fatigue" a real pain — or am I overthinking it?
- Does AI add value, or is this just a fancier Yelp?
- What's the moat? Why won't Yelp/DoorDash add this in a week?
```

**Three things to notice:**

1. **The structure is simple** — one idea paragraph, target user, current stage, what you want feedback on. **No magic format.**
2. **It's not a `SKILL.md`** — it's just a plain markdown data file.
3. **Every skill reads it on startup** — so **all roles work off the same source of truth**, not "founder pitched version A while VC critiqued version B."

**`project-context.md` also serves a second job: holding artifacts.**

As the pipeline progresses, new files land next to it:

- `/founder` finishes → `pitch-v1.md`
- `/skeptical-investor` finishes → `investor-critique.md`
- `/end-user` finishes → `user-reaction.md`
- `/founder-revise` finishes → `pitch-v2.md`

**Downstream skills read upstream skills' artifact files** — that's literally what the "baton" is. **There's no magical "call" — it's just reading a file.**

> **Key insight:** **Skill-to-skill collaboration is, at its core, "everyone sharing the same folder"** — every skill reads `project-context.md`, earlier skills write artifacts next to it, later skills read those artifacts. **No function calls, no APIs — just "files as batons."**
>
> This **almost-too-simple-to-be-engineering** design is actually a feature — **every hand-off is visible to the human eye**. When something breaks, you just open the file and look.

---

### 4. How a Skill "Knows" Its Downstream: Declare It Explicitly in `SKILL.md`

This is the **most technically important section** of this lesson.

> **In Claude Code, there's no "function call" between skills. The way one skill "invokes" another is by explicitly suggesting the next one in its own `SKILL.md` — "after running me, please run X."**

Open [.claude/skills/founder/SKILL.md](.claude/skills/founder/SKILL.md) and look at the end:

```markdown
## Pipeline position

**Upstream:** None (this is the entry point).
**Reads:** project-context.md
**Writes:** pitch-v1.md

## Downstream skills

After completing the pitch, suggest the user run these next, in order:
1. /skeptical-investor — to stress-test the business logic
2. /end-user — to stress-test the user value
3. /founder-revise — once both critiques are in
```

`/skeptical-investor` has a similar block at the end:

```markdown
## Pipeline position

**Upstream:** /founder (must have produced pitch-v1.md first)
**Reads:** project-context.md, pitch-v1.md
**Writes:** investor-critique.md

## Downstream

After writing your critique, suggest the user run /end-user next
(if not done), or /founder-revise (if all critiques are collected).
```

**These blocks do three things:**

1. **State the position clearly** — who's upstream, who's downstream, what files this leg reads, what files it writes
2. **Let the AI proactively suggest the next leg** — the user doesn't memorize the order; **the AI tells them "next, run X."**
3. **Let a human read the whole pipeline at a glance** — open one `SKILL.md` and **you know exactly where this leg stands.**

> **Key insight:** This kind of "invocation" is **soft invocation / explicit suggestion** — the AI tells the user what to run next, but **the AI doesn't run the next skill itself.**
>
> **This "soft invocation" is the most beginner-friendly version of skill-to-skill orchestration**: no magic, no "AI secretly invokes another skill." **The user always knows which skill is running right now and which one is coming next.** **The control stays in the user's hands.**

> **Analogy:** Going to the DMV to renew your license.
>
> - Window 1 (paperwork) — when you're done, **the clerk tells you**: "Now go to Window 3 for your photo."
> - Window 3 (photo) — when you're done, **the clerk tells you**: "Now go to Window 5 to pay."
> - Window 5 (payment) — when you're done, **the clerk tells you**: "Now go to Window 7 to pick up your receipt."
>
> **Every clerk knows the next stop** — but **the clerks don't walk you there**, they **tell you** where to go. **That's exactly what soft invocation between skills looks like** — each skill ends by telling you "next, run X," but **you run the next one yourself.**

---

### 5. The Real Power Move: Every Leg Is Independently Editable and Independently Reusable

You might be thinking: "OK, so this lesson is basically 'teach the AI to run a few skills in order.'"

**No. The real power of the pipeline is these next two things —**

#### (a) Every leg can be edited and run independently

One day you decide `/skeptical-investor` isn't sharp enough — **you edit only that one file**, the other three skills are unchanged, and the whole pipeline runs the same way.

If you'd written "one monster skill that plays all 4 roles" — **when you edit the VC section, you might accidentally break the founder section.** The whole prompt is a black box, and **every change means re-running the entire pipeline to see if anything else broke.**

> **Splitting them = each leg becomes an independently maintainable unit.** This is the essence of **modularity** in software engineering — **local changes don't cascade.**

#### (b) Every leg can be **reused independently**

`/skeptical-investor` isn't tied to LunchPilot — **any idea you want to pressure-test**, you swap `project-context.md` and **it just works.** **That leg has become a "plug-and-play part."**

If you'd built a "monolithic monster skill" — **it can only run the whole pipeline.** Want to invite just the VC to roast a different idea? **You can't** — the VC voice is locked inside that monster.

> **Splitting them = each leg becomes an independently reusable part.** You'll appreciate this more over time — **your skill library will start growing a collection of "character parts"**: investor, user, technical co-founder, salesperson, lawyer… The next time you have a new idea, you can **pick and mix** a few of these into a new pipeline, **instead of writing from scratch.**

> **Analogy:** A restaurant kitchen.
>
> - **One chef does everything from shopping to plating** — anything goes wrong, **the whole dish starts over**; that chef can only serve this one dish, **they can't help on another line.**
> - **An assembly-line kitchen: separate stations for shopping, prep, cooking, plating** — if prep mis-cuts something, **the cook catches it immediately and asks for a re-cut** (each station is independently debuggable); today's prep cook **can step over to another line and help prep there** (each station is independently reusable).
>
> **The split exists so each station is "specialized, swappable, reusable."** This is the line between "running a one-person operation" and "running a real kitchen."

---

### 6. The Other Side of the Wisdom: When **Not** to Use a Pipeline

Any pattern, misapplied, is worse than not using it at all. The pipeline is no exception.

**Bad fits for a pipeline:**

- **The task itself doesn't need multiple perspectives or roles** — like "translate a paragraph" or "summarize an article." **One skill handles it.** Forcing it into a pipeline is over-engineering.
- **The order is unstable or you frequently skip steps** — pipelines work for "A → B → C, most of the time, in that order." If you **routinely jump from A to C, or from B back to A**, what you want is a **"coordinator pattern"** (a future lesson), not a plain linear pipeline.
- **A later leg doesn't actually need the earlier leg's output** — if B doesn't need to look at A's artifact, **A and B aren't in a pipeline relationship** — they're **two independent tasks** that should be two skills that don't know about each other.

**Common pipeline-design mistakes:**

- **The shared state file grows into a monster** — at first `project-context.md` is a clean 4–5 sections, then you keep adding "and this too, and that too" — **and it bloats into 50 sections.** **Symptom:** every skill reads it, but each skill **uses only a small slice** — information waste. **Fix:** put "things every skill needs" in `project-context.md`; put "things only one leg needs" in that leg's own artifact file.
- **Downstream "pretends" to read upstream** — the downstream `SKILL.md` says "read `pitch-v1.md`," but in practice the AI skims it and the output **doesn't engage with anything specific from pitch-v1**. **Symptom:** swap in a completely different `pitch-v1.md` and the VC's critique is suspiciously similar. **Fix:** in the `SKILL.md`, **require** the VC to quote at least 2 specific lines from `pitch-v1.md` in its output.
- **Each leg "tries to do too much"** — the VC, while critiquing, helpfully rewrites the pitch on the side. **Symptom:** the VC has crossed into `/founder-revise`'s job. **Fix:** add a hard rule to the VC's `SKILL.md`: **"Don't rewrite the pitch. Output critique only."**

> **The one-liner test:** **"Multiple perspectives / multiple roles / explicit hand-offs → pipeline. Otherwise, one skill is enough."**

---

### 7. Dissection: The Skeleton of This Lesson's Pipeline

Memorize these 4 `SKILL.md` files **as a template:**

```
.claude/skills/
├── founder/SKILL.md              ← entry: draft the pitch
├── skeptical-investor/SKILL.md   ← critique leg 1: business logic
├── end-user/SKILL.md             ← critique leg 2: user value
└── founder-revise/SKILL.md       ← exit: absorb critiques, write v2
```

**The "pipeline declaration" block every `SKILL.md` needs:**

```markdown
---
name: <skill-name>
description: <what role this skill plays in the pipeline + when to trigger it>
---

# Instructions

<core persona description: who they are, how they see the world, voice and style>

## Pipeline position

**Upstream:** <which skill comes before this one> (must have run first; this leg reads its artifact)
**Reads:**    <which files this leg reads at runtime>
**Writes:**   <which file this leg produces>

## Step 1 — Read inputs

1. Read `project-context.md`
2. Read `<upstream-output.md>`

## Step 2 — Do the work

<concrete instructions for what this role should do, and just as importantly, what it should NOT do>

## Step 3 — Write output

Write your output to `<your-output.md>` with this structure:
<skeleton of the artifact>

## Downstream skills

After completing, suggest the user run these next:
- /<next-skill> — <why it's the next leg>
```

**You can drop this skeleton straight into your own pipelines** — whether you're building a "pressure-test team," a "content factory," or a "customer support flow."

---

## Exercises

### Exercise 1: Run the Full "Product Pressure-Test" Pipeline

> **Goal:** Watch a half-baked idea get hammered into shape over four rounds of pressure-testing.

#### What to do

1. **Open [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md)** — this is the example we pre-filled for you (the LunchPilot product idea). **Read it once** so you have a rough sense of what this idea is.

2. **Run `/founder`:**

   ```
   /founder examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **What to watch for:**
   - It'll read `project-context.md` and write a `pitch-v1.md` into that folder.
   - **At the end** — it'll **proactively tell you** "next, run `/skeptical-investor`."
   - **Open `pitch-v1.md`** — feel the founder's "sell the vision" voice.

3. **Run `/skeptical-investor`:**

   ```
   /skeptical-investor examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **What to watch for:**
   - It reads `project-context.md` **and** `pitch-v1.md`, writes `investor-critique.md`.
   - **Open `investor-critique.md`** — feel the VC's "show me the numbers" edge.
   - **At the end** — it'll suggest you run `/end-user` next.

4. **Run `/end-user`:**

   ```
   /end-user examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **What to watch for:**
   - It reads `project-context.md` + `pitch-v1.md` — **but deliberately NOT the VC's critique** (the user perspective has to stay independent of the investor's frame).
   - It writes `user-reaction.md` — a "purely lived-life" kind of skepticism.
   - **At the end** — it'll suggest running `/founder-revise`.

5. **Run `/founder-revise`:**

   ```
   /founder-revise examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **What to watch for:**
   - It reads **all** the previous files: `project-context.md`, `pitch-v1.md`, `investor-critique.md`, `user-reaction.md`.
   - It writes `pitch-v2.md` — **the new version that absorbs the critiques.**
   - **Open `pitch-v2.md` and `pitch-v1.md` side by side** — feel this moment: **"one paragraph got pressure-tested into a pitch that can take a punch."**

#### What you'll notice

- **Every skill tells you what to run next** — you **never memorize the order**; the workflow flows forward on its own.
- **Every role is fully itself** — the VC is genuinely VC (numbers, moat, exits), the user is genuinely user ("do I have to download yet another app"), and **they don't soften each other's blows.**
- **v2 and v1 side by side make the difference obvious** — v1 is conviction; v2 has actually answered the hard questions. **That delta is what the pipeline produced.**

#### Key insight

> **You just watched something a single skill cannot do** — one idea, audited by four independent personas, producing an output **worth more than the sum of those four people working separately.** **This isn't addition — it's multiplication.** From now on, when you build a skill, your first instinct isn't just "I'll build a skill that does X" — it's **"how many perspectives does X actually need? How many legs to get there?"**

---

### Exercise 2: Use the Pipeline to Pressure-Test **Your Own** Real Idea

> **Goal:** Turn this lesson from a tutorial into a tool — **actually help you think through something on your mind.**

#### What to do

1. **Pick an idea of your own** — doesn't have to be a startup idea. **Anything you have "a hunch about but haven't fully thought through":**
   - A side project you've been considering
   - A workflow change you want to push through at work
   - A family decision you want to think through (moving, school choice, buying a house)
   - An essay or post you want to write

2. **Create a new folder:**

   ```bash
   mkdir -p ~/Documents/my-pitch
   ```

3. **Fill out your own `project-context.md`** — following the LunchPilot format:

   - `## The idea` — one paragraph describing what you want to do
   - `## Target user` — who it's for / who's affected
   - `## Current stage` — where you are right now
   - `## What I want feedback on` — the 3 things you most want pressure-tested

4. **Run the 4 skills in order:**

   ```
   /founder ~/Documents/my-pitch
   /skeptical-investor ~/Documents/my-pitch
   /end-user ~/Documents/my-pitch
   /founder-revise ~/Documents/my-pitch
   ```

5. **Read `pitch-v2.md`** — and **be honest with yourself:** did the critiques surface anything you hadn't already thought of? Is v2 sturdier than your original framing?

#### What you'll notice

- **This is the moment the lesson stops being practice and becomes a tool** — you're not rehearsing, you're actually running a brainstorming session on yourself.
- **80% of people will find that either the VC or the user surfaced** a question they'd been avoiding — **a doubt that had been floating in their head for a while without forming into words.**
- **You'll want to run it again** — feed v2 back as v1 and do another round, get a v3. **That's why building pipelines is worth it.**

#### Key insight

> **The most valuable moment in a pipeline isn't the technical "wow, that's cool" moment — it's the moment you actually get helped by something you built yourself.** Once that happens once, your whole posture toward skill-building shifts — **you start building for yourself, not just "practicing."** **That moment is the real line between "person who uses AI" and "person who builds an AI team for themselves."**

---

### Exercise 3: Slot a New Role `/technical-cofounder` Into the Pipeline

> **Goal:** Feel firsthand that "adding one new leg" is an order of magnitude cheaper than "rebuilding the whole pipeline."

#### What to do

1. **Decide where `/technical-cofounder` should go:**
   - **Between `/founder` and `/skeptical-investor`?** Doesn't fit — the technical co-founder should react to the pitch and call out feasibility issues, **but the VC doesn't need to wait for engineering feedback first.**
   - **Between `/end-user` and `/founder-revise`?** Fits — **that way `/founder-revise` can absorb business + user + engineering feedback all at once.**

   **Decision: insert it after `/end-user` and before `/founder-revise`.**

2. **Create the directory and write the `SKILL.md`:**

   ```bash
   mkdir -p .claude/skills/technical-cofounder
   ```

   **Use `/skeptical-investor`'s skeleton as your starting point**, and write just these things:

   - **frontmatter:** name + description (when this skill should trigger)
   - **Persona:** an 8-year-experience technical co-founder who cares about cold-start data, model feasibility, whether an MVP can ship in 3 months, and tech debt
   - **Pipeline position:**
     - Upstream: `/end-user` (must have run first)
     - Reads: `project-context.md`, `pitch-v1.md`
     - Writes: `tech-critique.md`
   - **Step 1-2-3:** which files to read / what to do / where to write
   - **Downstream:** suggest the user run `/founder-revise` next

3. **Also edit the two neighbors' `SKILL.md` files** — this is the "cost" of the pipeline pattern:

   - **`/end-user/SKILL.md`** — change the "Downstream skills" line from `/founder-revise` to `/technical-cofounder`
   - **`/founder-revise/SKILL.md`** — add `tech-critique.md` to the "Reads" line; and update the instructions to say "absorb the technical feedback into v2 as well"

4. **Run the new pipeline** (re-use LunchPilot or your own idea):

   ```
   /founder ...
   /skeptical-investor ...
   /end-user ...
   /technical-cofounder ...     ← the new leg
   /founder-revise ...
   ```

5. **Compare v2** — this time's v2, compared to Exercise 1's, **has gained explicit responses to technical-feasibility concerns.**

#### What you'll notice

- You wrote a **50–80 line `SKILL.md`** — and now your pipeline has one more leg.
- You **didn't touch the core content of founder, investor, or end-user** — you only touched the upstream/downstream declarations in two neighbors. **That's the value of "local edits."**
- If you'd written "one monster skill playing 4 roles" — **adding a technical co-founder perspective** would mean **editing the monster's core prompt** — **much riskier.**

#### Key insight

> **The cost of adding one leg = writing one new `SKILL.md` + editing two neighbors' upstream/downstream declarations.** That's O(1) — **regardless of how long your pipeline already is.**
>
> **From now on, anytime your work calls for "another perspective" or "another step,"** your first instinct should be: **"write one new leg, edit two neighbors, leave everything else alone."**

---

## Reflection: What Did We Learn?

Compressed to a few lines:

- **The pipeline pattern:** multiple skills at the **same level** collaborating, **each one knowing its own upstream and downstream.** When a leg finishes, the AI suggests the next one — the user doesn't memorize anything.
- **The boundary with 1+N:** 1+N is "vertical inheritance" (shared rules); the pipeline is "horizontal collaboration" (shared context + relay hand-offs). **They don't replace each other — they often combine.**
- **Why you must split:** one skill playing many roles = persona blur + perspective decay + context contamination. **Splitting = letting each role commit 100% to its own voice.**
- **How "invocation" works:** no function calls — **explicitly declare upstream/downstream in `SKILL.md` + the AI tells the user what to run next when it finishes.** **Soft invocation, control stays with the user.**
- **What's shared, how it's shared:** one **project state file** (`project-context.md`) — every skill reads it; **earlier legs' artifacts land beside it, later legs read those artifacts.** **Files are the batons.**
- **Where the leverage is:** every leg is **independently maintainable** and **independently reusable** — adding a new leg is ~50 lines. **Don't rebuild the whole pipeline.**

---

## Mentor's Note

**What I really want you to walk away with —**

Not "I can build pipeline skills now."
Not "I know skills can relay to each other."

But —

> **The next time I see something that needs multiple perspectives to think through, my first instinct stops being "let me ask an AI about it" and becomes: (1) how many personas does this actually need? (2) Is there a natural order between them? (3) Make each persona its own skill and let them relay. Don't ask one AI to carry all of it — let a team take turns.**

That's the first real cut between "using an AI tool" and "building an AI team."

---

**Why this cut matters so much:**

Think about how you've been using AI up to now —

- "Help me evaluate this idea" — the AI gives you **a piece of analysis that's kind of like a VC, kind of like a user, kind of like a technologist — but none of them deeply.**
- "Now do it again from a VC's perspective" — the AI rewrites, **but the previous tone is still bleeding through — the VC isn't sharp enough.**
- "Now from a user's perspective" — same thing, **the user isn't grounded enough.**
- Three rounds in, you have to **manually stitch** the three outputs together — **exhausting, and easy to miss things.**

**This is most people's "pre-pipeline" version of using AI** — **one generalist playing every expert** — and every expert ends up mediocre.

The pipeline is the **first time** you make AI actually function as a team:

- Each role has **its own `SKILL.md`** — no persona dilution
- Each role **sees only what it should see** — no perspective contamination
- After running, **the AI hands off automatically** — you're not the workflow babysitter
- **Editing one role doesn't affect the others** — maintainable, reusable

**The earlier you start thinking this way, the sooner your AI usage upgrades from "consult a brain trust" to "run a team."**

---

**One thing I want to inoculate you against:**

After Exercise 1, you might think — **"Great, I'll turn everything into a pipeline now."**

**Don't.** **Every pattern has a cost.**

The pipeline's cost is **"coordination overhead":**

- You have to design the format of `project-context.md`
- You have to decide what artifact files land where
- You have to write upstream/downstream declarations for every skill
- The user has to run N skills in order

**Only when the task really does need multiple perspectives + an explicit order are these costs worth it.** **If a single skill can do the job in one shot — don't split it.**

**The one-line test** (one more time): **"Multiple perspectives / multiple roles / explicit hand-offs → pipeline. Otherwise, one skill is enough."**

---

**One action to leave you with:**

After you finish every exercise in this lesson, **go find something in your real work that "needs multiple perspectives to think through" —**

- A **major decision** (whether to switch jobs / move cities / start a company)
- A **proposal that has to clear multiple reviewers** (a quarterly plan, a product spec, a marketing campaign)
- A **decision where multiple roles have opinions** (a family dinner plan, a renovation choice, a school for your kid)
- ...

**Write it as a `project-context.md`, build 3–4 corresponding role skills, and run them once.** You'll be surprised how many "questions you'd been avoiding" get teased out.

> **A month from now, look back** — **your `.claude/skills/` will have its first real "team."** From that moment on, you're not "someone who uses AI" — you're **"someone who built an AI team for themselves, and lets that team think problems through with them."**

---

## Quick Reference

**The full pipeline, in order:**

```
/founder examples/06-Skills-That-Call-Each-Other/lunchpilot
/skeptical-investor examples/06-Skills-That-Call-Each-Other/lunchpilot
/end-user examples/06-Skills-That-Call-Each-Other/lunchpilot
/founder-revise examples/06-Skills-That-Call-Each-Other/lunchpilot
```

**Run on your own idea** (put a `project-context.md` in any folder):

```
/founder ~/Documents/my-pitch
/skeptical-investor ~/Documents/my-pitch
/end-user ~/Documents/my-pitch
/founder-revise ~/Documents/my-pitch
```

**Pipeline `SKILL.md` skeleton** (copy this when you build your own pipelines):

```markdown
---
name: <skill-name>
description: <what role this skill plays in the pipeline + when to trigger>
---

# Instructions

<core persona — one paragraph: who they are, how they see the world, voice>

## Pipeline position

**Upstream:** <upstream skill>
**Reads:**    project-context.md, <upstream-output.md>
**Writes:**   <your-output.md>

## Step 1 — Read inputs
1. Read project-context.md
2. Read <upstream-output.md>

## Step 2 — Do the work
<concrete instructions: what to do, what not to do>

## Step 3 — Write output
Write to <your-output.md> with this structure:
<artifact skeleton>

## Downstream skills

After completing, suggest the user run:
- /<next-skill> — <why>
```

**The "should this be a pipeline?" one-liner:**

> **Multiple perspectives / multiple roles / explicit hand-offs → pipeline.**
>
> **Single perspective / single role / one pass is enough → just one skill.**

**Key files in this lesson:**

- [README.md](README.md) (this document) — concepts and walkthrough
- [.claude/skills/founder/SKILL.md](.claude/skills/founder/SKILL.md) — **Leg 1**: draft the v1 pitch
- [.claude/skills/skeptical-investor/SKILL.md](.claude/skills/skeptical-investor/SKILL.md) — **Leg 2**: investor-perspective critique
- [.claude/skills/end-user/SKILL.md](.claude/skills/end-user/SKILL.md) — **Leg 3**: user-perspective skepticism
- [.claude/skills/founder-revise/SKILL.md](.claude/skills/founder-revise/SKILL.md) — **Leg 4**: absorb critiques, write v2
- [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md) — LunchPilot example context
- [CLAUDE.md](CLAUDE.md) — project entry point and dev setup

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills open standard](https://agentskills.io)
- [Anthropic's public skills repo](https://github.com/anthropics/skills)
- [Unix philosophy: Do one thing and do it well](https://en.wikipedia.org/wiki/Unix_philosophy) — "Write programs that do one thing and do it well. Write programs to work together." The spiritual ancestor of the pipeline pattern.
