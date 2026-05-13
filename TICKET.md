# Run the AI Sandwich — and Watch AI's Math Drift

## Objective

The point of this lesson isn't to learn how to write Python scripts. It's to install two reflexes: **(1) when a new requirement shows up, you stop asking "can AI do this?" and start asking "which part is AI's and which part is the script's?"; and (2) you have first-hand, viscerally-felt evidence that AI math drifts on tasks like aggregation — so you instinctively keep arithmetic out of the AI layer.** This ticket walks you through running [/watchlog-insights](.claude/skills/watchlog-insights) on the bundled sample data, then doing a counter-demo where you ask AI to do the same math without the script.

Read the tutorial: [04 - Skill + Script](https://github.com/easyscale-academy/learn_build_agent_skills_basic-project/tree/04-Skill-Plus-Python-Script/)

## Actionable Items

1. **Read `README.md` (or `README-cn.md`) end-to-end.** Pay extra attention to:
   - Key Concept 1 — what AI fails at vs. what scripts fail at.
   - Key Concept 2 — the AI sandwich (fuzzy → structured → fuzzy).
   - Key Concept 4 — why scripts not entering context is an advantage, not a limitation.
   - Key Concept 5 — the rule of thumb: "right" → script, "understood" → AI.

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

8. **Read Phase 3's narrative report.** Notice how it crosses-references genres, themes, and "who you watched with" to surface insights you couldn't get from the raw numbers alone.

9. **Now run the counter-demo.** **Open a brand-new chat** (clean context). Paste the contents of all 12 sample notes and ask Claude — **without using the script** — to: (a) extract `title` / `rating` (normalized 1–10) / `genres` / `themes`, (b) compute the average rating per genre sorted high to low, (c) list every theme that appears exactly once and is rated ≥ 8. **Save its answer.**

10. **Compare AI's answer to the script's answer.** Look for: dropped entries, miscounted records (especially for `march-mubi.md` which has 3 movies in 1 file), per-genre averages off by 0.1–0.3, missing or false-positive entries in the "rare-theme high-rating" list. **Write down one specific thing AI got wrong** — that's your evidence for the rest of your skill-building life.

11. **(Optional, encouraged)** Save the Phase 3 taste-profile report somewhere persistent (Obsidian, Notion, a desktop note). **Plan to come back in 4 weeks**, run the skill again, and compare reports.

**Estimated time:** 75–105 minutes (15 min reading, 10 min browsing sample data + skill code, 20–30 min running the skill, 20–30 min running and comparing the counter-demo, 5 min saving the report).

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
- [ ] **Can articulate, in one sentence and without notes, why arithmetic belongs in scripts and not in AI.**
- [ ] **(Optional)** Saved the Phase 3 report somewhere persistent and set a calendar reminder to rerun in 4 weeks.
