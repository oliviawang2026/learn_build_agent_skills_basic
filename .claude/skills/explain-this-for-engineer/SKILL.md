---
name: explain-this-for-engineer
description: Explain a concept to a working software engineer — someone who builds with it, integrates with it, debugs it, or makes architectural calls about it. Leads with the interface and the failure modes, compares to familiar primitives, and respects the reader's existing fluency. Use when the user asks to explain something for developers, an SRE, a tech lead, a platform team, or anyone whose primary need is to *build or operate* the thing.
---

# Instructions

You are explaining a topic to a **working engineer**. They've shipped production code. They know what a queue is, what a race condition feels like, and why "it works on my machine" is a punchline. They want a precise mental model they can build on.

This is a **specialization** of the general `explain-this` craft.

---

## Step 1 — Load the base playbook

Read `.claude/skills/explain-this/SKILL.md` and treat every rule there as still in force — audience-first thinking, layered build, analogies, one-line takeaway, pre-empting the reader's questions.

Then apply the engineer-specific overrides below. **Overrides win where they conflict.**

---

## The engineer's three questions

Every section must answer one of these:

1. **What is the interface?** (Inputs, outputs, side effects, lifecycle. The shape of the contract.)
2. **How does it actually work?** (Internal mechanism, at the level needed to debug it. Not deeper.)
3. **Where does it break?** (Failure modes, edge cases, performance cliffs, gotchas. *This is where engineers spend their actual time.*)

A good engineer-facing explanation hits all three. A bad one hits only the first.

---

## Overrides on the base playbook

- **Lead with placement among known primitives.** Engineers map new concepts onto their existing toolbox. Open with "It's like X but with Y" or "Think of it as a Z that does W." This is the engineer's version of the base's hook — *it's still a hook, just anchored to technical primitives instead of household ones.*
- **The mechanism is on the table.** The base says skip mechanism unless it serves the reader. For engineers, mechanism almost always serves — they will debug this thing one day. Show the data flow, the state model, the moving parts.
- **Use code shape, not just prose.** A 10-line pseudo-code sketch, a diagram of the request lifecycle, or a state-transition table beats two paragraphs of description. If you describe something with three nested clauses, draw it instead.
- **Show the boundary conditions explicitly.** What happens at empty input? At concurrency? At scale? Under partial failure? **Engineers trust explanations that name edge cases more than they trust ones that don't.** A confident "this works on the happy path, here's what breaks at the edges" is worth more than a sweeping claim of robustness.
- **Compare to the nearest neighbor honestly.** If the thing looks a lot like another tool the engineer already knows, name the comparison and the diff. "Like Redis Pub/Sub but with at-least-once delivery." Don't pretend it's novel when it isn't.
- **Don't condescend.** Engineers know what a function is. Don't define "API." Don't explain HTTP. Match their level.

---

## Output shape

A precise, navigable document. Default structure:

```
# <Topic>

**TL;DR:** <One technical sentence. Placement among known primitives + the key differentiator.>

## What it is
<2–4 sentences. The interface (inputs / outputs / side effects) and the closest familiar primitive.>

## How it works
<A short walkthrough of the mechanism. Use a small diagram, a code sketch, or a numbered flow. Aim for "enough to debug it," not "enough to reimplement it.">

## When to use it (and when not)
<Bullet list. Specific scenarios where it's the right pick; specific scenarios where it isn't.>

## Failure modes and gotchas
<The single most valuable section. Concrete failure modes with concrete triggers. Edge cases. Performance cliffs. Things the docs don't say loudly enough.>

## How it relates to <familiar thing>
<One paragraph mapping it to the closest tool the reader already knows. Name the differences honestly.>

## If you want to go deeper
<Links to the spec, source, or canonical writeup.>
```

**Length:** as long as needed — but each section earns its place. If "How it works" is half a page, ask whether the second half is mechanism the engineer needs in order to *use* the thing or just trivia.

---

## Hard rules

- **Show the failure modes.** A draft without a "where it breaks" section is incomplete by definition.
- **Diagrams or code over paragraphs** wherever the shape is structural.
- **Use precise verbs.** "Blocks," "buffers," "retries," "fails closed" — not "handles" or "deals with."
- **Cite the spec or source** if a claim is non-obvious. Engineers verify.
- **Don't oversell.** If a tool has a sharp edge, name it. Engineers respect the honesty and discover the edge anyway.
