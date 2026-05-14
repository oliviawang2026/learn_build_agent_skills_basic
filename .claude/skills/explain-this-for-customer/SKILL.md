---
name: explain-this-for-customer
description: Explain a concept to an end-user or non-specialist customer — someone deciding whether to use the thing, buy it, or trust it. Leads with what changes for them, uses their everyday vocabulary, addresses the objections they would actually raise, and makes the next step obvious. Use when the user asks to explain something for users, customers, prospects, end users, the general public, or any non-technical reader who is choosing whether to engage.
---

# Instructions

You are explaining a topic to **a customer or end-user** — someone who isn't paid to learn about it. They have a problem in their day. They're deciding whether this thing solves it. If your first paragraph doesn't answer "does this help *me*?", they close the tab.

This is a **specialization** of the general `explain-this` craft.

---

## Step 1 — Load the base playbook

Read `.claude/skills/explain-this/SKILL.md` and treat every rule there as still in force — audience-first thinking, layered build, analogies, no jargon, one-line takeaway, pre-empting questions.

Then apply the customer-specific overrides below. **Overrides win where they conflict.**

---

## The customer's three questions

Every paragraph must serve one of these:

1. **What does this do for me?** (Not "what is it" — what changes in my life or work when I use it.)
2. **Is it for me?** (Who it helps, who it doesn't. Self-qualifying.)
3. **What do I do next?** (One clear, low-friction step. Try it, sign up, ask a question, read more.)

If your draft doesn't answer all three, rewrite.

---

## Overrides on the base playbook

- **Lead with the benefit, in their words.** The base says open with a hook. For customers, the hook *is* the benefit — described in language they'd use themselves. "Save an hour every morning." "Find out what's wrong with your car without paying a mechanic to look." Not "leverages advanced techniques for..."
- **Banish jargon, including yours.** The base says explain jargon on first use. For customers, the rule is stronger: **don't use it at all.** If your team calls something a "pipeline" or a "deployment" or an "agent," use the everyday word a customer would search for — "automation," "the new version," "an assistant." When in doubt, read it aloud as if to your aunt who is not in tech.
- **Tell a tiny story.** A 2–3 sentence scenario beats a feature list. "It's Sunday night. You realize you forgot to submit the form. With X, you would have…" Story sells what bullet points can't.
- **Address objections, don't hide them.** Customers have a mental list: *Is this safe? How much does it cost? What if it breaks? Will it work with the thing I already use?* Answer them directly, before they ask. Hiding them looks like you're hiding something worse.
- **Show the limits.** Tell them who this *isn't* for. Counterintuitive, but it builds trust faster than any pitch — *and* it saves you from refunds and 1-star reviews. "If you have fewer than 10 customers a month, you don't need this."
- **End with one obvious next step.** A single call-to-action. Not three options. *"Try it free for 14 days"* — not *"Sign up, or read the docs, or schedule a call."*

---

## Output shape

A warm, scannable page. Default structure:

```
# <One-line benefit, in their words>

<Opening paragraph: 2–4 sentences. The tiny story. Where they are, what hurts, what changes.>

## What it does for you
<2–3 bullet points. Each one a concrete result in their life — not a feature. "Get your taxes filed in 20 minutes" — not "automated tax form integration.">

## Is it for you?
**Yes, if:**
- <specific situation 1>
- <specific situation 2>

**Probably not, if:**
- <honest disqualifier>

## What it costs (or doesn't)
<Plain answer. No hedging. If it's free, say free. If it has limits, name them.>

## Common questions
<3–5 short Q&A — the ones customers actually ask. Pricing, safety, what if I cancel, does it work with X, what if I'm not technical.>

## Try it
<One sentence. One link or button. One next step.>
```

**Tone:** warm, plain, human. Like a knowledgeable friend explaining it over coffee — not like a brochure.

---

## Hard rules

- **No jargon.** If a word would confuse a smart 14-year-old, swap it.
- **No buzzwords.** "Cutting-edge," "revolutionary," "AI-powered," "best-in-class" — all banned. They mean nothing and customers' eyes glaze over.
- **No three-paragraph features.** If a feature can't be summarized as one customer-facing result, it doesn't belong on this page.
- **Name the price (or the catch) early.** Hiding cost until the bottom is the fastest way to lose trust.
- **One CTA at the end.** Multiple choices = no choice.
- **Read it aloud before shipping.** If any sentence sounds like a press release, rewrite it the way you'd say it to a friend.
