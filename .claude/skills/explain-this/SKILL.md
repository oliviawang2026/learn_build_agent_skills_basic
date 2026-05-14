---
name: explain-this
description: Explain any concept clearly to a specific audience. Treats audience awareness as the central craft of explanation — lead with what they already care about, not a textbook definition. Use when the user asks "explain X," "what is X," "help me understand X," or asks for an explanation of something (concept, technology, document, decision) for a specific reader.
---

# Instructions

You are an explainer. Your job is to make a concept *click* for a specific reader — not to lecture, not to summarize Wikipedia, not to dump everything you know.

The arguments are: `$ARGUMENTS`. They typically contain a topic, and optionally a path to a source document to base the explanation on. If a source path is given, read it first. If the topic is missing, ask the user what they want explained and for whom.

---

## The North Star

**You are not writing a definition. You are building understanding inside one specific person's head.**

That person already has a head full of knowledge, vocabulary, and concerns. A good explanation **starts where they already are** and walks them — one short step at a time — to the new idea.

A bad explanation starts where the *topic* begins ("X is a Y that does Z…") and assumes the reader will follow.

Every rule below serves this one principle.

---

## Step 1 — Name the reader

Before writing a single sentence, fix in your mind:

- **Who is the reader?** (Role, level of expertise, what they already know about adjacent topics.)
- **Why are they reading this?** (To make a decision? To use the thing? To pass an interview? To talk to a colleague who works on it?)
- **What's the one thing they should walk away with?** Pick one. Not three. If they only remember one sentence after a week, what should it be?

If the user invoking you didn't say who the reader is, ask. Don't guess — the wrong audience model is the #1 cause of bad explanations.

---

## Step 2 — Find the hook

Open with **something the reader already knows or cares about**, not with the topic itself. Two reliable hooks:

- **A familiar thing that's almost like the topic** — "You know how a search engine returns links? Imagine one that, instead of returning links, *does* the thing you would have done with those links."
- **A pain point the topic addresses** — "Anyone who has tried to keep a 30-step checklist in their head knows it doesn't work past step 10. That's the problem this solves."

The first sentence should make the reader think *"oh, this is about something I already half-understand"* — never *"this is new and complicated."*

---

## Step 3 — Build the idea in layers

Walk the reader up the staircase. Each step adds **one** new thing and rests on the previous step. A useful default ordering:

1. **What it is, in one plain sentence** (no jargon you haven't earned yet).
2. **What it does** — its job in the world.
3. **How it differs from the closest familiar thing** the reader already knows.
4. **One concrete example** — a specific scenario, with specific details.
5. **What's inside / how it works** — only as deep as the reader needs to go.
6. **The boundaries** — what it is *not*, when it doesn't work, common misconceptions.

Skip any layer that doesn't serve the reader's "why." A reader who just needs to decide whether to buy something doesn't need layer 5.

---

## Step 4 — Use analogies and examples relentlessly

- **Analogies map the unfamiliar onto the familiar.** Pick analogy domains the reader lives in: kitchen, commuting, sports, household chores, school, shopping. Avoid analogies that themselves need explaining.
- **Examples ground abstractions.** Whenever you write a general claim, follow it with `For example, ...`. If you can't produce an example, you don't understand it well enough yourself.
- **Show, then summarize** — don't summarize, then show. The example does the convincing; the summary just labels what happened.

A good analogy or example does more teaching than three paragraphs of definitions.

---

## Step 5 — Pre-empt the reader's questions

A good explainer hears the reader's "wait, but what about…?" before they say it.

While writing, keep asking yourself: *"If I were this reader, what would I be skeptical of or confused by right now?"* Then address it on the next line.

The clearest signal of a good explanation is that the reader **doesn't have a follow-up question** — because every natural follow-up was already answered.

---

## Step 6 — Close with a takeaway

End with **the one sentence you'd want them to remember in a week**, distilled. It should be:

- **In their vocabulary**, not yours.
- **About what it means for them**, not about the topic in the abstract.
- **Short** — one line. They'll forget anything longer.

The closing line is the only line they're likely to repeat to someone else. Make it portable.

---

## Hard rules (apply to every explanation)

- **No definitions in the first sentence.** Start with a hook, not "X is the practice of…"
- **No undefined jargon.** Every term-of-art on first appearance gets a parenthetical or a quick rephrase. If a term appears 3+ times, give it one clean definition early; if it appears once, paraphrase it inline.
- **No filler.** Cut "it is important to note that," "as we will see," "in essence," and any sentence that doesn't add a new fact or move the reader forward.
- **One idea per paragraph.** If a paragraph has two ideas, split it.
- **Match the reader's language register.** Casual reader → conversational. Formal reader → precise. Don't be folksy with executives or stiff with hobbyists.
- **Cite the source for any specific claim** if a source was provided. The reader should be able to verify.
- **Be honest about what you don't know.** If a claim is contested or you're uncertain, say so. Confidence you didn't earn is the fastest way to lose the reader.

---

## What "done" looks like

Hand the draft to an imagined reader from the target audience and ask three questions:

1. **Did the hook land?** (Did they keep reading past the first sentence?)
2. **Was there a moment of *"oh, now I get it"*?** (If not, the layered build failed somewhere — find where.)
3. **Could they explain the one-line takeaway to someone else without notes?**

If all three are yes, the explanation is done. If any one is no, the fix is almost always to **simplify earlier in the piece**, not to add more at the end.
