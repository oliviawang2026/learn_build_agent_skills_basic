# Build the AI Sandwich — and Internalize Two Bigger Ideas

## Objective

The point of this lesson isn't to learn Python scripting. It's to install three reflexes:

**(1)** When a new requirement shows up, you ask **"which part of this is deterministic (writable as a clean rule) and which part is fuzzy?"** — and put the deterministic part in a script.
**(2)** When you face "many similar inputs," your default is **"AI reads 2 samples to learn the pattern, the script processes all N"** — not "AI processes every single one."
**(3)** You've felt firsthand that AI drifts on deterministic work, so you instinctively keep precision-required tasks out of AI's hands.

This ticket walks you through running [/watchlog-insights](.claude/skills/watchlog-insights) on bundled sample data, then doing a counter-demo, then internalizing the two broader ideas.

Read the tutorial: [04 - Skill + Script](https://github.com/easyscale-academy/learn_build_agent_skills_basic-project/tree/04-Skill-Plus-Python-Script/)

## Actionable Items

1. **Read `README.md` (or `README-cn.md`) end-to-end.** Pay extra attention to:
   - Key Concept 1 — the real dividing line is **deterministic vs. fuzzy**, not "math vs. words." Arithmetic is just the most visible example.
   - Key Concept 4 — the **two** killer effects: source code doesn't enter context, **AND** AI-reads-2-samples → script-runs-on-thousands (the scale leverage pattern).
   - Key Concept 5 — the framework for "what should be a script vs. what shouldn't," plus the two-question test.

2. **Browse the sample notes.** Open a few files in [examples/04-Skill-Plus-Python-Script/watchlog](examples/04-Skill-Plus-Python-Script/watchlog) — pick ones that look different (e.g., a one-liner, a long prose review, a multi-movie weekly recap, a DNF). **Notice how varied the formats are.** That variation is exactly what regex can't handle and what AI can.

3. **Open [.claude/skills/watchlog-insights/SKILL.md](.claude/skills/watchlog-insights/SKILL.md) and skim it.** Spot four things:
   - The Phase 1 / Phase 2 / Phase 3 labels (the sandwich is named explicitly).
   - The extraction schema (the "contract" between AI and script).
   - The `Never compute aggregates yourself` line (the rule that keeps AI from doing the script's job).
   - The `Match the user's language` rule (so a Chinese watchlog produces a Chinese report).

4. **Open [.claude/skills/watchlog-insights/scripts/analyze.py](.claude/skills/watchlog-insights/scripts/analyze.py) and skim it.** You don't need to read every line. Just notice: it's pure stdlib, it does one thing (read JSONL → emit JSON), and it has no side effects. **That shape is your template.**

5. **Run the skill on the bundled data:**

   ```
   /watchlog-insights examples/04-Skill-Plus-Python-Script/watchlog
   ```

6. **Sanity-check Phase 1's extraction.** When the skill pauses after extraction, **don't just say "continue."** Ask Claude to read out the JSON it extracted from one or two specific files (e.g., `dnf-the-killer.md`, `march-mubi.md`) and verify the inferences make sense — DNF marked correctly, multi-movie file producing multiple records, etc.

7. **Watch Phase 2's script output.** When Claude prints the script's JSON, **read the structure** — `summary`, `by_month`, `by_genre`, `recurring_themes`, `underrated_seeds`. **Every number here is computed by Python, not by AI.**

8. **Read Phase 3's narrative report.** Notice how it cross-references genres, themes, and "who you watched with" to surface insights you couldn't get from the raw numbers alone.

9. **Run the counter-demo (the "AI drifts in deterministic-domain work" gut check).** Open a brand-new chat (clean context). Paste the contents of all 12 sample notes and ask Claude — **without using the script** — to: (a) extract `title` / `rating` (normalized 1–10) / `genres` / `themes`, (b) compute the average rating per genre sorted high to low, (c) list every theme that appears exactly once and is rated ≥ 8. **Save its answer.**

10. **Compare AI's answer to the script's answer.** Look for: dropped entries, miscounted records (especially for `march-mubi.md` which has 3 movies in 1 file), per-genre averages off by 0.1–0.3, missing or false-positive entries in the "rare-theme high-rating" list. **Write down one specific thing AI got wrong** — that's your evidence for the rest of your skill-building life. **Then mentally generalize**: the same kind of drift would happen if you'd asked AI to apply 50 archival rules, or call 6 APIs in sequence, or rename files by pattern. Arithmetic is just the easiest version to demonstrate.

11. **Do the "scale leverage" thought experiment.** Pick one task from your own work or life that has **"many similar inputs"** (examples: organizing N months of bank statements, summarizing M Slack threads, extracting fields from K invoices, classifying P pieces of customer feedback). Write down — in 3–5 lines — what an `AI reads 2-3 samples → AI writes a script → script processes all N` approach would look like for that task. **You don't need to actually build it.** The point is to make sure you can *see* the pattern when it shows up.

12. **Apply the "should this be a script?" two-question test to one real thing.** Pick a repetitive task from your work life. Ask: (1) Can I write the rule as `if X then exactly Y` without exceptions? (2) Will this run many times? **Write down your honest answers** and what they imply for that task.

13. **(Optional, encouraged)** Save the Phase 3 taste-profile report somewhere persistent (Obsidian, Notion, a desktop note). **Plan to come back in 4 weeks**, run the skill again, and compare reports.

**Estimated time:** 90–120 minutes (15 min reading, 10 min browsing sample data + skill code, 20–30 min running the skill, 20–30 min running and comparing the counter-demo, 15–20 min on the scale-leverage and decision-test exercises, 5 min saving the report).

## Checklist

- [ ] **Read the tutorial fully** — including the Mentor's Note.
- [ ] **Browsed 4–5 sample notes** in [examples/04-Skill-Plus-Python-Script/watchlog](examples/04-Skill-Plus-Python-Script/watchlog) and can point to one with a weird format.
- [ ] **Skimmed [.claude/skills/watchlog-insights/SKILL.md](.claude/skills/watchlog-insights/SKILL.md)** and can point to where the "Never compute aggregates yourself" rule lives.
- [ ] **Skimmed [.claude/skills/watchlog-insights/scripts/analyze.py](.claude/skills/watchlog-insights/scripts/analyze.py)** — at least the function signatures.
- [ ] **Ran `/watchlog-insights`** on the bundled sample data end-to-end (all 3 phases).
- [ ] **Sanity-checked at least one extraction** by asking Claude to read out the JSON for a specific file.
- [ ] **Inspected the script's JSON output** and can name two stats from it (e.g., "longest gap was X days," "drama avg rating was Y").
- [ ] **Read the Phase 3 taste-profile report** and noted at least one insight that was non-obvious before running the skill.
- [ ] **Ran the counter-demo in a fresh chat** — same data, AI doing the math without a script.
- [ ] **Compared the two answers** and identified at least one specific way AI miscounted, miscalculated, or missed something.
- [ ] **Generalized the drift** — can articulate in one sentence that "AI drift hits anything deterministic, not just arithmetic," and give one non-arithmetic example.
- [ ] **Did the scale-leverage thought experiment** — picked one "many similar inputs" task and sketched the AI-reads-2 → script-runs-on-N pattern for it (3–5 lines).
- [ ] **Applied the two-question test** to a real repetitive task from your life and wrote down your answers.
- [ ] **Can articulate, in one sentence and without notes, the dividing line between what should be AI and what should be a script** — and it isn't "math vs. words."
- [ ] **(Optional)** Saved the Phase 3 report somewhere persistent and set a calendar reminder to rerun in 4 weeks.
