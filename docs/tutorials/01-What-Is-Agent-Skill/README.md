# 01 - What Is an Agent Skill: From "Using AI" to "Building the Expert Who Uses It for You"

> This lesson isn't about how to use AI better. It's about **changing the entry point**: stop asking AI to do the task — build an expert who does the task, and hand it off to them.

---

## Overview

Most people max out at "type a question, copy the answer." This lesson is about leveling up from that.

Here's the shift:

> **Before you do something with AI, don't ask AI to do it. First build an expert agent who's good at it and aligned with your goals, then hand the work off — the way you'd hand a task to a trusted teammate.**

Sounds like a detour, right? It isn't. It's the unlock that makes everything else compound.

Anthropic calls these experts **Agent Skills** (or just *skills*). They're an open standard — agentskills.io — and Claude, Gemini, and ChatGPT all support them. We start with Claude because Anthropic authored the standard, ships the most mature tooling, and writes the clearest docs. The mindset transfers across platforms. **You're not learning a Claude trick; you're learning a worldview.**

---

## Learning Objectives

**Why bother?**

Plenty of people know how to use AI. **Far fewer know how to build agents** — to assemble a personal bench of experts they can summon, combine, and grow over time.

Plainly:

- Knowing how to use AI = your per-task speed goes up → **you beat 90% of people**.
- Knowing how to build agents = your long-run output capacity goes up → **you beat 99% of people**.

This lesson is the starting line for that path. By the end you'll:

1. **Get the "build the expert, then delegate" mindset** — well enough to explain it to a friend who doesn't know anything about AI.
2. **Know what an Agent Skill actually is**: a `SKILL.md` file, a YAML frontmatter, a directory — and why that structure is both flexible *and* controllable.
3. **Know the four pillars** of why skills are powerful: open standard, natural-language workflow, composability, on-demand loading.
4. **Understand why a `description` field is the hardest part** to get right — and what "right" looks like.
5. **Run through a 20-question quiz** that drills every concept above and gives you targeted feedback.

---

## Prerequisites

- A working Claude Code setup. If you can run this repo, you're good.
- No coding required. The whole lesson is **read → think → take one quiz**.

---

## What You'll Build / Experience

There's no code to write here. **The "hands-on" part of this lesson is something more authentic — you're going to be on the receiving end of a skill.**

Here's the flow:

- You'll read the **Key Concepts** below and build a mental model.
- Then you'll trigger a skill we've pre-built for you: `/what-is-agent-skill-quiz`.
- That skill **is itself an expert**. Its domain: hosting a 20-question quiz on agent skills. It knows to ask one question at a time, to explain the answer immediately after you respond, and to wrap up with personalized review suggestions.
- You'll spend about 30 minutes with it — and that's your assignment.

Don't let the lack of a coding deliverable fool you. What's actually happening here:

> We're not asking AI to teach you about agent skills. We **built a skill whose job is to teach you about agent skills**, and we delegated the teaching to it.

That's the whole point of this course, demonstrated in the first lesson. The way you'll experience this lesson is the way you'll build everything from here on out.

---

## Key Concepts

Read these before taking the quiz. Otherwise you're just memorizing answers.

### 1. The mindset shift: don't *do* the task — build an *expert* for the task

Picture someone who actually gets big things done. Say, a homeowner who decides to renovate their kitchen.

What's their first move?

It is **not** picking up a sledgehammer. It's:

1. Find a **general contractor** (GC) — someone who knows kitchens.
2. The GC, in turn, doesn't swing the hammer either. They find a **plumber**, an **electrician**, a **cabinet installer**, a **tile guy**.
3. If any of those specialists turn out to be too narrow, they sub out further — the cabinet installer might call in a finish carpenter.
4. The homeowner never touches a tool. The GC never touches a tool. **Each layer's job is finding and coordinating the right specialist for the layer below.**

That's a recursive strategy. **Every level shrinks the problem and sharpens the expertise.** It's how every serious project gets built in the real world — kitchen remodels, movies, startups, military operations.

Then AI showed up, and most people went straight to:

> "Hey Claude, do X for me."

That's swinging the sledgehammer yourself. It's the homeowner refusing to hire a GC.

**Agent skills bring the GC-and-subcontractors model into the AI world.** You don't just have AI anymore. You have a roster of specialists — callable, combinable, on-demand.

> **One-liner**: Before skills, you were on the field. With skills, you're the coach.

---

### 2. "Infinite nesting": why this scales to any complexity

The recursion just described — finding specialists who find specialists — is exactly what skills enable in code. **One skill can call another skill.**

Let's make it concrete. Say you want AI to help you host Thanksgiving dinner:

- A top-level skill `host-thanksgiving-dinner` internally calls:
  - `plan-holiday-menu` — picks the dishes based on family size, dietary restrictions, and oven space
  - `make-grocery-list` — turns the menu into a shopping list with quantities
  - `schedule-cooking-timeline` — works backward from dinner time: turkey in the oven by 9 AM, sides starting at noon, pies cooling at 4 PM
  - `manage-guest-list` — who's coming, who's bringing what, where they sit

Here's the part that compounds: **none of these sub-skills are Thanksgiving-specific.**

- `plan-holiday-menu` works just as well for a Fourth of July cookout.
- `make-grocery-list` works for any meal. Your weeknight dinner prep, your Super Bowl party, your kid's bake sale.
- `schedule-cooking-timeline` works for any multi-course meal. A dinner party. A wedding rehearsal dinner.
- `manage-guest-list` works for any event. Birthday party. Housewarming. Office potluck.

So when you write `make-grocery-list` once, **it's a hammer that stays in your toolbox forever.** Every skill you write is a permanent, appreciating asset.

That's "infinite nesting":

- **Decompose downward**: any complex problem can be split into smaller "an expert could handle this" pieces.
- **Compose upward**: small experts assemble into bigger experts.
- **Reuse sideways**: one specialist serves many generalists.

This isn't complicated engineering. It's a **leap in how you think about getting things done**. From "I need to do this" → "I need an expert for this" → "I need an expert at building this kind of expert."

> Now you can see why "builds agents" beats 99%: it's not because building agents is technically hard. It's because **almost nobody thinks past the "use AI" layer**.

---

### 3. What an Agent Skill actually is

Concretely: a skill is a **directory** containing at least one file named `SKILL.md`. Smallest possible example:

```
.claude/skills/
└── summarize-changes/
    └── SKILL.md
```

The `SKILL.md` looks like this:

```markdown
---
name: summarize-changes
description: Summarize uncommitted changes and flag anything risky. Use when the user asks what changed, wants a commit message, or asks to review their diff.
---

# Instructions

Summarize the diff in 2-3 bullet points, then list risks
like missing error handling, hardcoded values, or tests
that need updating. If the diff is empty, say so.
```

Three things to notice:

1. **The frontmatter** (the YAML between the `---` lines) has two fields:
   - `name` — what the skill is called. Drives `/summarize-changes` as the invocation.
   - **`description`** — *what the skill does and when to use it*. This is the field Claude reads to decide whether to pull this skill in.
2. **The body is natural-language instructions.** Not Python, not JSON — the same way you'd brief a coworker.
3. **The directory can hold more**: a `scripts/` folder (Claude can run them), a `references/` folder, additional markdown files. The skill grows as it needs to.

> Claude Code automatically scans `~/.claude/skills/` (personal, applies to all projects) and `.claude/skills/` (project-specific, committed to this repo). **You don't "register" a skill. You just put the file in the right place.**

---

### 4. Why skills are powerful: four pillars

#### Pillar 1: Open standard

Skills are an open standard. The skill you write today for Claude is highly portable — same format works (or nearly works) in Gemini, ChatGPT, and any other AI tool that adopts the spec.

What this means for you:

> **Every hour you put into skills — decomposing experts, writing tight descriptions, building reusable workflows — is a cross-platform asset you own.**

You're not learning a vendor's keyboard shortcut. You're learning a way of thinking that travels.

#### Pillar 2: Natural-language workflows that are *both* flexible and controllable

Before skills, you had two bad options for instructing AI:

- **Write code.** Controllable, but rigid. A ton of useful work can't be reduced to deterministic code — "draft a tactful follow-up email to this client" doesn't compile.
- **Write a prompt.** Flexible, but unstable. Same prompt next week → different output. And no memory between sessions about "how we do things here."

Skills are the first artifact that lets AI behave like a **real employee**:

> You write a natural-language playbook — like an onboarding doc or an SOP — and the AI follows it. **Predictable in shape, flexible in execution.**

The human world has always coordinated through natural-language playbooks: employee handbooks, customer service SOPs, training manuals, military field guides. None of these are code. Skills finally bring this proven pattern into AI work.

#### Pillar 3: Composability (the infinite-nesting payoff)

We covered this above, but it's worth restating:

> **A skill can call another skill in its instructions.**

This is what lets you build experts out of experts, the same way a GC assembles subcontractors. **Skills compound. Prompts don't.** That's the structural difference.

#### Pillar 4: Explicit invocation *and* on-demand auto-loading

You use a skill in one of two ways:

1. **Explicit**: you type `/skill-name`, telling Claude "use this expert."
2. **Auto-loaded**: you just have a normal conversation, and Claude — based on the skill's `description` — quietly recognizes "I have an expert for this" and pulls it in.

The second mode is the magical one. You don't need to remember which experts you have. Claude does. But to get this right, your `description` has to **fire when it should and stay silent when it shouldn't.**

This is *hard*. Description too narrow → Claude misses it. Description too broad → Claude triggers it on irrelevant requests, pollutes context, gives wrong answers. **Writing a good description is product design, not documentation. You have to think clearly about *who* this expert is for and *when* they're needed.**

---

### 5. One more important angle: AI attention is finite

> We deliberately put this last. For a beginner, the mindset of "build the expert" matters far more than the engineering optimization of "save tokens." But it's still worth knowing.

AI's "working memory" — the context window — is finite. Stuff too much in and the model loses focus. Same way a person buried under 100 documents stops being able to find the one that matters.

Skills handle this with **progressive disclosure**:

- Every skill's `description` is always visible to Claude (short, near-zero cost).
- The skill's **body** (the SKILL.md content) only loads into context when the skill is triggered.
- Other files in the skill directory (scripts/, references/, etc.) — **read on demand** when the skill needs them.

Net result: **you can install dozens of skills and only pay context for the one you're actively using.**

This is also why the official guidance is:

> **Keep `SKILL.md` under 500 lines.**

Anything longer should be split into sibling files in the same directory, and referenced from `SKILL.md`. Claude opens them when needed. The SKILL.md itself stays a sharp index.

> **One line**: Brevity isn't cheapness. It's how the important stuff gets noticed.

---

### 6. Skill vs prompt vs slash command: a mental map

A common beginner question: *how is this different from a regular prompt, or from a traditional slash command?*

- **Prompt** = a one-shot instruction. Used once, gone.
- **Traditional slash command** (`.claude/commands/<name>.md`) = a fixed script that **only fires when you manually invoke it**. Think of it as a keyboard shortcut — nothing happens until you press it.
- **Skill** = an expert. **Invokable by you (`/name`) AND auto-loaded by Claude when relevant.** Carries a directory of supporting files. Composes with other skills. Think of it as a colleague — they're around, and they step in when the situation calls for it.

> One-liner: **The moment you want AI to know *when* to use a capability — not just *how* — write a skill.**

> (Side note: in newer Claude Code, `.claude/commands/` has been absorbed into skills. Old command files still work, but skills are the new standard.)

---

## Exercises

### Exercise 1: Run the quiz — let a skill teach you

> **Goal**: Walk through every concept above, then get graded and given targeted feedback by a purpose-built quiz-hosting skill.

**What to do:**

1. In Claude Code, type:

    ```
    /what-is-agent-skill-quiz
    ```

2. The skill will host a 20-question quiz:
   - First 10 questions are **multiple choice** (4 options each).
   - Last 10 are **short answer** — free-form natural language.
3. **One question at a time.** After you answer, the skill will *immediately*:
   - Reveal the correct answer (MCQ) or grade your response (short answer: **Poor / Average / Excellent**).
   - Give a paragraph of feedback: why the right answer is right, what a strong response looks like, the key insight to take away.
4. After question 20, the skill closes with:
   - Your MCQ score (X / 10).
   - Your short-answer breakdown (Excellent / Average / Poor counts).
   - **Targeted review suggestions** — pointing you to specific sections of this README to revisit.

**What you'll notice:**

- You're being taught by a **skill** — not by generic AI. It does *one thing* and does it consistently: same question order, same grading scale, same closing structure.
- That consistency is the whole pitch of skills over plain prompts. Try asking generic Claude to "quiz me on agent skills." The questions will be different each time, the grading will drift, and you won't be able to use it as a real study tool.
- When you answer the short-answer questions, **don't look back at the README**. Getting "Poor" or "Average" is fine — the point is to find out what's actually in your head, then patch the gaps.

> **Key insight**: You're not just taking a quiz. You're experiencing **what it feels like to be served by a well-built expert skill** — the kind of artifact you'll be building yourself starting in the next lesson.

---

## Reflection: What Did We Learn?

Compressed to a few lines:

- **Mindset**: Before doing a task, build a goal-aligned expert who's good at the task, and hand it off. This recursion goes infinite — if you can't find the expert, build an expert at building experts.
- **Mechanics**: A skill is a directory + a SKILL.md. The `description` in the frontmatter tells Claude when to use it. The body is a natural-language playbook for how it works.
- **Why skills win**: Open standard, natural-language workflows (both flexible and controllable), composability (infinite nesting), on-demand loading (finite attention managed).
- **The hardest part**: Writing a `description` that fires when it should and stays silent when it shouldn't. That's product design work, not documentation.
- **The leverage gap**: Using AI beats 90%. **Building agents beats 99%.**

---

## Mentor's Note

**Why this lesson really matters:**

When I was sketching this lesson, I kept asking myself: *should I lead with progressive disclosure and context-saving?*

I cut it back. Pushed it to the end.

Not because it isn't important — for practitioners, it's a genuine power move. But because if you're just starting out, **the thing that decides your long-term ceiling isn't token-saving technique. It's the "build the expert" mindset.**

Technique you can pick up later. Mindset that's pointed wrong gets worse with time.

What I want you to walk away with isn't "I learned a new way to write Claude Code config." It's:

> **From now on, every time you want AI to help you do something, your first instinct shifts. Instead of "Claude, do X for me," it becomes "I should build an expert who does X."**

You don't have to know how to write a skill yet. That's totally fine. **First the instinct, then the technique.** That order matters.

---

**A few insights worth restating:**

- **Building experts is what humans have always done.** Founders, GCs, casting directors, military commanders — the entire pattern of "find specialists, coordinate them, delegate" is millennia old. AI didn't invent the strategy. AI gave **you, as an individual**, the ability to run it at scale for the first time.
- **A skill is not a longer prompt.** It's a *named, loadable, composable, persistent, cross-platform* object. Those properties change what's possible, not just what's convenient.
- **Writing a description is design, not docs.** Before you write any skill, ask: *In what situations would someone need this expert? How would they describe their problem in their own words?*

---

**Next steps:**

Starting next lesson, you'll **actually build skills**. Real scenarios, real decomposition exercises, real description-writing practice.

Before that, here's the only thing I want you to do:

> **Internalize "build the expert, then delegate." Run it through your head a few times. Try saying it out loud.**

If you can explain it cleanly to a friend who doesn't work with AI, you're already ahead of 90% of the field. The rest, we'll walk through together.

---

## Quick Reference

**Trigger the quiz:**

```
/what-is-agent-skill-quiz
```

**Where skills live:**

- Project-scoped (this repo only): `.claude/skills/<skill-name>/SKILL.md`
- Personal (all your projects): `~/.claude/skills/<skill-name>/SKILL.md`

**Minimal SKILL.md template:**

```markdown
---
name: your-skill-name
description: What this skill does. Use when [trigger conditions].
---

# Instructions

[Natural-language playbook for how this expert works.]
```

**Key files in this lesson:**

- `README.md` (you are here) — tutorial in English
- `README-cn.md` — tutorial in Chinese
- `.claude/skills/what-is-agent-skill-quiz/SKILL.md` — the quiz-hosting expert
- `CLAUDE.md` — project entry point and dev setup

---

## References

This lesson draws primarily from two official Anthropic docs:

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)

Further reading (optional):

- [Agent Skills open standard site](https://agentskills.io)
- [Anthropic Engineering Blog: Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
