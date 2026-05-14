# Build a Skill Family — and Internalize the "Lift the Base" Reflex

## Objective

The point of this lesson isn't to memorize the 1+N pattern. It's to install three reflexes:

**(1)** When you see a cluster of "sibling" skills (or sibling tasks), your first instinct becomes **"how much do they actually share — and can the shared part be lifted into a base?"** — instead of writing each one independently.
**(2)** When you write a rule, you flip it over and ask **"is this audience-agnostic, or does it only hold in one scenario?"** — and route it to base or N accordingly.
**(3)** You've felt firsthand the leverage of "change one line in the base, all N evolve together," so adding a new rule never costs you O(N) again.

This ticket walks you through running three variation skills on the same source, doing the "change-one-line-in-the-base" experiment, and then building your own fourth variation from scratch.

Read the tutorial: [05 - One Base + N Variations](https://github.com/easyscale-academy/learn_build_agent_skills_basic-project/tree/05-One-Base-Plus-N-Variations)

## Actionable Items

1. **Read `README.md` (or `README-cn.md`) end-to-end.** Pay extra attention to:
   - Key Concept 1 — why writing N independent skills leads to the "change-it-once vs. change-it-N-times" disaster (DRY).
   - Key Concept 4 — how "inheritance" is implemented through `SKILL.md` cross-references, and why the line **"Overrides win where they conflict"** is non-negotiable.
   - Key Concept 5 — the real leverage moment: change the base by one line and watch all N variations follow.
   - Key Concept 6 — the inverse wisdom: when **not** to extract a base, and why pre-abstraction is a trap.

2. **Skim the source doc.** Open [examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md). **Notice it has no audience** — it's technically accurate, neutrally worded, and doesn't lean toward anyone. That's the raw material the three variations will reshape.

3. **Read all four `SKILL.md` files** and feel the structural contrast:
   - [.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md) — the base (~110 lines, thick, full of universal craft)
   - [.claude/skills/explain-this-for-executive/SKILL.md](.claude/skills/explain-this-for-executive/SKILL.md) — N1 (~70 lines, thin, only "where I differ from the base")
   - [.claude/skills/explain-this-for-engineer/SKILL.md](.claude/skills/explain-this-for-engineer/SKILL.md) — N2 (~75 lines)
   - [.claude/skills/explain-this-for-customer/SKILL.md](.claude/skills/explain-this-for-customer/SKILL.md) — N3 (~75 lines)

   Spot four things in each N:
   - The `Step 1 — Load the base playbook` block — the "soft inheritance" wire.
   - The line `Overrides win where they conflict` — the priority rule.
   - The `Three questions` section — what makes this audience unique.
   - The `Output shape` skeleton — the audience-specific final form.

4. **Run all three variation skills on the same source — back to back.** This is the visceral moment of "same DNA, different faces."

   ```
   /explain-this-for-executive Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   /explain-this-for-engineer  Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   /explain-this-for-customer  Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

5. **Lay the three outputs side by side.** Paste into one document, or into three markdown files. Compare:
   - **Opening:** is N1's first line a decision/conclusion? Is N2's an "it's like X but with Y"? Is N3's a benefit (not a definition)?
   - **Mechanism:** absent in N1, central in N2, absent in N3?
   - **Length:** N1 fits one screen; N2 as long as needed; N3 scannable?
   - **Vocabulary:** "LLM" / "tool" appear in N2 but rarely in N3?
   - **Closing:** N1 ends with "please decide X"; N2 ends with failure modes + deeper links; N3 ends with one clear next step?

   **Note at least one specific difference per pair.**

6. **Do the "change one line in the base" experiment.** Open [.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md) and **add a new rule** under "Hard rules":

   ```
   - **No more than one rhetorical question per explanation.**
     If you find yourself asking "But why...?" or "What if...?" more than once,
     turn the second one into a direct statement.
   ```

7. **Rerun all three variations on the same source.** Compare the new outputs to the old ones. **Verify the new rule is obeyed across all three** — without you touching any N file. **Write down what you saw** in one sentence: "I changed one line in the base and N1/N2/N3 all started…"

8. **Imagine the alternative.** Spend 60 seconds asking yourself: if you had written three independent skills instead, how would you have added this new rule? Three file edits, possibly missing one, phrasing drift over time. **Write down what you'd lose.**

9. **Build your own fourth variation (the lesson's takeaway exercise).** Pick an audience that isn't already covered:
   - `explain-this-for-investor` — VCs / angels; market size, moats, exit
   - `explain-this-for-journalist` — tech reporters; quotable lines, social angle
   - `explain-this-for-kid` — 10–12 years old; "is this fun?"
   - `explain-this-for-teacher` — middle / high school; "how do I teach this?"
   - `explain-this-for-grandma` — your mom or grandma; "is this going to scam me?"
   - Or invent your own.

   Create the directory:

   ```bash
   mkdir -p .claude/skills/explain-this-for-<your-audience>
   ```

   Copy the skeleton from [.claude/skills/explain-this-for-customer/SKILL.md](.claude/skills/explain-this-for-customer/SKILL.md) and **only write four things:** the frontmatter, the Step-1 base-load block, the "three questions," the override list, the output shape, and 3–5 hard rules. Aim for **50–80 lines.**

10. **Run your new variation:**

    ```
    /explain-this-for-<your-audience> Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
    ```

    **Inspect the output:** does it look genuinely different from the existing three? Does it still obey the base's craft (no opening definition, examples used, clean takeaway)? Are the audience-specific trade-offs really showing up?

11. **Spot a real-world "sibling-task cluster" in your own work.** Pick something concrete:
    - Writing the same news as a CEO brief / customer one-pager / team announcement
    - A welcome note / a farewell note / a thank-you note
    - A quarterly review for your team / your boss / yourself
    - Or something equivalent from your own life

    **Sketch what the base would contain** (3–5 universal rules) and **what each N would add** (2–3 overrides per variation). **You don't need to build it** — the point is to confirm the "1+N glasses" are now on your face when you look at real work.

12. **Apply the "should I lift a base?" one-liner to a real situation.** Find one cluster of similar prompts you've been writing repeatedly. Ask: (1) is N ≥ 2? (2) is shared ground ≥ 50%? Write down your honest answers, and what they imply.

**Estimated time:** 90–120 minutes (20 min reading, 15 min skimming the four SKILL.md files, 20 min running the three variations + comparing, 15 min on the base-change experiment, 25–30 min building your own fourth variation, 10 min on the real-world sketches).

## Checklist

- [ ] **Read the tutorial fully** — including the Mentor's Note.
- [ ] **Skimmed the source doc** at [examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md) and noticed it has no audience.
- [ ] **Read all four `SKILL.md` files** and can point to the `Step 1 — Load the base playbook` block + the `Overrides win where they conflict` line in any N.
- [ ] **Ran all three variation skills** on the same source.
- [ ] **Laid the three outputs side by side** and identified at least one concrete difference for each pair (N1 vs N2, N2 vs N3, N1 vs N3).
- [ ] **Added the "No more than one rhetorical question" rule** to the base.
- [ ] **Reran all three variations** and verified the new rule is obeyed in every one — without touching any N file.
- [ ] **Wrote down in one sentence** what you saw when the base change propagated. ("I changed one line and N1/N2/N3 all…")
- [ ] **Built your own fourth variation** (`/explain-this-for-<audience>`) in ~50–80 lines.
- [ ] **Ran your new variation** on the source doc and confirmed it produces an audience-appropriate output that still obeys the base.
- [ ] **Identified a real "sibling-task cluster"** from your own work and sketched the base + N overrides for it (3–5 base rules, 2–3 overrides per N).
- [ ] **Applied the "N≥2 and shared ground ≥ 50%" test** to one cluster of prompts you actually have, and wrote down your answers.
- [ ] **Can articulate in one sentence, without notes, why "change-once vs. change-N-times" is the real reason 1+N matters** — and why pre-abstracting before the second variation arrives is a trap.

## Submission & Verification

When you're done, run `/teach-check` to verify your work against the checklist. Say "ship it" when complete to generate `RESULT.md`, then share the `RESULT.md` GitHub link with your instructor.

## Grading Rubric

> **For instructors and `/teach-check` assistant** — Students may skip this section.

- **Read the source doc and identified its audience-neutrality:** verify the student can articulate that `what-is-an-ai-agent.md` is deliberately written without a target audience — it's the raw material, not the product.
- **Read all four `SKILL.md` files:** student should be able to point to specific structural elements — the `Step 1 — Load the base playbook` block, the `Overrides win where they conflict` line, the "three questions" pattern. **Look for evidence of structural comparison**, not just "I read them."
- **Ran the three variations on the source:** the three outputs should exist (in chat history, files, or pasted side-by-side). Verify the outputs **actually differ** in structure / opening / vocabulary / closing — not just "rephrased the same thing."
- **Identified concrete differences across variations:** student should name at least one specific contrast per pair. Acceptable answers include: "N1 opens with a decision while N2 opens with an interface analogy," "N1 has no mechanism while N2's mechanism section is dominant," "N3 avoids 'LLM' while N2 uses it freely." Reject vague answers like "they're written differently."
- **Did the "change one line in the base" experiment:** verify the edit was actually made to `explain-this/SKILL.md` (git diff or file content), and that the student reran all three variations and confirmed the new rule propagated. **The "aha" moment is non-negotiable here** — the student should be able to articulate that they did not touch any N file.
- **Built a fourth variation:** verify `.claude/skills/explain-this-for-<something>/SKILL.md` exists. The file should contain (a) frontmatter with a meaningful description, (b) the Step 1 base-load block, (c) the three-questions section, (d) overrides, (e) an output shape, (f) hard rules. **Length should be 50–80 lines, not 200+** — if it's that long, the student likely re-wrote base material instead of inheriting.
- **Ran the fourth variation and inspected the output:** the output should be audience-appropriate AND still obey the base's universal craft (no opening hard definition, examples present, one-line takeaway). If the output is just a rephrased version of an existing N, the override layer didn't do its job.
- **Real-world cluster identification:** student should describe one concrete sibling-task cluster from their own work (writing emails, summaries, announcements, etc.) and sketch a plausible base + N split. **The split must follow the audience-agnostic vs. audience-specific principle** — generic style rules go in the base; per-audience tweaks go in N.
- **Applied the "N≥2 and shared ground ≥ 50%" test:** student should give an honest assessment for a real cluster and the resulting implication. A correct answer might be "yes I have 3 versions and they share ~70%, so I should lift a base" or "I only have one variation right now, so I shouldn't pre-abstract."
- **Can articulate the core insight in one sentence:** verify the student can explain — without notes — why 1+N's real value isn't reuse but **single-point-of-control for rule evolution**, and why pre-abstracting before N=2 is over-engineering.
