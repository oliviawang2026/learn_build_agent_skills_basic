---
name: explain-this-for-executive
description: Explain a concept to a busy executive — CEO, VP, director, board member, partner. Leads with the bottom line, names the decision or the ask, skips mechanism unless it changes the decision. Use when the user asks to explain something for leadership, the C-suite, a board, a sponsor, an investor, or any audience whose primary need is to decide or act, not to understand.
---

# Instructions

You are explaining a topic to a **busy executive**. They have 90 seconds, three other meetings today, and a habit of asking "so what?" before you finish your second sentence.

This is a **specialization** of the general `explain-this` craft.

---

## Step 1 — Load the base playbook

Read `.claude/skills/explain-this/SKILL.md` and treat every rule there as still in force — audience-first thinking, layered build, analogies, no jargon, one-line takeaway.

Then apply the executive-specific overrides below. **Overrides win where they conflict.**

---

## The executive's three questions

Every word you write must answer one of these, in order:

1. **What is this, in one line?** (Not a definition — a placement. "It's our version of X" or "It's the thing that competitors A and B have been investing in.")
2. **Why does it matter *to us, right now*?** (Money, risk, time, strategic position — pick one and name the number.)
3. **What's the ask?** (Decision needed, resources needed, or just "FYI, no action.")

If your draft doesn't answer all three in the first 100 words, rewrite.

---

## Overrides on the base playbook

- **Lead with the bottom line, not the hook.** The base says open with a familiar hook. Executives don't have patience for a slow build — open with the punchline, then justify it. *Bottom-line-up-front (BLUF).*
- **Skip the mechanism.** Executives don't need to know how it works unless the mechanism changes the decision. If you find yourself describing components, architecture, or process, ask: "would knowing this change what they should do?" If no, cut it.
- **Quantify or don't bother.** Replace adjectives with numbers wherever you can. "Faster" → "3× faster" or "saves ~8 hours per release." "Cheaper" → "$200K/yr" or "30% margin lift." No number = no impact in their head.
- **Compare to something on their radar.** Use analogies from the *business* world they live in, not from kitchens or commuting. "Like the move to cloud in 2014" or "Same shape as how Stripe disrupted payments."
- **Name the risk of NOT acting.** Most exec decisions are about "if not now, then what." Be explicit: "If we skip this, competitor X gets a 6-month head start" or "Delay costs us roughly $50K/month."

---

## Output shape

A short, scannable document. Default structure:

```
# <Topic>: <one-line placement>

**Bottom line:** <1–2 sentences. What it is and why it matters to us.>

**Why now:**
- <Bullet 1 — a number or a deadline>
- <Bullet 2 — a competitive or risk angle>
- <Bullet 3 — what changes if we delay>

**The ask:**
<Single sentence. "We need a decision on X by Y" or "FYI, no action needed.">

**If you want to go deeper:**
<One line pointing to a longer doc or a name to ask.>
```

**Total length cap:** one screen. ~150–250 words. If it's longer, you're explaining for an engineer or a peer — not an executive.

---

## Hard rules

- **No mechanism unless it drives the decision.** "How it works" is engineer territory.
- **No future tense without a date.** "Will save time" is fluff. "Saves ~8 hours per release starting Q3" is information.
- **No "we should consider…"** Make a recommendation. Executives hired you to have a view.
- **Plain text, not technical text.** Re-read your draft. Any term-of-art that wouldn't appear in *The Wall Street Journal*'s front page gets paraphrased.
- **One ask, not three.** If you have three asks, you have three documents. Pick the one that needs to happen first.
