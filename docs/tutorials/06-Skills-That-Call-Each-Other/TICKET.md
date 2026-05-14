# Build a Skill Pipeline — and Install the "Split the Roles" Reflex

## Objective

The point of this lesson isn't to memorize the pipeline pattern. It's to install three reflexes:

**(1)** When you see a task that needs **multiple perspectives to think through**, your first instinct stops being "let one AI handle it" and becomes **"how many roles does this need, and what's the order between them?"**
**(2)** You feel — viscerally — why one skill playing many roles produces mush (persona blur, perspective decay, context contamination), and you instinctively **give each role its own home.**
**(3)** When you need to extend a pipeline, your default is **"write one new leg + edit two neighbors' upstream/downstream declarations"** — not "rewrite the whole thing."

This ticket walks you through running the LunchPilot pressure-test pipeline end to end, running it on **your own real idea**, and then slotting a brand-new role into the pipeline yourself.

Read the tutorial: [06 - Skills That Call Each Other](https://github.com/easyscale-academy/learn_build_agent_skills_basic-project/tree/06-Skills-That-Call-Each-Other)

## Actionable Items

1. **Read `README.md` (or `README-cn.md`) end-to-end.** Pay extra attention to:
   - Key Concept 1 — the boundary between today's pipeline (horizontal) and lesson 05's 1+N (vertical). **They solve different problems and don't replace each other.**
   - Key Concept 2 — why one skill playing many roles produces persona blur + perspective decay + context contamination.
   - Key Concept 3 — `project-context.md` is a shared **state** file (data), not a shared **rules** file (a base). Files-as-batons.
   - Key Concept 4 — "soft invocation": skills don't function-call each other; they explicitly declare upstream/downstream in `SKILL.md` and tell the user what to run next.
   - Key Concept 5 — the real leverage isn't reuse, it's **independent maintainability + independent reusability of each leg.**

2. **Open the pre-filled example context** at [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md). **Read it once** — get a rough sense of what the LunchPilot idea is, who the target user is supposed to be, and what feedback the founder wants.

3. **Read all four `SKILL.md` files** and feel the structural pattern:
   - [.claude/skills/founder/SKILL.md](.claude/skills/founder/SKILL.md) — entry point, no upstream
   - [.claude/skills/skeptical-investor/SKILL.md](.claude/skills/skeptical-investor/SKILL.md) — upstream is `/founder`
   - [.claude/skills/end-user/SKILL.md](.claude/skills/end-user/SKILL.md) — upstream is `/founder`, **deliberately does NOT read the VC's critique**
   - [.claude/skills/founder-revise/SKILL.md](.claude/skills/founder-revise/SKILL.md) — upstream is everything; final leg

   For each file, locate four structural elements:
   - The `Pipeline position` block (`Upstream` / `Reads` / `Writes`)
   - The `Step 1 — Read inputs` instruction (what files this leg reads)
   - The `Step 3 — Write output` instruction (what artifact file this leg writes)
   - The `Downstream skills` block (what the AI will suggest to the user when done)

4. **Run the full pipeline on the bundled LunchPilot example, leg by leg.** Don't skip ahead — actually read each artifact before running the next skill.

   ```
   /founder examples/06-Skills-That-Call-Each-Other/lunchpilot
   /skeptical-investor examples/06-Skills-That-Call-Each-Other/lunchpilot
   /end-user examples/06-Skills-That-Call-Each-Other/lunchpilot
   /founder-revise examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

5. **At each leg, confirm the hand-off works as advertised:**
   - **After `/founder`** — open `pitch-v1.md`. Did the AI proactively suggest `/skeptical-investor` as the next step?
   - **After `/skeptical-investor`** — open `investor-critique.md`. Does the critique actually quote or paraphrase specific lines from `pitch-v1.md`? Did the AI suggest `/end-user` next?
   - **After `/end-user`** — open `user-reaction.md`. Is it written in first person as a specific user persona (not "users would think...")? Did the AI suggest `/founder-revise` next?
   - **After `/founder-revise`** — open `pitch-v2.md`. Does the "What changed from v1" paragraph honestly reflect what got addressed, conceded, or pushed back on?

6. **Lay `pitch-v1.md` and `pitch-v2.md` side by side and diff them.** Specifically:
   - Which sections got sharpened (engaged with critique)?
   - Which sections got conceded (acknowledged a gap)?
   - Which sections did the founder push back on (rejected a critique with reasoning)?
   - Any sections that look unchanged — are they truly untouched by the critiques, or did the founder dodge?

7. **Run the "counter-experiment" to feel persona blur firsthand.** Open a brand-new chat (fresh context) and paste this prompt:

   > *"Below is a product idea. Please give me feedback on it from FOUR perspectives, in one response: (1) as a passionate founder pitching, (2) as a skeptical Series A investor, (3) as a real target user, (4) as a technical co-founder. Be thorough on all four. [paste the contents of `project-context.md` here]"*

   **Save the response.** Then compare it to the four artifact files produced by the pipeline. Specifically:
   - Is the VC voice in the monolithic response as sharp as it is in `investor-critique.md`?
   - Is the user voice as concretely lived-in as it is in `user-reaction.md`?
   - Do the later perspectives (especially the technical one) get noticeably less detail?
   - Are there places where the monolithic response avoids a sharp question the pipeline version asks?

   **Write down at least one specific quality gap** you can point to. That gap is your evidence — and your reason to never let one skill play many roles again.

8. **Pressure-test an idea of your own.** Pick one — any one — from your real life:
   - A side project you've been mulling
   - A workflow change you want to push at work
   - A family decision (moving, school choice, a big purchase)
   - An essay or talk you want to write

   Create a folder and a `project-context.md` in it (use the LunchPilot file as a format reference):

   ```bash
   mkdir -p ~/Documents/my-pitch
   ```

   Fill out the four sections: `## The idea`, `## Target user`, `## Current stage`, `## What I want feedback on`.

9. **Run the pipeline on your own idea:**

   ```
   /founder ~/Documents/my-pitch
   /skeptical-investor ~/Documents/my-pitch
   /end-user ~/Documents/my-pitch
   /founder-revise ~/Documents/my-pitch
   ```

   **Read `pitch-v2.md` honestly.** Did the VC or user surface anything you hadn't fully thought through? **Write down one specific concern** that came up which you'd been quietly avoiding.

10. **Slot a new leg into the pipeline: build `/technical-cofounder`.**

    Decision: insert it **after `/end-user` and before `/founder-revise`** (so the revise step can absorb business + user + technical feedback all at once).

    ```bash
    mkdir -p .claude/skills/technical-cofounder
    ```

    Write `SKILL.md` modeled on `/skeptical-investor`'s skeleton. Include all of:
    - **frontmatter** — `name` and a `description` that says when this skill should trigger and what it depends on
    - **Persona** — an 8-years-experience technical co-founder; cares about cold-start data, model feasibility, whether an MVP ships in 3 months, tech debt
    - **Pipeline position** — Upstream: `/end-user`; Reads: `project-context.md`, `pitch-v1.md`; Writes: `tech-critique.md`
    - **Step 1–3** — what files to read, what to do, where to write
    - **Hard rules** — at least one ("don't rewrite the pitch — output critique only" is a safe default)
    - **Downstream skills** — suggest `/founder-revise` next

11. **Edit the two neighbors' `SKILL.md` files** — this is the "coordination cost" of the pipeline:
    - **`/end-user/SKILL.md`** — update the `Downstream skills` block to suggest `/technical-cofounder` instead of `/founder-revise`.
    - **`/founder-revise/SKILL.md`** — add `tech-critique.md` to the `Reads` line; update the instructions so the v2 pitch absorbs technical feedback alongside business and user feedback.

12. **Run the extended pipeline** (on LunchPilot or your own idea):

    ```
    /founder ...
    /skeptical-investor ...
    /end-user ...
    /technical-cofounder ...     ← the new leg
    /founder-revise ...
    ```

    **Compare the new `pitch-v2.md` against the original Exercise 1 `pitch-v2.md`.** The new one should explicitly address technical feasibility — that wasn't there before.

13. **Spot a real-world "pipeline-shaped" job in your life.** Pick one concrete situation:
    - A major decision that touches multiple stakeholders
    - A proposal that has to clear multiple reviewers
    - A piece of content that goes through draft → edit → publish

    **Sketch in 3–5 lines:** what would `project-context.md` contain? What 3–4 role-skills would make up the pipeline? In what order?

    **You don't have to build it.** The point is to confirm the "relay eye" is now on your face when you look at real work.

14. **Apply the "should this be a pipeline?" test** to one repetitive task from your current life. Ask: (1) Does it need multiple perspectives or roles? (2) Are the hand-offs in a stable order? **Write down your honest answers** and what they imply.

**Estimated time:** 90–150 minutes (20 min reading, 15 min reading all four `SKILL.md` files, 25–30 min running the LunchPilot pipeline + reading every artifact, 15 min on the counter-experiment, 30–40 min on your own idea, 25–30 min building `/technical-cofounder` + rewiring neighbors, 10 min on the real-world sketch).

## Checklist

- [ ] **Read the tutorial fully** — including the Mentor's Note.
- [ ] **Read the pre-filled `project-context.md`** and can describe in one sentence what the LunchPilot idea is and what the founder wants pressure-tested.
- [ ] **Read all four `SKILL.md` files** and can point to the `Pipeline position` block + the `Downstream skills` block in any of them.
- [ ] **Ran the full pipeline on LunchPilot** — `/founder` → `/skeptical-investor` → `/end-user` → `/founder-revise`.
- [ ] **Confirmed at each leg** that the AI proactively suggested the next leg in its closing message.
- [ ] **Opened every artifact file** — `pitch-v1.md`, `investor-critique.md`, `user-reaction.md`, `pitch-v2.md` — and read all four.
- [ ] **Verified `investor-critique.md` actually engages with specific lines from `pitch-v1.md`** — not just generic skepticism.
- [ ] **Verified `user-reaction.md` is in first person as a specific persona** — not "users would think...".
- [ ] **Diffed `pitch-v1.md` vs `pitch-v2.md`** and identified at least one section that was sharpened, one that was conceded, and (optionally) one that was pushed back on.
- [ ] **Ran the counter-experiment** — single-prompt, all four perspectives in one shot — and identified at least one specific quality gap vs. the pipeline output.
- [ ] **Wrote a `project-context.md` for an idea of your own** and ran the full pipeline on it.
- [ ] **Wrote down one specific concern** the pipeline surfaced about your own idea that you'd been avoiding.
- [ ] **Built `/technical-cofounder`** as a new `SKILL.md` (~50–80 lines, modeled on `/skeptical-investor`).
- [ ] **Edited `/end-user/SKILL.md`** to point downstream at `/technical-cofounder`.
- [ ] **Edited `/founder-revise/SKILL.md`** to read `tech-critique.md` and absorb technical feedback in v2.
- [ ] **Ran the extended pipeline** and confirmed the new v2 explicitly addresses technical feasibility.
- [ ] **Sketched a real-world pipeline-shaped job** from your life — `project-context.md` outline + 3–4 role-skills + order.
- [ ] **Can articulate in one sentence, without notes, the difference between lesson 05's 1+N and lesson 06's pipeline** — and when to use which.

## Submission & Verification

When you're done, run `/teach-check` to verify your work against the checklist. Say "ship it" when complete to generate `RESULT.md`, then share the `RESULT.md` GitHub link with your instructor.

## Grading Rubric

> **For instructors and `/teach-check` assistant** — Students may skip this section.

- **Read all four `SKILL.md` files:** student should be able to point to specific structural elements — the `Pipeline position` block, the `Downstream skills` block, the `Hard rules` (especially the ones that prevent role-overlap, e.g., "don't rewrite the pitch" on the investor and "don't read the investor critique" on the end-user). Reject vague "I read them" answers.
- **Ran the pipeline on the LunchPilot example:** all four artifact files should exist in the example folder: `pitch-v1.md`, `investor-critique.md`, `user-reaction.md`, `pitch-v2.md`. **Quickly skim each one** — they should sound like genuinely different voices, not minor rewordings of each other.
- **Hand-off verification:** student should be able to confirm that each skill's closing message actually suggested the next skill (this is the user-visible evidence that "soft invocation" worked).
- **Independence verification:** student should be able to confirm `user-reaction.md` was written without the AI having seen `investor-critique.md`. (Look at the timing of the runs, or check that `/end-user`'s SKILL.md still has the hard rule and the user-reaction artifact doesn't reference VC-specific concerns like "moat" or "CAC.")
- **Did the counter-experiment:** verify the student saved the monolithic four-perspectives-in-one-prompt response somewhere. **Look for a specific, concrete quality-gap callout** — examples of acceptable answers: "the VC voice in the single response never asked about CAC, but `investor-critique.md` opened with it," or "the technical perspective got only 3 sentences in the monolithic version vs. a full critique file from the pipeline." Reject vague "the pipeline was better" answers.
- **Pressure-tested a real personal idea:** verify the student created their own `project-context.md` and ran the full pipeline. **The student should be able to name one specific question that surfaced which they'd been avoiding** — this is the "tool, not tutorial" moment, and the evidence is the specificity of what they admit.
- **Built `/technical-cofounder`:** verify `.claude/skills/technical-cofounder/SKILL.md` exists. The file should include: (a) frontmatter with `name` and a meaningful `description` that names the upstream dependency, (b) a clear persona description, (c) a `Pipeline position` block, (d) Step 1–3 instructions, (e) at least one hard rule, (f) a `Downstream skills` block suggesting `/founder-revise`. **Length should be ~50–100 lines** — if it's 200+, the student probably duplicated content that should have lived in the persona section.
- **Rewired the two neighbors:** verify `.claude/skills/end-user/SKILL.md` now points downstream at `/technical-cofounder`, and `.claude/skills/founder-revise/SKILL.md` now reads `tech-critique.md` and incorporates technical feedback. **A `git diff` is the quickest check.**
- **Ran the extended pipeline:** the new `pitch-v2.md` should contain explicit discussion of technical feasibility (cold-start data, MVP scope, model practicality, etc.) that was absent from the original Exercise 1 `pitch-v2.md`.
- **Real-world pipeline sketch:** student should describe a concrete pipeline-shaped task from their own life — `project-context.md` outline + 3–4 role-skills + a stable order. **The split should follow the "multiple perspectives + explicit hand-offs" principle** — if the student proposes a "pipeline" for a single-shot task (translate text, summarize an article), gently correct them.
- **"Should this be a pipeline?" test applied to a real task:** student gives an honest assessment for something in their life — either "yes, multiple perspectives in stable order, build the pipeline" or "no, single skill handles it, don't over-engineer."
- **Can articulate the 05-vs-06 boundary in one sentence:** verify the student can explain — without notes — that 1+N is vertical (shared rules, variations don't talk to each other) and the pipeline is horizontal (peer-level skills with explicit hand-offs), and that the two patterns solve different problems and often combine.
