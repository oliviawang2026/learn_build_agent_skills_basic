# 07 - Recap & Take It Home: From "Building Skills" to "Seeing Them Everywhere"

> This lesson doesn't teach you how to build anything new. It installs **a new pair of eyes** — so that the next time you're about to ask AI for help, your first instinct isn't *"let me ask Claude"* but **"wait — should I build an expert for this? And if so, which form?"**
>
> The first six lessons taught you **how to build**. This one teaches you **how to see**.

---

## Overview

We've come a long way.

Look at what your hands have already touched:

- **Lesson 01** — The mindset: build an expert first, then delegate the task. Why skills beat raw prompts. Why `description` is the hardest part to write.
- **Lesson 02** — Built [/summarize](.claude/skills/summarize) — the simplest prompt-skill — using the **mother skill** [/write-agent-skill](.claude/skills/write-agent-skill). First taste of *using a skill to build a skill*.
- **Lesson 03** — Ran [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) — a multi-step workflow skill with deliberate pauses for user feedback between stages.
- **Lesson 04** — Cracked open [/watchlog-insights](.claude/skills/watchlog-insights) — the "AI sandwich" — and watched AI drift in the deterministic domain.
- **Lesson 05** — Assembled [/explain-this](.claude/skills/explain-this) + three variations into a 1+N family. Changed one rule in the base, watched all three children update at once.
- **Lesson 06** — Ran the pipeline [/founder](.claude/skills/founder) → [/skeptical-investor](.claude/skills/skeptical-investor) → [/end-user](.claude/skills/end-user) → [/founder-revise](.claude/skills/founder-revise). Multiple peer skills, soft hand-offs, shared context file as baton.

**Those five forms cover most of what you'll ever need.** Seriously — don't undersell that. As of today, you're someone in this craft who **can write, edit, hand off, and compose** skills.

But here's the thing this last lesson exists to make you see:

> **What ultimately decides how much value this craft creates for you isn't how much your hands can build. It's how much your eyes can see.**

Most people who finish a "how to use the tool" course never actually use it — **not because their hands are clumsy**, but because they can't **see** the skill-shaped opportunities sitting in plain sight throughout their work and life. **The eyes never got installed.**

That's what this lesson is for.

---

## Learning Objectives

By the end of this lesson, you'll:

1. **Hold the entire course in one diagram** — see how the five skill forms relate, and understand why each one solves a fundamentally different problem. **The map itself is one of this lesson's most valuable artifacts.**
2. **Install the first eye: spotting skill candidates.** Look at a task and judge whether it's worth skill-ifying — rather than reflexively building everything or never building anything.
3. **Install the second eye: a decision tree for picking the right form.** Once you know it deserves a skill, pick the right shape — don't use 1+N for a pipeline job, don't use a script for a single-prompt job.
4. **Understand why "the most valuable skills aren't general-purpose tools"** — they're **your unique** norms, habits, and lessons-learned. **Nobody else can build that class for you — it's your moat.**
5. **Build the reflex: define the problem and the expert who solves it in the same breath.** This is the course's highest-order mindset, and what you should carry away above all else.
6. **Avoid the "skill-ify everything" trap.** When *not* to build a skill matters as much as when to.
7. **Leave with a month-long private practice** — no submission, no grade, just a question running quietly in the back of your head.

---

## What You'll Experience

**No exercises in this lesson.**

Not laziness — the learning mode is different:

- Lessons 02–06: you learned by **finishing a task** — run it, tweak it, compare, internalize.
- This lesson: you learn by **installing a sensor** — one that fires every time you reach for AI from now on.

**The real homework is the question that keeps rising in your mind over the coming month**: *"Should this be a skill? And if so, which form?"* **Every time you ask yourself, this lesson pays you a little more interest.**

So what you'll actually experience here is:

1. **Read a map** — connect the five forms into a single mental model rather than six disconnected islands.
2. **Install two eyes** — one for *"is this worth skill-ifying?"* and one for *"if yes, which form?"*
3. **Receive a worldview, not a technique** — the way you *see* tasks will change.
4. **Carry away a month-long private practice** — unscored, unsubmitted, just a habit of attention.

---

## Key Concepts

### 1. The Five Forms, Compressed Into One Map

Lay the five forms on a table and you'll see they're actually a combination of **two axes**:

| | One skill | Multiple skills cooperating |
|---|---|---|
| **Static instruction** | **L02** prompt-skill | **L05** 1+N family (shared rules) |
| **Dynamic, multi-step** | **L03** workflow skill<br>**L04** AI + script | **L06** pipeline (shared context + relay) |

Read that table twice.

- **Horizontal axis**: *Can one skill handle this, or does it need multiple skills?*
- **Vertical axis**: *Can one block of instructions cover this, or does it need to be broken into steps?*

**Any real task can be located somewhere in this 2×2 grid.** This map is your coordinate system from here on out.

> **Key insight**: The six lessons aren't six isolated tricks. They're **two axes of thinking, combined**. Internalize the axes and you can locate **any new pattern you encounter later** — even patterns we didn't teach. Future you will run into "orchestrator pattern" (one skill that dispatches work to others), "event-driven pattern" (skills that fire on conditions, not in sequence) — those live outside this 2×2, but **your judgment will extend to them naturally** because you already think in axes.

There's also a hidden line running through the diagram:

**Lesson 01 isn't in any cell — because Lesson 01 *is the map itself*.** The mindset it taught (build the expert first, infinite nesting, progressive disclosure) is **the spirit shared by every cell**. You can always look up *how* to write any one form again; but if you lose the L01 mindset, **knowing all five forms is pointless.**

> **Analogy**: A line cook learns five knife techniques — slice, dice, julienne, mince, chiffonade. But what makes someone an actual chef isn't memorizing the five techniques. It's looking at a pound of carrots and knowing **which technique this carrot calls for**. L01 is *the eye that reads the ingredient*. L02–L06 are *the knife work*. **Without the eye, all the knife work in the world is just muscle memory looking for direction.**

---

### 2. The First Eye: What's Worth Skill-Ifying?

This is one of this lesson's **core deliverables**.

Most people finishing this course will get stuck at one of two extremes:

- **Left extreme**: Skill-ifies nothing. Goes back to retyping prompts every day. Learned the course but didn't use it.
- **Right extreme**: Skill-ifies everything. Five-line one-off prompts get their own SKILL.md. `~/.claude/skills/` fills up with **dead skills used exactly once**, **directory pollution, cognitive overhead, and you can't find the ones that actually matter.**

**Both extremes are wrong.** **The sweet spot is in the middle — and it has criteria.**

Three classes of tasks are genuinely worth skill-ifying:

#### (a) **Repeated instructions** — the easy tier

> **If you've said the same thing to AI three times this week, skill-ify it.**

This is what L02 taught. Lowest barrier, most predictable payoff.

**Signals that say "build it":**
- **Genuinely recurring** — happens a few times a week, will keep happening for months.
- **Instructions are stable** — what you say each time is basically the same; you're not heavily customizing per situation.
- **Inputs vary, instruction doesn't** — same instruction handles raw text, a file, a URL, or a Slack snippet equally well.

**Watch for the false positive:**
- You said it three times this week, but each time the *real* request was different — the "repetition" is illusory. Skill-ifying produces a `description` nobody (including Claude) finds useful.

#### (b) **Multi-step processes with a real shape** — the middle tier

> **If "doing it all in one shot" produces shallow work at every step, it's a workflow.**

This is what L03 taught. The deciding criterion isn't *number of steps* — it's **whether the user needs to weigh in between steps**.

**Signals that say "build it":**
- **Earlier steps' outputs change later steps** — Step 1 going 5 degrees off becomes 30 degrees off by Step 3 unless you check in.
- **Each step produces a structurally different artifact** — not "paragraph, then paragraph, then paragraph," but "map, then shortlist, then calendar."
- **You can picture a real human expert who actually works in stages** — this is the most reliable check: if no real human expert breaks this work into stages, it probably isn't a workflow.

**Watch for the false positive:**
- A task looks multi-step but every step is the same kind of judgment, just repeated (e.g., translating 100 glossary entries). That's not a workflow — that's L04's *scale leverage* territory. Use a script.

#### (c) **Your unique norms, habits, lessons-learned** — the top tier

> **The most valuable skills aren't general-purpose tools. They're the ones only you can build. This is your moat.**

I'm going to spend more words here because this class is **the most underrated and the highest payoff.**

**Why this class is most valuable:**
- **Generic skills** (summarize, translate, explain, stress-test…) — **Anthropic's official repo has these; the community is racing to build them**. Your version is one among many. Your labor gets diluted.
- **Your own skills** — nobody else can build them, because nobody else has stood where you've stood. **Your labor stays exclusively yours.**

**What counts as "uniquely yours"?**

- **Your personal code review order and priorities** — most engineers check logic first; you check error handling first, then test coverage, then naming. That's five years of pull requests worth of muscle memory.
- **Your team's internal vocabulary, templates, and rituals** — "every OKR must have these three fields"; "quarterly retros follow these five sections"; "external emails never say 'we should' — say 'I recommend' or 'the team is doing'."
- **Your private heuristics for evaluating an idea** — not the MBA framework. The earthy one: *"would I still be thinking about this idea a month from now?"*
- **Your tone-calibration for tough emails** — when to open with "wanted to flag something" vs. when to lead with the ask. Five years of reading the room.
- **Your way of helping your kid with math homework** — ask a question first, give a real-life example, then make them explain it back to you.
- **Your family's cooking instincts** — "brown the garlic till golden, never dark." The kind of thing your hands know but your mouth can barely articulate.

**The shared traits of this class:**

1. **You can't articulate the principle, but you do it every time** — tacit knowledge.
2. **Someone else does this task in front of you, and you immediately know "no, do it this way"** — but you can only point to *examples*, not *rules*.
3. **If this method you've done 100 times suddenly vanished, your work product would visibly get worse** — it's already part of your competence.

> **Key insight**: **Writing down your unique method is itself an exercise in making tacit knowledge explicit.** You think you're just "building a skill." You're actually **putting your invisible playbook on paper for the first time.** **The moment that's done, your understanding of your own work goes up a level** — that's the *second-order payoff* of skill-ifying, and it's worth more than the skill itself.

**What good scenarios in this class share:**

- **You've actually done it many times** — not heard about it, not read about it. Lived through it 30+ times.
- **The method visibly changes the result** — your version of this task and a default version produce noticeably different outcomes.
- **You *could* teach it, but it's hard** — five minutes isn't enough, but in 30 minutes a new hire could roughly imitate you. **Those tasks are skill-ification gold.**
- **A new hire following your written method gets to 70%** — the remaining 30% is taste, which you let the AI improvise.

> **The punchline**: **General skills bottle "things AI can do." Your unique skills bottle "things only you can do, in the way only you do them."** The first lets AI substitute for things you used to do. **The second lets AI substitute for "you doing it your specific way."** **That's the real compounding.**

---

### 3. The Second Eye: A Decision Tree for Picking the Form

Once you've decided this is worth skill-ifying, the next question is: **which of L02–L06's forms?**

This decision tree is this lesson's **second core deliverable.**

```
You see a task worth skill-ifying →

[Q1] Can it be handled with one block of instructions?
├─ Yes → L02 prompt-skill. Simplest, fastest payoff.
│        Examples: /summarize, /translate-tech, /code-comment
│
└─ No (needs steps) ↓

[Q2] Can one role/perspective handle it? Or does it need multiple?
├─ Multiple roles needed (different personas / viewpoints / specialties)
│   → L06 pipeline
│       Example: /founder → /skeptical-investor → /end-user → /founder-revise
│       Example: content factory (draft → edit → proofread → publish)
│       Example: customer support flow (triage → resolve → follow up)
│
└─ One role handles it ↓

[Q3] Does it contain "must be exact and repeatable" sections?
├─ Yes → L04 AI + script (sandwich)
│        Example: /watchlog-insights (prose → JSON → narrative)
│        Example: bulk-extract from 8,000 PDFs
│        Example: archive files by strict naming rules
│
└─ No (all fuzzy judgment) → L03 workflow skill
       Example: /plan-a-learning-plan (map → shortlist → weekly plan)
       Example: home reno workflow, job-search prep, quarterly retro

[Orthogonal] Have I built a similar skill already, and this is just "a different audience/situation"?
→ Refactor: pull out a base, build N variations → L05's 1+N family
    Example: /explain-this family (executive / engineer / customer / kid)
    Example: email family (to boss / to client / to peer)
    Example: summary family (5-min / 30-sec / headline)
```

**Pause and stare at this tree for a moment.** A few design choices worth noting:

- **The first cut is "one block or many steps?"** — this decides whether you land on L02 or somewhere in L03–L06.
- **The second cut is "one role or many?"** — L06's whole essence is *splitting the roles*. **Anytime your instinct is "let one AI play multiple personas," the answer is almost certainly L06.**
- **The third cut is "fuzzy or deterministic?"** — this decides whether you need a script in your skill. **L04's lesson isn't "learn Python" — it's "spot the deterministic parts of any task."**
- **L05's 1+N sits orthogonally** — it doesn't share an axis with the others. **Any form of skill, if you find yourself building a second similar one, should make you consider lifting a base.** That's why it's parked under "orthogonal."

> **Analogy**: Renovating a house. Walk into a room and the first cut is *"living room or bedroom or kitchen?"* — different function, different design. That's the L02–L06 *"which form?"* question. Now look at two bedrooms that resemble each other: the second cut is *"should these share a baseline spec?"* That's L05's 1+N. **Two different questions, independent of each other.**

#### One Important Caveat About This Tree

**In the wild, these forms get composed:**

- A pipeline (L06) leg might internally be a workflow (L03) — e.g., `/founder` has its own Step 0/1/2 inside.
- A workflow (L03) step might shell out to a script (the L04 spirit) — e.g., Step 2 calls `python analyze.py` for exact stats.
- A 1+N family's (L05) base **might itself be a workflow** — the base says "every explanation goes through Step 1: pick reader → Step 2: pick anchor → Step 3: build the ladder."

**The tree is the spine, not a set of mutually exclusive boxes.** Mentally treat the five forms as **building blocks**; real tasks tend to be **combinations.**

---

### 4. Counter-Wisdom: When *Not* to Build a Skill

Every prior lesson had a "counter-wisdom" section — this one is no exception. **Learning when *not* to build is as important as learning when to build.**

**Don't build a skill if:**

#### (a) **It's genuinely a one-off.**

You need a best-man speech tonight, you'll deliver it once at the wedding, then never again — **don't build `/wedding-toast`.** One-off tasks deserve one-off prompts. **Skills exist to serve things that will recur.**

**Test**: Can you reasonably predict you'll do this **at least three more times** in the future? If no, skip it.

#### (b) **You haven't done this yourself enough times.**

You just picked up photography last weekend — **don't build `/photo-critique`** yet. You haven't built the judgment yourself, so the skill you write will encode **your ignorance**. Wait until you've shot 500 frames and your own taste has formed. **Then** lift it into a skill. What comes out then is real craft.

> **Rule**: Skills are for **sedimenting something you already know how to do.** Not for **fabricating something you don't yet know how to do.** The first is compounding; the second is hallucination.

#### (c) **It's "the same kind of task," but every instance is genuinely different.**

Writing a customer-apology email, welcoming a new teammate, drafting a birthday note for an old friend — these *look* repeatable, but each one's tone, relationship history, and immediate context is genuinely different. Forcing a skill on them produces **a stiff template** that's harder to override than to skip. **Just don't.**

**Test**: Can you imagine **one set of instructions** working for the next 10 concrete instances? If no, skip it.

#### (d) **Skill cost > skill payoff.**

Skills aren't free:
- Time to write the `SKILL.md`.
- Time tuning the `description` (so Claude actually auto-loads it).
- Mental overhead — remembering it exists a year from now.

**If a task happens 2–3 times a year and a 30-second prompt does the job — don't build it.** **Skills serve high-frequency tasks; low-frequency ones get prompts.**

> **One-line rule**: **Will-recur + stable-shape + saves-real-time → build it now. Missing one → wait.**

#### (e) **The gray zone: building a skill as a personal notebook.**

There's a legitimate gray zone — **you're building a skill as a *note-to-self*, not necessarily for Claude to auto-trigger.**

Example: you write up "the five mistakes I made in last year's product launches" as `~/.claude/skills/my-launch-lessons/SKILL.md`. **Mostly to keep yourself accountable.** Whether Claude ever auto-loads it is a bonus, not the goal.

**That's fine.** A SKILL.md is **also a form of self-encoded notebook** — one that Claude happens to be able to read. **But be clear-eyed about which purpose you're serving:** **if it's for you, don't agonize over the description; if it's for Claude, the description matters more than the body.** **Trying to do both halfway does neither well.**

---

### 5. The Punchline: Define the Problem and the Expert in the Same Breath

This is the **spiritual core** of this lesson.

Think about how most people's chain of thought runs:

> *"I have a problem X"* → *"Claude, do X for me"*

**Two steps. Done.**

Here's how your chain of thought should run after this course:

> *"I have a problem X"* → ***"Wait — will this problem come back?"*** → ***"If yes, I should build the expert who handles X, and *then* hand X to that expert."*** → ***"And while I'm at it, the way *I personally* would handle X — those fingerprints — should go into the expert."***

**Four steps. The two extra steps are the difference between you and 90% of the world.**

> **The punchline**: **At the same instant you define the problem, you start building the expert who will solve it — and that expert will carry the fingerprints of how you specifically do this thing, forever, replaying your best self every time the problem recurs.**

Here's the magic of this stance:

> **Every problem you solve adds one expert to your roster — an expert who never gets sick, never quits, never forgets, never demands a raise. And that expert's competence is the *mirror* of the way you handled the problem that day — permanently frozen, infinitely replayable.**

This is why Lesson 01's tagline was *"using AI beats 90%; building agents beats 99%"* — **the second clause is something most people never even attempt.** They stay at "asking AI" for their entire careers.

You — finishing this course today — start compounding in a way most of them can't even see.

---

## Reflection: What Did We Learn?

Compressing the lesson into a few lines:

- **The first six lessons gave you the *hands*. This one installs the *eyes*.** Hands without eyes is muscle memory looking for somewhere to go.
- **The map**: L02–L06 sit on two axes — *one block vs. many steps* × *single skill vs. cooperating skills*. Internalize the axes, locate any future pattern by yourself.
- **The first eye — what's worth skill-ifying:** repeated stable instructions, multi-step processes with real shape, **and (most valuable) your unique norms / habits / lessons-learned**. The last class is your moat.
- **The second eye — which form to pick:** one-block vs. steps → one-role vs. many → fuzzy vs. deterministic. L05's 1+N is orthogonal — apply whenever you're building "the second similar skill."
- **Counter-wisdom**: one-offs, things you haven't done enough times, things that look repeatable but aren't — **don't build skills for these.** Skills serve high-frequency, stable-shape, time-saving work.
- **The highest-order reflex**: **define the problem and the expert in the same breath.** The hallmark of someone who's left "AI user" and entered "AI team builder."
- **The compounding truth**: every skill you build is a mirror of your competence, permanently frozen. **Your `~/.claude/skills/` folder a year from now is your *capability map* for the year.**

---

## Mentor's Note

**What I most want you to walk away with —**

Not "I can now tell whether something should be skill-ified."
Not "I have a decision tree."

But —

> **Every time I'm about to reach for AI to do something, there's a one-second pause in my head where I ask: (1) Will this come back later? (2) If yes, I should be doing it AND quietly capturing how I do it into a skill, in the same motion. (3) That stance — "build the tool while doing the work" — turns every workday into asset-building for myself.**

This isn't a *technique*. It's a **change in disposition.**

Someone who finished this course and someone who didn't, doing the same amount of work, will diverge visibly within a year:

- The one who didn't: solved 100 problems, all of them gone into the wind.
- The one who did: solved 100 problems, **and ended up with 30 skills**, each one replaying "the version of you who did this thing right."

**Those 30 skills are the compounding engine this course installs in you.**

---

**Why "seeing skills" is harder than "building skills" —**

Honestly: writing a `SKILL.md` is manual labor. **You finished six lessons, you can do it.**

But **seeing that a thing is a skill candidate** — that's not manual labor. **That's vision.** **Two people with different eyes will see completely different things looking at the same task:**

- A regular person looking at "writing this status update to my manager *again*" — sees *an annoying task*.
- Someone who finished this course, looking at the same task — sees ***"I've done this five times this month, and my 'shape' is pretty stable — that's a perfect prompt-skill candidate."***

**Same task. One person sees a burden, the other sees an asset.**

**Once those eyes are installed**, your workday will start surfacing **5–10 skill candidates a day**. **You don't have to build them all** (re-read the counter-wisdom section), **but you'll *see* them.** **That's the wedge between you and everyone else from now on.**

---

**On "your unique norms, habits, and lessons-learned" —**

I covered this in Key Concept 2, but I'm going to **say it again here** — because this is the part of the lesson **most prone to being underestimated.**

The default first instinct when building skills is to mimic Anthropic's official repo: **summarize, translate, code review, commit messages, retrospective notes…** All fine. **But these are *generic tools* — your version is broadly interchangeable with anyone else's.**

**What will actually open a gap between you and others is this:**

- Your company's internal terminology and templates.
- The three years' worth of mistakes your team has gradually stopped making (you know them by heart at this point).
- Your private SOP for some task you do all the time (you can't quite articulate the principles, but the steps are consistent).
- Your earthy way of evaluating whether some idea deserves a "yes."
- The little dance you do to land the tone on tough emails to clients.

**The instant you write these things down**, the result is a one-of-a-kind asset in the world. **Nobody can copy it, because the source isn't a book or a blog — it's only inside your head.**

**The moment you skill-ify one of these**, you get **"a reusable instance of your tacit competence"** — and the value of that isn't *time saved*. It's **letting your most distinctive abilities show up in full at every recurrence, regardless of your mood, energy, or distraction level that day.**

> **My biggest wish for you**: a year from now, when you look at your `~/.claude/skills/` folder, **at least 5–10 of those skills will be ones "only you could have built."** **The day that's true, you're no longer "someone who uses AI" — you're "someone using AI to bottle their most distinctive abilities into permanently replayable artifacts."**

---

**On the arc of the six lessons —**

Here's how I designed the arc:

- L01 — **Worldview**: build the expert first, then delegate.
- L02 — **MVP**: skill-ifying isn't hard.
- L03 — **First complexity jump**: multi-step inside one skill.
- L04 — **Second complexity jump**: AI ↔ script division of labor.
- L05 — **Reuse jump**: multiple skills sharing rules.
- L06 — **Cooperation jump**: multiple skills relaying work.
- L07 (this one) — **Back to worldview, but now with five forms in your hands.**

**L01 and L07 are bookends.** Same message at both ends: ***build the expert first, then do the work.*** But the five forms you've personally built in between mean **this isn't an abstract slogan anymore — it's muscle memory.**

**That's the arc.** You finished it today.

---

**One last action to leave you with —**

In the coming month, **don't carve out time to "build skills."** That's contrived.

Instead — **let that "should this be a skill?" question hum in the background of your normal workday.** Concretely:

- **Pick three everyday-life scenarios.** Things you do on autopilot — weekly family decisions, your set way of helping your kid with homework, how you triage your inbox on Monday mornings… **Anything you do without thinking.** Stare at it: is there skill-shaped potential here?
- **Pick three professional / work scenarios.** Your habitual structure for status updates, your code-review order, your default document layout… **Anything that's already in your muscle memory.** Stare at it: would writing this down help others — or stabilize your own output?

> **I'm not asking you to build them.** **This lesson has no homework.**
>
> But **a month from now**, if you can name at least six "I can see this as a skill candidate" scenarios — **even if you haven't built a single one** — this lesson **truly** installed the eyes.
>
> **Whether you build is a separate question. Seeing them is the whole point of this lesson.**

If one day you can't resist building one — even just one — look back later, and you'll find **that one skill is worth more than every previous use of AI combined.**

Because that one is **uniquely yours.**

---

## A Practice (Not an Exercise) For the Next Month

This isn't homework. **It's a practice to install in the back of your head.**

#### Practice 1: Install "skill-candidate" vision

> **Goal**: Starting today, **see at least one skill candidate per day.**

#### What to do

**Last 30 seconds of each day** — ask yourself one question:

> *"Of the things I asked AI today, was there anything I've now said three or more times this week?"*

If yes — jot it down (a sticky note, an Apple Note, anything).

**A week later, look at your jottings:**

- Some "repetitions" are **genuinely repeated** — those are prompt-skill candidates.
- Some "repetitions" are **fake** — each time the real request was different — strike those off.
- Some "repetitions" you **hadn't even noticed you were repeating** — **those are the most valuable**. Your AI usage before vs. after recognizing them will be very different.

#### Practice 2: Surface "your unique method"

> **Goal**: Force one of your *uniquely yours* methods onto paper — not to ship a skill, but **so you can see it.**

#### What to do

Pick something you've done **at least 50 times**:

- Your standing structure for status reports.
- Your default opening questions for a 1:1.
- Your warm-up routine in a first client meeting.
- Your hand-feel for cooking a specific dish.

**Spend five minutes writing it down** — **plain language, no polish.**

Then look at what you wrote:

- Could a new hire **follow this and produce 70% of your quality?**
  - **Yes** → that's a candidate for the **most valuable class of skill.** Build it.
  - **No** (*"the feel doesn't translate to words"*) → **you need to do this thing more times yourself**, until the principle starts to surface. **Don't try to skill-ify a competence you can't yet articulate.**

#### Practice 3: Run the decision tree in real time

> **Goal**: Every time you're about to build a skill, **walk through the decision tree first.**

#### What to do

Next time you reach for `/write-agent-skill` — **don't yet.** First walk through:

1. Can this be handled with **one block of instructions**?
2. If not, can **one role** do it, or do you need multiple?
3. If one role, does it contain **"must be exact"** parts?
4. **Have I built something similar before?** If yes — consider lifting a base.

**Walk through those four questions, then build.** The form picks itself; **no agonizing.**

#### What you'll notice over the month

- **Your "what form is this?" anxiety disappears** — you used to worry about picking wrong; now you have a tree.
- **Your skill repertoire diversifies** — you used to only build prompt-skills; now you'll build 1+N, pipelines, sandwiches.
- **More importantly — you'll *see* more than you *build***. **That's this lesson's real payoff. Seeing is half the win.**

---

## Quick Reference

**Two diagrams worth pinning above your desk —**

#### Diagram 1: The map of forms

```
                    ┌────────────────────────────────┐
                    │ L01: Mindset (build the expert) │
                    │   ─ shared spirit of all forms ─│
                    └────────────────────────────────┘
                                  │
                                  ▼
                ┌──────────────────────────────────┐
                │                                  │
          One skill                       Multiple skills cooperating
                │                                  │
        ┌───────┼───────┐                  ┌──────┴───────┐
        │       │       │                  │              │
       L02     L03     L04                L05            L06
       prompt  workflow AI+script         1+N family    pipeline
                                          (rules)       (context+relay)
```

#### Diagram 2: The decision tree

```
You see a task worth skill-ifying
        │
        ▼
[1] One block of instructions?
├─ Yes → L02 prompt-skill
└─ No ↓
[2] One role, or multiple?
├─ Multiple → L06 pipeline
└─ One ↓
[3] Contains "must be exact" parts?
├─ Yes → L04 AI + script
└─ No → L03 workflow

[Orthogonal] Built a similar one before?
  → If yes + ≥50% overlap: lift a base → L05's 1+N
```

#### The three questions for "is it worth skill-ifying?"

> **(1) Will it recur?**
> **(2) Is the shape stable across instances?**
> **(3) Does building it save real time or improve output?**
>
> **Three yeses → build now.**
> **Missing one → wait.**

#### The one question for "is this uniquely yours?"

> **Could a new hire follow my written method and produce 70% of my quality?**
>
> **Yes → skill-ify immediately** — this is your moat.
> **No → you haven't figured this task out yourself yet.** **Do it more times before bottling it.**

---

#### Six-lesson quick index

| Lesson | Form | Lead skill | When to use |
|---|---|---|---|
| L01 | Mindset | — | The worldview underneath every other form |
| L02 | prompt-skill | [/summarize](.claude/skills/summarize) | Repeated 3+ times, stable shape |
| L03 | workflow skill | [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) | Multi-step with real user hand-offs between steps |
| L04 | AI + script | [/watchlog-insights](.claude/skills/watchlog-insights) | Has deterministic parts, or needs scale leverage |
| L05 | 1+N family | [/explain-this](.claude/skills/explain-this) + 3 variations | Sibling tasks with ≥50% shared craft |
| L06 | pipeline | /founder → /skeptical-investor → /end-user → /founder-revise | Multiple perspectives, ordered relays |
| L07 | Vision | — | Eyes for spotting candidates + picking forms |

**The mother skill (builds every other skill):**

```
/write-agent-skill
```

**Whenever you want a new skill, that should be your first command.**

---

#### Key files in this lesson

- [README.md](README.md) (this document) — concept walkthrough + two diagrams + three practices
- [docs/tutorials/01-What-Is-Agent-Skill/README.md](docs/tutorials/01-What-Is-Agent-Skill/README.md) — L01 recap
- [docs/tutorials/02-Your-First-Skill/README.md](docs/tutorials/02-Your-First-Skill/README.md) — L02 recap
- [docs/tutorials/03-Skill-As-A-Workflow/README.md](docs/tutorials/03-Skill-As-A-Workflow/README.md) — L03 recap
- [docs/tutorials/04-Skill-Plus-Python-Script/README.md](docs/tutorials/04-Skill-Plus-Python-Script/README.md) — L04 recap
- [docs/tutorials/05-One-Base-Plus-N-Variations/README.md](docs/tutorials/05-One-Base-Plus-N-Variations/README.md) — L05 recap
- [docs/tutorials/06-Skills-That-Call-Each-Other/README.md](docs/tutorials/06-Skills-That-Call-Each-Other/README.md) — L06 recap
- [CLAUDE.md](CLAUDE.md) — project entry point and dev environment

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills open standard](https://agentskills.io)
- [Anthropic's official skills repo](https://github.com/anthropics/skills)
- [Anthropic Engineering Blog: Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

---

**The course is done.**

**Your real work — building your team of experts — is just starting.**

**You're not going out empty-handed.** You're walking out with **five forms in your hands, two new eyes in your head, and one question that will never stop echoing:**

> ***"Wait — should I build the expert for this first?"***

**That question is the entire point of this course.**

**See you in a year. By then, I hope your `~/.claude/skills/` folder is full of experts only you could have built.**

**See you then.**
