# 02 - Your First Skill: The Smallest Step From "Writing a Prompt" to "Building an Expert"

> In this lesson, you'll actually build your first expert — and you'll discover that, in its simplest form, a "skill" is just **a prompt that's been named, tucked away in the right folder, and is ready to be summoned whenever you need it**.

---

## Overview

This lesson answers a very specific, very practical question:

> **How much work does it really take to build a skill?**

The answer might be a relief: **the simplest skill is just a prompt you use all the time — given a name and dropped into the right folder**.

No code. No frameworks. No "agent runtime" to learn. That prompt you've typed thirty times this month — *"summarize this in three bullets, please"* — once it lives in a `SKILL.md` file, you can summon it with `/your-skill-name` and never type it again.

But the **most important thing** this lesson teaches isn't `SKILL.md` syntax. It's giving you a **master key**:

> A "mother skill" called [write-agent-skill](.claude/skills/write-agent-skill) — **an expert whose job is to build other experts for you**.

From this moment on, you don't need to memorize `SKILL.md` formatting. You don't need to look up frontmatter fields. You just tell it *"build me a skill that does X,"* and it produces a spec-compliant skill, ready to use.

**This is your first hands-on experience of infinite nesting**: using one expert to build another.

---

## Learning Objectives

By the end of this lesson, you'll be able to:

1. **Understand the simplest form of a skill** — a named, reusable, AI-discoverable prompt. `SKILL.md` should stop feeling like a black box.
2. **Use the mother skill fluently** — turn any "prompt I keep retyping" into a real skill with [/write-agent-skill](.claude/skills/write-agent-skill).
3. **Ship your first skill** — hand-build a dead-simple but daily-useful [/summarize](.claude/skills/summarize) skill.
4. **Feel why `description` is the hardest muscle in skill-writing** — and exercise that muscle on your own skill.
5. **Experience the recursive thrill of using an expert to build an expert** — you're hand-crafting the first member of a self-replicating bench of specialists.

---

## What You'll Build

Two things — both real:

1. **A `/summarize` skill you can use forever.** It accepts three kinds of input:
   - Pasted text
   - A path to a local file
   - A URL

   Once it's built, it lives in your toolbox as a general-purpose summarization knife.

2. **More importantly: muscle memory for "building skills with skills."** Once you've done it once, your reflex when you spot a repetitive task will be permanently rewired.

---

## Key Concepts

### 1. The Simplest Skill = A Prompt You Filed Away

Let's strip the mystery out of this thing.

How many of the things you say to AI every day are **the exact same thing, said again**?

- *"Give me three bullets that summarize this."*
- *"Translate this to Spanish; keep the brand names in English."*
- *"Add comments to this snippet."*
- *"Take these meeting notes and split them into decisions, action items, and follow-ups."*

Every time, you retype the prompt. AI replies. You move on. Next week, same thing.

> It's like writing the recipe out from scratch every time you make Thanksgiving stuffing. You've made it fifteen years in a row. The recipe doesn't change.

**A skill is the recipe card pinned to the fridge.** A prompt you trust, saved once, summoned with `/skill-name` whenever you need it.

Yes, **that's the whole thing**. The most basic skill has no scripts, no `references/` folder, no frills — just a `SKILL.md` file with the instructions you keep retyping.

```markdown
---
name: summarize
description: Summarize any content the user provides. Accepts raw pasted text, a path to a local file, or a URL.
---

# Instructions

[Your prompt goes here, in plain English, the way you'd brief a coworker.]
```

That's a complete, working skill. **The end.**

> **One-line takeaway:** A prompt you used to retype, given a name and put in the right folder, *is* a skill.

---

### 2. The Mother Skill: `write-agent-skill`

Naturally you're thinking: *do I have to memorize the `SKILL.md` format? Which frontmatter fields are required? How do I write the `description`? Do I really need the `# Instructions` heading?*

**No. You don't.**

The real headliner of this lesson is a skill called [write-agent-skill](.claude/skills/write-agent-skill). It's the **first skill you should ever use** — because its entire job is **building other skills**.

Here's how it works:

1. It bundles Anthropic's official Agent Skills documentation inside its [references/](.claude/skills/write-agent-skill/references) folder.
2. When you say *"build me a skill that does X,"* it **reads its own reference docs first** to make sure it's using the latest, correct format.
3. Then it produces a spec-compliant `SKILL.md` for you, ready to drop in.

> See what just happened? That's "recursively finding the right expert" in action:
>
> - You don't know how to build skills → you delegate to an **expert who builds skills** (`/write-agent-skill`).
> - That expert can't know the spec by intuition → it **carries the official docs inside itself** as references.
>
> You just used one expert to build another. **That's infinite nesting landing in your hands for the first time.**

And here's the kicker — you only build `/summarize` once, but you'll use `/write-agent-skill` to build **every future skill you ever make**. That's why we call it the *mother skill*. **It's the seed from which your whole bench of experts will grow.**

---

### 3. The Demo Skill: `/summarize`

The first "child skill" you're going to build is [/summarize](.claude/skills/summarize).

Why this one? Because it hits **all three marks of a genuinely useful skill**:

1. **You'll actually use it.** Summarizing things is something you do a dozen times a week — a Substack article, a long Slack thread, a 40-page PDF a colleague forwarded you.
2. **The input is dead-simple.** No questionnaire. You just hand it the thing — the text, the file path, or the URL — and step back.
3. **It's broad enough to compound.** Articles, emails, code, transcripts — they can all be summarized. You won't use this skill once and shelve it.

Earlier drafts of this lesson had a skill called `summarize-url`. The problem: **it was too narrow.** The moment you wanted to summarize a PDF on your desktop, the skill couldn't help.

`/summarize` is designed so **one skill handles all three input shapes**:

- **Pasted text:** `/summarize Here's a big blob of text I dumped in...`
- **File path:** `/summarize ~/Downloads/article.pdf`
- **URL:** `/summarize https://www.anthropic.com/news/some-article`

The skill inspects the shape of what you handed it and routes accordingly (fetch the URL / read the file / use the text directly), then produces a consistent summary format.

> **A trick worth keeping:** when you're designing a skill, **spend an extra minute on "what shapes might the user's input take?"** A skill that swallows multiple input forms gets used an order of magnitude more often than one that only swallows one.

---

### 4. `description`: The Hardest Muscle in Skill-Writing

The `description` field (that single line in your frontmatter) decides something **critical**: whether Claude can recognize, in a natural conversation, that this skill is the right tool for the moment. Put another way: how well you write it determines whether your skill is **alive** or **dead** in everyday use.

Time to feel how hard this actually is.

Here's the current `description` for `/summarize`:

> *"Summarize any content the user provides. Accepts raw pasted text, a path to a local file, or a URL. Use when the user types /summarize followed by content, or asks for a TL;DR of a document, article, or webpage."*

That sentence is doing **three jobs at once**:

1. **What it does:** *"Summarize any content the user provides."*
2. **What it accepts:** *"raw pasted text, a path to a local file, or a URL"* — tells Claude "a file path or URL is also a valid trigger."
3. **When to invoke it:** *"when the user types /summarize"* + *"asks for a TL;DR of..."* — covers both explicit invocation and natural conversational hooks.

Imagine the original sloppy version was just *"Summarizes URLs"*:

- The user pastes a long block of text → Claude **doesn't think to invoke it.**
- The user hands over a local PDF → Claude **doesn't think to invoke it.**
- The user hands over a URL → it gets invoked.

**Make the description an inch narrower, and your skill works half as often.** So write this down: **writing a `description` is a product-design exercise, not a documentation exercise** — you have to figure out, in advance, *"who needs this expert, in which moments, and how will they describe their problem?"*

After `/write-agent-skill` generates your `/summarize` for you, **stop and reread the `description` it wrote**. Ask:

- If I read this aloud to someone who's never heard of this skill, would they understand when to reach for it?
- Have I covered every real-world situation I can think of?

That ten-second audit can double the skill's lifetime value.

---

### 5. The Hidden Theme: You're Experiencing Recursion

Let's lay the recursion out flat so you can savor it:

- **Level 0:** You want to "summarize a thing."
- **Level 1:** Instead of asking AI to summarize, you **build a `/summarize` skill that does it for you.**
- **Level 2:** Instead of writing `SKILL.md` by hand, you **delegate to `/write-agent-skill` to build `/summarize` for you.**
- **Level 3:** `/write-agent-skill` doesn't have the official spec hard-coded — it loads it from `references/`, so its expertise is **externalized and replaceable.**

Each level up, your work becomes more *meta*. You're not doing the task anymore — you're **building a system that does this kind of task**.

> The first time you experience the leap from 0 → 1 → 2 is this lesson's real payoff. **And it's not just satisfying — it permanently changes how you respond to every repetitive task that comes after.**

---

## Exercises

### Exercise 1: Use `/write-agent-skill` to Build `/summarize` by Hand

> **Goal:** Live through one cycle of "building a skill with a skill" — and confirm the result actually works.

#### What to do

> 💡 **Heads up:** A reference [/summarize](.claude/skills/summarize) is already checked into this repo. But you should **rebuild it yourself anyway** — walking through it once with your own hands is worth ten reads of someone else's version.

1. **Get the spec straight in your head before you open your mouth.** Write a one- or two-sentence brief, like this:

   > *"I want a skill called `summarize` that accepts three input types: (1) pasted text, (2) a local file path, (3) a URL. The output should be a short summary."*

2. In Claude Code, run:

   ```
   /write-agent-skill
   ```

   Then paste your brief (or just say *"Build me a `/summarize` skill that accepts text, file paths, and URLs"*).

3. `/write-agent-skill` will:
   - Read its own bundled [official docs](.claude/skills/write-agent-skill/references/extend-claude-with-skills.md) first.
   - Generate a spec-compliant `.claude/skills/summarize/SKILL.md`.

4. **Audit what it produced.** Especially:
   - Is the `description` tight enough? (Does it cover all three input types? Does it tell Claude when to reach for it?)
   - Are the instructions ones you'd be happy to run every single time?

   Not happy? **Tell `/write-agent-skill` to revise** — *"change this to..."* — it'll iterate with you.

5. **Actually try it.** Pick a real article you've been meaning to read, a downloaded PDF, or a URL, and run:

   ```
   /summarize <paste your content / file path / URL here>
   ```

   Confirm the output matches what you wanted.

#### What you'll notice

- **You never wrote a line of `SKILL.md` syntax** — and yet you now own a fully compliant, working skill.
- **You didn't even open the official docs.** `/write-agent-skill` read them for you.
- This "I just state the goal; the expert handles the spec and the implementation" experience is **exactly how the rest of this course will work**.

#### Key insight

> You just used **one expert to build another**. **From today on, your first move when you want a new skill should be `/write-agent-skill`** — never write `SKILL.md` by hand again.

---

### Exercise 2: Build a Skill That Actually Solves *Your* Repetitive Pain

> **Goal:** Apply today's method to yourself. Don't let what you learned stay attached to the demo example.

#### What to do

1. Take two minutes and think: **what's something you've asked AI more than three times in the past week?**
   - Examples:
     - *"Turn this Slack thread into action items, decisions, and open questions."*
     - *"Check this SQL — is it going to be slow on a big table?"*
     - *"Take this voice memo and clean it up into something I could send to a client."*
     - *"Pull the key dates and dollar amounts out of this contract."*

2. Pick the **highest-frequency** one. Not the most ambitious; not the most polished. **The one you do most often.**

3. Run `/write-agent-skill` and hand it the brief.

4. Once it's built, **use it today.** Feel firsthand how much faster `/skill-name` is than retyping the same prompt for the dozenth time.

#### What you'll notice

- Your `.claude/skills/` folder now has **two skills** — `/summarize` plus the one you built. **This is the start of your personal bench.** A week from now it might have five. A month from now, fifteen.

#### Key insight

> A skill's value isn't measured by how clever it is — it's measured by **how many times you actually invoke it**. **Build first, refine later.** A rough v1 you use today starts compounding immediately; a perfect v1 you never ship is worth zero.

---

## Reflection: What Did We Learn?

Compressed to a few bullets:

- **Form:** The simplest skill is **a prompt that's been named and filed away** — no scripts, no extras, no runtime knowledge required.
- **Method:** Use [/write-agent-skill](.claude/skills/write-agent-skill), the **mother skill**, to build other skills. You don't memorize `SKILL.md`; you describe the goal.
- **The key muscle:** `description` decides whether your skill gets used at all. An inch too narrow halves your skill's reach. **It's product design, not documentation.**
- **The mental shift:** You used one expert to build another — your first hands-on taste of "infinite nesting."
- **Action item:** **Any prompt you've repeated three times, skill-ify on the spot.** That should be your reflex starting today.

---

## Mentor's Note

**What I really want you to walk away with:**

Not *"I learned `SKILL.md` syntax."*
Not even *"I learned how to use `/write-agent-skill`."*

What I want is this:

> **The next time you catch yourself retyping the same prompt, your first thought isn't "let me type it again" — it's "okay, time to turn this into a skill."**

That reflex, quietly and compounding, will reshape the quality of your output over the next twelve months.

---

**Why I put `/write-agent-skill` in *this* lesson, not a later one:**

Because I want you doing skill-building **right** from your very first skill.

Here's the cautionary tale: most people try to write their first `SKILL.md` by hand. They Google the docs. They copy a template. They futz with the frontmatter. They ship something. It fails to fire when they expect. They tweak the description. It still doesn't quite work. They give up — *"this is way more trouble than it's worth"* — and they never build another one.

Don't take that path. **Outsource the grunt work to `/write-agent-skill`** and just focus on *"what do I want?"* That way you don't bounce off the syntax on the first try.

> **Analogy:** When you remodel your kitchen, you don't go learn how to hang drywall yourself. You hire a contractor and tell them what the finished room should look like. `/write-agent-skill` is your contractor.

---

**One thing I want to inoculate you against:**

The first time `/summarize` works for you, you might think: *"Wait... that's it? That's a skill?"*

Yes. **That's it.**

But **"simple" doesn't mean "low value."** A filed-away prompt, multiplied by the hundred times you'll use it over the next year, is not a linear payoff — it's **a compounding one**.

Don't dismiss simple things. **The best engineers I know are the ones who aren't ashamed to ship "the smallest version of the right thing"** — what's shameful is grinding on something that looks impressive and nobody uses.

---

**One last action for you:**

> Before you open AI and start typing your next request, take one beat: *"Have I said this before? Should this be a skill?"*

A week from now, if your `.claude/skills/` folder has three new skills *you* built — this lesson really did its job.

---

## Quick Reference

**Invoke the mother skill to build new skills:**

```
/write-agent-skill
```

**Use the summarize skill you built today:**

```
/summarize Some text you want summarized...
/summarize ~/Downloads/some-article.pdf
/summarize https://www.anthropic.com/news/some-article
```

**Where skills live:**

- Project-level (this repo only): `.claude/skills/<skill-name>/SKILL.md`
- Personal (works across every project — **highly recommended for `/write-agent-skill`**): `~/.claude/skills/<skill-name>/SKILL.md`

**Minimal `SKILL.md` template (you don't need to memorize it — `/write-agent-skill` will generate it for you):**

```markdown
---
name: your-skill-name
description: What this skill does. Use when [trigger conditions].
---

# Instructions

[Plain-English instructions: how this expert should do its job.]
```

**Key files in this lesson:**

- [README.md](README.md) (this document) — concepts and walkthrough
- [.claude/skills/write-agent-skill/SKILL.md](.claude/skills/write-agent-skill/SKILL.md) — the mother skill
- [.claude/skills/write-agent-skill/references/extend-claude-with-skills.md](.claude/skills/write-agent-skill/references/extend-claude-with-skills.md) — official docs the mother skill consults
- [.claude/skills/summarize/SKILL.md](.claude/skills/summarize/SKILL.md) — the reference implementation of the demo skill
- [CLAUDE.md](CLAUDE.md) — project entry point and dev setup

---

## References

The mother skill `/write-agent-skill` mounts these two official Anthropic docs as its knowledge base:

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)

Further reading (optional):

- [Agent Skills open standard](https://agentskills.io)
- [Anthropic's public skills repo (sample collection)](https://github.com/anthropics/skills)
- [Anthropic Engineering Blog: Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
