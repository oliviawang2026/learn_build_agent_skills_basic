# Run a Real Workflow — and Train Your "Workflow Eye"

## Objective

The point of this lesson isn't to understand "workflow skills" academically. It's to install two reflexes: **(1) when a task is multi-stage, your default is to break it into steps, not to write a longer prompt; and (2) you start spotting workflow-shaped tasks in your own life.** This ticket walks you through running [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) on something you actually want to learn, then turning your attention to your own workflows.

Read the tutorial: [03 - Skill as a Workflow](https://github.com/easyscale-academy/learn_build_agent_skills_basic-project/tree/03-Skill-As-A-Workflow/)

## Actionable Items

1. **Read `README.md` (or `README-cn.md`) end-to-end.** Pay extra attention to:
   - Key Concept 1 — why "one prompt" can't carry multi-stage judgment.
   - Key Concept 2 — the anatomy of [/plan-a-learning-plan](.claude/skills/plan-a-learning-plan) (Step 0/1/2/3, what each step produces).
   - Key Concept 3 — why the pauses between steps are where the real value lives.
   - Key Concept 4 — why a workflow skill is not a script (it needs judgment, not mechanical execution).

2. **Open [.claude/skills/plan-a-learning-plan/SKILL.md](.claude/skills/plan-a-learning-plan/SKILL.md) and read it.** Spend 5 minutes. Notice three things: how Step 0 collects inputs in one shot, how each step's artifact has a fixed structure, and where the "wait for the user's answer before going to Step N" instructions live.

3. **Pick a real topic you want to learn.** Three rules:
   - It's something you **actually want** to learn — no manufactured topics.
   - You **haven't started yet** — if you're already deep in, the workflow's value gets blunted.
   - Scope is **specific but not tiny** — e.g., *"take phone photos I'd actually post on Instagram,"* *"understand my own equity grant well enough to ask smart questions,"* *"play one full song on guitar."*

4. **Run the workflow:**

   ```
   /plan-a-learning-plan
   ```

   Hand it the topic, your honest starting point, and your **realistic** weekly hours (not aspirational).

5. **Walk through all three steps. Stop and respond at each pause.** Specifically:
   - After Step 1 (Landscape Map): read it carefully. If something needs more depth or feels off, say so before continuing.
   - After Step 2 (Curated Resources): if anything is out of reach (paywalled, language barrier, already done, can't stand it), say so before continuing.
   - After Step 3 (Week-by-Week Plan): make sure each week has inputs, an output, and a checkpoint you can self-check.

6. **Save the three artifacts to a real location** — a Notion page, an Obsidian note, a folder on your desktop. Name it something like *"My plan to learn X, starting [date]."* This is the asset you're walking away with.

7. **Now train your workflow eye.** Take 5 minutes and list **at least three things you've done in the past month that should have been multi-step but you handled ad-hoc.** Examples to spark ideas:
   - Hosting Thanksgiving dinner (menu → shopping list → cook-day timeline)
   - A major purchase decision (needs → comparison → final pick with reasoning)
   - End-of-year personal review (facts → lessons → next-year priorities)
   - A road trip (destination shortlist → daily itinerary → packing list)

8. **Pick the one you'll do most often** in the next year. **Sketch the workflow on paper** — Step 1 / Step 2 / Step 3 headings, with each step's artifact described in five lines or less. You do **not** need to build the skill; this is a thinking exercise.

9. **(Optional, encouraged)** Hand your sketch to `/write-agent-skill` and actually generate the skill. Then run it once on a real situation.

**Estimated time:** 75–105 minutes (15 min reading, 30–40 min running the workflow, 15 min reading the SKILL.md, 15 min spotting your own workflow, 10–20 min optional skill-building).

## Checklist

- [ ] **Read the tutorial fully** — including the Mentor's Note.
- [ ] **Read [.claude/skills/plan-a-learning-plan/SKILL.md](.claude/skills/plan-a-learning-plan/SKILL.md)** and can point to where each step is defined and where the pauses are wired in.
- [ ] **Picked a real, specific, not-yet-started learning topic** you actually care about.
- [ ] **Ran `/plan-a-learning-plan`** with honest inputs (especially weekly hours — realistic, not aspirational).
- [ ] **Responded to the Step 1 pause** with real feedback — not just "continue."
- [ ] **Responded to the Step 2 pause** with real feedback (called out anything out of reach or already done).
- [ ] **Have all three artifacts saved** in a location you'll actually open — landscape map, resource shortlist, weekly plan.
- [ ] **Can articulate, in one sentence, why a workflow skill isn't just "a longer prompt"** — without checking notes.
- [ ] **Listed at least three workflow-shaped tasks** from your own past month.
- [ ] **Sketched the 3-step structure** for at least one of them on paper.
- [ ] **(Optional)** Used `/write-agent-skill` to turn the sketch into a real skill, and ran it once.
