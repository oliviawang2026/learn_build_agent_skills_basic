# Syllabus

Learn to build Agent Skills — portable, composable AI experts that Claude (and other AI platforms) load on demand. Across this course, you'll move from "asking AI to do the work" to "building the expert who does the work for you," progressing through real-world scenarios. By the end, you'll think in agents rather than prompts, and own a personal library of reusable skills.

## 01-What-Is-Agent-Skill

Establish the core mindset: don't ask AI to do a task — build an expert who does it. Walks through what an Agent Skill is (a `SKILL.md` directory loaded on demand), why skills beat raw prompts (open standard, natural-language workflow, composability, on-demand loading), and why writing a `description` Claude invokes correctly is the hardest part. Practiced via a fixed 20-question quiz hosted by a purpose-built quiz skill.

## 02-Your-First-Skill

Build your first real skill. The simplest skill is just a named, filed-away prompt — and instead of hand-writing `SKILL.md`, you use the "mother skill" `/write-agent-skill` to generate a `/summarize` skill that accepts pasted text, file paths, or URLs. Then build a second skill for one prompt you actually retype every week. The reflex installed: skill-ify any prompt you've repeated three times.

## 03-Skill-As-A-Workflow

Move from single-prompt skills to multi-step workflows. A workflow skill encodes an expert's process as Step 0 (collect inputs) + Step 1..N (each producing a distinct, structured artifact) + explicit pauses for user feedback between steps. Run `/plan-a-learning-plan` on something you actually want to learn and produce three real artifacts — landscape map, curated resources, weekly plan. Train the eye for spotting workflow-shaped tasks in your own life.

## 04-Skill-Plus-Python-Script

Pair a skill with a Python script. The "AI sandwich" pattern: AI extracts structure from messy input → script aggregates deterministically → AI interprets the numbers as a narrative. Run `/watchlog-insights` on a dozen inconsistently-formatted watch-log notes, then run a counter-demo where AI tries the same math without the script — and watch it drift. The rule installed: "right" → script, "understood" → AI.

## 05-One-Base-Plus-N-Variations

Build a skill family instead of a lone skill. Lift universal craft into one base `SKILL.md`; N variation skills load it via a `Read` directive and add only their overrides. Run `/explain-this-for-executive|engineer|customer` on the same source — same DNA, three faces. Change one rule in the base, watch all variations evolve together. Then build your own fourth variation in 50 lines. Reflex installed: "do these siblings share a base?"

## 06-Skills-That-Call-Each-Other

Build a pipeline of peer skills that hand off to each other. Four role-skills (`/founder` → `/skeptical-investor` → `/end-user` → `/founder-revise`) share one `project-context.md` and pass artifacts as batons. Each `SKILL.md` declares its upstream/downstream and tells the user what to run next — "soft invocation," no function calls. Pressure-test the bundled LunchPilot idea, then your own, then slot in a new `/technical-cofounder` role. Reflex installed: "does this need multiple perspectives in order?"

## 07-Recap-And-Take-It-Home

Closing lesson — no new patterns, no exercises. Compress lessons 02–06 into a 2×2 map (single vs. multi-skill × static vs. multi-step) and install two eyes: spotting skill candidates (with **your unique norms / habits / lessons-learned** as the highest-value class — your moat) and picking the right form via a decision tree. The course's highest-order reflex locks in: define the problem and the expert who solves it in the same breath.
