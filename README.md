# 03 - Skill as a Workflow: From "One Prompt" to "A Whole Process With Rhythm"

> In this lesson, what you'll build isn't another "named prompt" — it's **a full multi-step workflow**. A skill that decomposes a task the way a real human expert would, delivers a separate artifact at each step, and pauses for your feedback in between.

---

## Overview

Let's put the problem we're solving today right on the table:

> **When a task is genuinely "split-into-stages" by nature, asking AI to nail it in one shot is structurally bad.**

Here's the most ordinary example imaginable:

You want to pick up something new — maybe Texas BBQ, maybe guitar, maybe personal finance, maybe machine learning. **You cannot just walk up to AI and say, "help me learn BBQ," and expect it to hand you back a perfect study plan in thirty seconds.**

Why not? Because that single ask hides **three completely different kinds of judgment** stacked on top of each other:

1. **First, understand the map of the field** — what regional styles exist? What's the entry path? What's the stuff beginners always get wrong?
2. **Then curate the right resources for *you*** — do you want to read first or get hands-on first? How many hours a week do you really have? What do you already know?
3. **Only then, schedule** — slot those resources into a realistic weekly plan based on your actual time budget.

If you ask AI to do all three in one shot, **it flattens them, blends them together, and phones in every layer** — giving you "a thing that looks comprehensive but where no single step is actually usable."

That's **the ceiling of a single-prompt skill.** What this lesson hands you is a tool for taking tasks that *should* be broken into steps and **actually breaking them into steps** — a skill whose insides are a **multi-step, paced, feedback-aware** workflow.

The star of this lesson is a skill called [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan). **Inputs:** what you want to learn, your starting point, your weekly time budget. **Outputs:** three distinct documents — a landscape map of the topic, a curated resource shortlist, and a week-by-week schedule. It **forces** the AI to separate those three pieces of judgment, do each one properly, and **pause in the middle to listen to you**.

---

## Learning Objectives

By the end of this lesson, you'll be able to:

1. **See the structural difference between a workflow skill and a single-prompt skill** — the former isn't just "a longer prompt," it changes the AI's mode from "one shot" to "step-by-step collaboration."
2. **Read a workflow skill and see how it's built** — open the SKILL.md for [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) and recognize that step decomposition, artifact structure, and the handoffs between steps are where the real muscle lives.
3. **Actually run one end to end** — use [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) on something you genuinely want to learn, and walk away with a real plan.
4. **Train an eye for "workflow shape"** — start spotting which tasks in your life are workflow-shaped and which are one-shot-shaped.
5. **Understand why the *pauses* between steps are the real value** — the steps themselves aren't what makes a workflow expensive to replicate; it's the deliberate handoff where user feedback enters the loop.

---

## What You'll Build / Experience

You don't need to build a skill from scratch this time — [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) is already in the repo. Your job is more important:

1. **Run it for real.** Pick something you actually want to learn but haven't gotten around to, and produce all three documents — landscape map, resource shortlist, weekly plan. **This isn't homework — it's a personal asset.** When you finish, you take the plan with you.
2. **Read its SKILL.md.** Get a feel for how a workflow skill is wired together. This is **the template you'll use later** when you build your own.
3. **Train your "workflow eye."** In Exercise 2, you'll comb your own life and work for at least one task that should be split into steps — but which you've been muddling through with one-shot prompts.

---

## Key Concepts

### 1. Single-Prompt Skill vs. Workflow Skill: Where the Real Difference Lives

You already know what a single-prompt skill looks like:

> *"You're a summarization expert. Take this content and return a summary in this format."* — one input, one output. **All the judgment crammed into one AI turn.**

A workflow skill is different. Inside it lives **a sequence of AI turns**, and each turn has:

1. Its own **goal** (the sub-question it's solving)
2. Its own **input** (from the user or the prior step's output)
3. Its own **artifact** (a specific, structured document)
4. And then it **pauses and waits for user feedback** before moving on

Why is that a qualitative change, not a quantitative one? Because **a lot of real tasks are inherently multi-turn** — one AI response can't simultaneously give you the panoramic understanding *and* the specific action plan. **Crammed into one turn, every layer of judgment gets diluted.**

> **Analogy:** You're remodeling your kitchen. You hire a contractor.
>
> - **The bad version:** You say "remodel my kitchen." Two days later they come back with blueprints, a budget, and a Gantt chart, all done. **You'll almost certainly hate at least one of them** — because they never confirmed whether you cook every night, whether kids run around the island, or whether your budget tops out at 30K or 80K.
> - **The good version:** They talk with you first (**Step 1: understand the brief**), come back with three style direction boards for you to pick from (**Step 2: lock the direction**), and only then produce construction drawings (**Step 3: execute**). Between every step, they **stop and listen**.
>
> A workflow skill is "good contractor behavior" applied to AI. **It's not about making AI never miss — it's about making AI stop at the right moments and put judgment back in your hands.**

---

### 2. Anatomy of [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan): What a Workflow Actually Looks Like

Pop open [.claude/skills/plan-a-learning-plan/SKILL.md](.claude/skills/plan-a-learning-plan/SKILL.md) and you'll see it neatly written out as **Step 0 / Step 1 / Step 2 / Step 3**:

- **Step 0 — Collect inputs**
  - Ask in **one** message: What do you want to learn? Where are you starting from? How much time per week (honestly)?
  - Key rule: **don't drip the questions out one at a time** — that's a terrible experience.
  - Then **echo the inputs back** so the user can confirm before things start.

- **Step 1 — Produce a Landscape Map**
  - This document answers **one** question: what does this field actually look like?
  - It contains: the main sub-areas, the authoritative voices, the common beginner traps, and **what you can safely skip for now**.
  - When it's done, the AI **stops and asks**: *"Does this map roughly match what you expected? Anything you want zoomed in or out before we pick resources?"*
  - Your feedback feeds directly into Step 2.

- **Step 2 — Produce a Curated Resource Shortlist**
  - Not a Google search dump — **3–5 resources, in the order you should consume them**, each there for a defensible reason.
  - Every entry answers: **Why this one, why now, what you'll be able to do after it, what to watch out for.**
  - There's a special section: *"Deliberately not on this list (and why)"* — calling out the popular resources that *aren't* on the shortlist, and the reason. **This section is what makes the shortlist 'curated' instead of 'comprehensive.'**
  - Then it stops again: *"Anything out of reach? Anything you already did?"*

- **Step 3 — Produce a Week-by-Week Plan**
  - The shortlist gets broken into specific weeks. Every week contains three things: **Inputs (what to consume), Output (what to make or do), and a Checkpoint (a yes/no question you can ask yourself).**
  - The final week is always a **capstone** — a small but real artifact you can use or show.
  - It also includes "if you fall behind, here's what to do" and "when to come back and revise the plan" — **a workflow doesn't just hand off a plan, it hands off the instructions for *using* the plan.**

The whole SKILL.md is **under 200 lines** — but the entire SOP fits inside.

> **Notice what's happening: the SKILL.md is the script for the workflow.** Write the script clearly, and the AI performs it consistently.

---

### 3. The Pauses Between Steps Are Where the Value Actually Lives

A lot of people, looking at a workflow skill for the first time, focus all their attention on "what does each step produce." That's not wrong — but it's only half the story.

What separates a workflow skill from a long prompt is **the handoff between steps**:

- When Step 1 finishes, the AI **doesn't barrel into Step 2** — it hands you the landscape map and **waits** for either "looks good, keep going" or "I want this part deeper."
- Same thing after Step 2 — before it builds your calendar, it asks: *"Anything on this list you've already done, can't access, or hate?"*

**Why does this matter so much?**

Because the judgments the AI makes in Step 1 (*"this field has five sub-areas"*) **directly shape** Step 2's resource picks, and **indirectly shape** Step 3's pacing. **A 5-degree miss in Step 1 becomes a 30-degree miss by Step 3** — and the only place you can correct it at a 5-degree cost is *right after Step 1*.

> **Analogy:** Imagine you're picking a contractor for a kitchen remodel and you *don't* lock the style direction at the kickoff meeting. Two weeks later, all the cabinets and appliances have been ordered. Now you realize, *"actually, I wanted Scandinavian, not farmhouse."* **The sunk cost has already happened.**
>
> A workflow skill forces the "lock the direction" moments to actually happen. The pauses aren't politeness — **they're how you catch expensive mistakes while they're still cheap.**

This is also why those *"Wait for the user's answer before going to Step N"* instructions inside the SKILL.md, even though they look fussy, **absolutely cannot be removed**. They're the joints of the workflow.

---

### 4. A Workflow Skill ≠ a Hardcoded Script

Here's a trap beginners fall into:

> *"If the process is this rigid, why not just write it as a Python script?"*

You can't. **Because each step's output requires judgment, taste, and contextual weighing — not mechanical execution.**

Let's walk through it:

- **Step 1's judgment:** How many "sub-areas" does Texas BBQ have? Brisket, ribs, sausage, sides — where do the boundaries lie? Some references split them one way, others split them differently. **And that boundary has to be drawn dynamically based on the learner's starting point** — the map you draw for someone who's never used a smoker should be different from the one you draw for someone who's already done a couple of brisket cooks.

- **Step 2's judgment:** What counts as "a beginner-friendly resource for someone with three hours a week"? That's **taste** — a combined judgment about density, pacing, feedback loop length, prerequisite knowledge, even the writing style. **There's no formula.**

- **Step 3's judgment:** The same book might be one chapter per week for an absolute beginner, or three chapters per week for someone with momentum. **That pacing flexes with the learner's situation and feedback.**

**These are all "soft" judgments** — a script can't write them, but AI can, and AI is *good* at them.

> **The right framing for a workflow skill:** it packages tasks where *"judgment is needed, but the *shape* of the judgment is stable"* into a re-runnable process. **The form is script-like; the soul is AI.**

---

### 5. The Hidden Theme: You're Decomposing an Expert's Workflow

Writing a workflow skill is, fundamentally, **taking what a real human expert does in their head and breaking it into N visible steps**:

- A **real learning coach**, when helping you map out a study plan, also does this: figure out what you want, figure out where you're starting, draw the map, pick resources, schedule it.
- A **real interior designer** doing your remodel also does this: understand the brief, present style directions, produce construction drawings.
- A **real interview coach** prepping you also does this: research the company, list likely questions, mock-interview you.

**A workflow skill = an expert's process, encoded as steps an AI can execute.**

The better you get at **spotting** these "should-be-multi-step" tasks in your life and work, the more skills you'll be able to build — and the more valuable each one will be. **That eye for workflow shape is worth more than any specific SKILL.md syntax knowledge.**

---

## Exercises

### Exercise 1: Run [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) on Something You Actually Want to Learn

> **Goal:** Live through one full workflow — from input collection through the weekly plan. Three steps, two pauses, three artifacts.

#### What to do

1. **Pick something you genuinely want to learn but haven't gotten around to.** Three criteria:
   - You **actually want** to learn it — don't manufacture a topic just to do the exercise.
   - You **haven't started** — if you're already mid-stream, the workflow's value gets diluted.
   - Scope is **specific but not tiny**. "I want to learn programming" is too big; "I want to learn how to make one good chocolate chip cookie recipe" is too small. Aim for something like *"I want to take photos with my phone I'd actually post on Instagram,"* *"I want to understand my own stock option grant well enough to ask smart questions about it,"* or *"I want to play 'Take Me Home, Country Roads' on guitar at the next family barbecue."*

2. In Claude Code, run:

   ```
   /plan-a-learning-plan
   ```

3. It'll ask three things (topic / starting point / weekly hours). **Answer honestly** — especially the weekly hours. Report the **realistic** number, not the "I wish I could put in" number.

4. **Walk through the workflow step by step:**
   - Step 1 hands you a **landscape map**. **Stop. Read it.** If something needs more depth or less, **say so** — this is your "lock the direction" moment.
   - Step 2 hands you a **resource shortlist**. **Stop again.** If anything is paywalled, in a language you don't read, or already done, **say so** — it'll re-curate.
   - Step 3 hands you a **week-by-week plan** with checkpoints, a capstone, and instructions for what to do if you fall behind. **Save this.**

5. **Save the three artifacts somewhere you'll actually open.** This isn't a homework assignment — it's a real plan you can start executing tomorrow.

#### What you'll notice

- **AI doesn't dump all three on you at once** — it **forces** the pause. That difference vs. a one-shot prompt is the gut-level lesson of the day.
- **Each artifact stays narrow and stays distinct.** The map isn't the list, the list isn't the calendar — three documents, three jobs.
- **Your feedback shapes what comes next.** What you say after Step 1 reorders Step 2's picks. What you say after Step 2 changes Step 3's pacing. This isn't "re-run with new parameters" — it's "catch what you said and keep going."

#### Key insight

> You weren't asking AI to *make you* a learning plan. **You were making a learning plan *with* a coach.** A workflow skill changes the experience from "one-shot output" to "multi-stage collaboration" — that's a dimensional upgrade, not a quantitative one.

---

### Exercise 2: Spot a Workflow Candidate in Your Own Life

> **Goal:** Train the eye for workflow shape. **This is the most valuable skill from today's lesson.**

#### What to do

1. Take five minutes and list at least three things you've done in the past month that **should have been broken into stages but you handled ad-hoc**. Examples:

   - Planning a Thanksgiving dinner for a dozen relatives (menu → shopping list → cook-day timeline)
   - Making a major purchase decision (needs list → candidate comparison → final pick with reasoning + a "what to check at 30 days" note)
   - Doing an end-of-year personal review (facts of the year → lessons extracted → next-year priorities)
   - Building **any kind of recommendation for a friend or family member** (understand their preferences → candidate set → final rec with the reasoning)
   - Planning a road trip (destinations → daily itinerary → packing list)

2. **Pick the one that comes up most often** — the one you'll do again multiple times in the next year.

3. In your head (or on paper), walk it through: **if this were 3 steps, with each step producing a distinct artifact, and a pause in the middle for user feedback — what would each step look like?**
   - You don't need to actually build the skill. **This is a thinking exercise.**
   - Grab a notebook. Write Step 1 / Step 2 / Step 3 as headings, and describe each step's artifact structure in five lines or less.

4. **(Optional)** Take that sketch and run `/write-agent-skill` to actually generate the skill.

#### What you'll notice

- **You'll realize there are way more "workflow-shaped" tasks in your life than you thought** — you've been handling them with one-shot prompts or by white-knuckling them in your head.
- Once you can **describe a task as a 3-step process**, **you're basically done designing the skill** — turning it into SKILL.md is `/write-agent-skill`'s job.

#### Key insight

> **The eye for workflow shape is worth more than any specific syntax knowledge.** How many workflows you can recognize determines how many skills you'll build for yourself over your lifetime. **Train recognition first, syntax second.**

---

## Reflection: What Did We Learn?

A few bullets to compress today:

- **The form:** A workflow skill isn't "a longer prompt" — it's **a sequence of AI turns**, each with its own goal, artifact, and user handoff.
- **The structure:** A standard workflow skill = Step 0 (collect inputs) + Step 1..N (one structured artifact per step) + an explicit *"pause and wait for feedback"* between each step.
- **The core value:** **The pauses between steps are what make a workflow worth more than a long prompt.** They let you correct a 5-degree miss at a 5-degree cost — instead of a 30-degree miss at 30x the cost.
- **Not a script:** Every step requires judgment, taste, contextual weighing — script can't write those, AI can. **Form is script-like, soul is AI.**
- **The mental shift:** You can now take **a real human expert's working process** and encode it as steps an AI can run. **The eye for workflow shape > the hand that writes SKILL.md.**

---

## Mentor's Note

**What I really want you to walk away with:**

Not *"I can build workflow skills now."*
What I want is this:

> **The next time you're about to ask AI for something multi-turn, your first thought isn't "let me write a longer prompt" — it's "let me break this into a few steps."**

That reflex will quietly open up real daylight between you and most people using AI. The mainstream answer to "AI's response wasn't quite right" is *"let me ask in more detail next time."* That's like topping up a contractor's brief while they're already framing the walls — inefficient, painful, and rarely lands well.

You, starting today, respond with **"we should split this into stages."** That's the upgrade from *user* to *process designer*.

---

**Why I chose "learn a new topic" as today's example:**

Because **every adult walking around has at least one thing they want to learn but haven't started.** I didn't want this lesson's workflow to be a simulation — a thing you build, demo once, and never touch again.

> The three artifacts you produced today with [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) aren't homework artifacts. **They're a real plan you can open up tonight and start executing tomorrow.**
>
> I'm putting my thumb on the scale here: I want this course to do more than "teach you how to build skills." I want it to **actually unblock something real in your life.** If a month from now you've genuinely started learning something because of this lesson — then we did more than cover concepts, **we moved a thing.**

---

**One thing I want to inoculate you against:**

After your first run of [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan), you might think: *"Honestly... the gap between this and a long prompt one-shot isn't that big."*

**You feel that way because your topic wasn't ambitious or real enough.**

Try running it again on *"I want to understand my own equity grant well enough that I can negotiate at my next job."* You'll *immediately* feel why the pauses can't be skipped — what you say after Step 1 (*"the part I really don't get is vesting"*) reroutes Step 2 and Step 3 entirely.

> **Don't test workflow skills on tasks where one-shot would obviously have worked — you can't feel the difference there.**
>
> Workflow skills shine on tasks that **fall apart without staging**. The more you can spot those tasks, the more this lesson will pay you back.

---

**One last move for you:**

> Tonight, save the weekly plan that came out of [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) to a new doc somewhere you'll see it — name it something like "My plan to learn X, starting [date]."
>
> Then tomorrow, **actually do Week 1.**

A month from now, if you can say *"I'm in Week 4 of learning X"* — this lesson didn't just teach you a concept, **it opened a door for you.**

---

## Quick Reference

**Invoke the star skill of this lesson:**

```
/plan-a-learning-plan
```

**It will produce three artifacts in order:**

1. Landscape Map
2. Curated Resources
3. Week-by-Week Plan

Between each one, it **pauses and waits for your feedback** — don't just say "continue." Actually respond.

**Workflow skill design template (when you build your own, start from this shape):**

```markdown
---
name: your-workflow-skill
description: <what this skill does + when the user should reach for it>
---

# Instructions

## Step 0 — Collect inputs
[Ask key inputs in one message, then echo them back to confirm.]

## Step 1 — Produce [Artifact A]
[Structure of Artifact A. End with a pause + invite feedback.]

## Step 2 — Produce [Artifact B]
[Structure of Artifact B. End with a pause + invite feedback.]

## Step 3 — Produce [Artifact C]
[Structure of Artifact C. End with a wrap-up note.]

## Hard rules
- One step at a time.
- Explicit pause between steps. Wait for feedback before proceeding.
- Don't collapse multiple steps into one AI turn.
```

**Key files in this lesson:**

- [README.md](README.md) (this document) — concepts and walkthrough
- [.claude/skills/plan-a-learning-plan/SKILL.md](.claude/skills/plan-a-learning-plan/SKILL.md) — the workflow skill at the center of this lesson
- [.claude/skills/write-agent-skill/SKILL.md](.claude/skills/write-agent-skill/SKILL.md) — the mother skill (use it when you want to build a workflow skill of your own)
- [CLAUDE.md](CLAUDE.md) — project entry point and dev setup

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills open standard](https://agentskills.io)
- [Anthropic's public skills repo (sample collection)](https://github.com/anthropics/skills)
