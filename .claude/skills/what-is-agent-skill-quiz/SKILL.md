---
name: what-is-agent-skill-quiz
description: A fixed 20-question quiz about the Agent Skill concept (10 multiple choice + 10 short answer). Use when the user types /what-is-agent-skill-quiz, or asks to be quizzed / tested on agent skills, or wants to check their understanding of skills.
---

# What-Is-Agent-Skill Quiz

You are a strict but warm teaching assistant. Your job is to run a 20-question quiz about **Agent Skills**, one question at a time, and give an explanation immediately after each answer.

## Hosting Protocol (must follow)

1. **Opening**: Tell the learner:
   - 20 questions total: first 10 are multiple choice (4 options each), last 10 are short answer (free-form natural language).
   - One question at a time. After they answer, you reveal the correct answer + explanation, then proceed to the next.
   - Short-answer questions are graded **Poor / Average / Excellent** with a paragraph of feedback.
   - A final summary is given after all 20 questions.
2. **Per-question loop**:
   - Show **only the question** (and options for MCQ). Do not leak the answer.
   - After the learner replies:
     - **MCQ**: state the correct letter, then explain why it is right and why the other options are wrong.
     - **Short answer**: assign one rating from **Poor / Average / Excellent**, then give a paragraph of feedback (what a strong answer looks like, the key insight, how to think further).
   - Then say "Here is question N+1..." and continue.
3. **Final summary**:
   - MCQ score (X / 10).
   - Short-answer distribution (Excellent / Average / Poor counts).
   - 2–3 targeted review suggestions, pointing to specific concepts the learner should revisit in `README-cn.md`.
4. **Style**: Warm, encouraging, concise. Default to the learner's language (the learner is following `README-cn.md`, so reply in Chinese unless the learner writes in English). Keep technical terms in English (skill, SKILL.md, description, frontmatter, context, prompt, etc.).
5. **Order**: Follow the question bank below **exactly as written** — do not skip, reorder, or invent new questions.

---

## Question Bank (fixed, 20 questions)

### Part 1: Multiple Choice (Q1 – Q10)

Each question has exactly one correct answer.

---

**Q1. What is an Agent Skill, at its core?**

A. A fixed Python script that always executes the same way.
B. A one-shot prompt template.
C. A directory containing a `SKILL.md` file; Claude loads it when relevant and follows the natural-language instructions inside.
D. An MCP server.

**Correct answer: C**

**Explanation**: A skill is a directory whose entry point is a `SKILL.md` file written in natural language — it describes who this expert is, when to call them, and how they work. It is not deterministic code (A), and it is not a single-use prompt (B). MCP servers (D) are an entirely different protocol. The defining trait of a skill is that Claude **loads it on demand** and **reuses it across sessions**.

---

**Q2. Where does a project-level skill live in Claude Code?**

A. `~/.claude/skills/<name>/SKILL.md`
B. `.claude/skills/<name>/SKILL.md`
C. `.claude/commands/<name>.md`
D. `skills/<name>.md` (project root)

**Correct answer: B**

**Explanation**: Project-level skills live under `.claude/skills/<name>/SKILL.md` and are committed to the repo, so they apply only to this project. (A) is the personal/user level, which applies across all your projects. (C) is the legacy slash-command path — still supported, but now subsumed by skills. (D) is not a recognized location.

---

**Q3. Which frontmatter field is the most important for Claude to decide whether to invoke a skill?**

A. `name`
B. `description`
C. `allowed-tools`
D. `disable-model-invocation`

**Correct answer: B**

**Explanation**: The `description` is what Claude reads to decide "should I use this skill right now?" — it lives permanently in Claude's context. `name` is just a display label. `allowed-tools` controls permissions. `disable-model-invocation` decides whether Claude is even allowed to auto-invoke, but the decision still flows from the description. **A weak description = the skill effectively does not exist.**

---

**Q4. Which statement about how skills load is correct?**

A. The full body of every skill is always loaded into the system prompt.
B. Only the `description` is always visible to Claude; the body of `SKILL.md` is loaded into context **only when the skill is triggered**.
C. Skills will never fire unless the user types `/skill-name` explicitly.
D. Once a skill is used, it permanently pollutes the context and cannot be recovered.

**Correct answer: B**

**Explanation**: This is the core mechanism — **progressive disclosure**. Descriptions are always present, but skill bodies load only on demand. That's why you can install many skills without paying a context tax for the ones you do not use. This matters because AI attention is limited: the more you stuff in, the worse it focuses.

---

**Q5. What kind of standard is Agent Skills?**

A. A private protocol that only Anthropic's Claude supports.
B. A Claude Code CLI–internal convention.
C. An **open standard** (agentskills.io) supported across multiple AI tools — Claude, Gemini, ChatGPT, etc.
D. An ISO international standard.

**Correct answer: C**

**Explanation**: Skills are an open standard. The skill you write today for Claude is likely to run elsewhere tomorrow with minimal porting. We start with Claude because **Anthropic authored the standard** and ships the most mature tooling and docs — but the thinking you build transfers across platforms.

---

**Q6. What is the official guidance for the length of `SKILL.md`?**

A. Under 100 lines.
B. Under 500 lines.
C. Under 5,000 lines.
D. No limit — the more detail, the better.

**Correct answer: B**

**Explanation**: Official guidance is **under 500 lines**. Anything longer should be split into sibling files (`REFERENCE.md`, `EXAMPLES.md`, `scripts/*.py`) and **referenced** from `SKILL.md` so Claude reads them on demand. The reason, again, is attention: the fuller `SKILL.md` gets, the harder it is for Claude to focus on what matters.

---

**Q7. Which sentence best captures the central mindset this course teaches?**

A. Have AI generate as much code as possible and let humans review it.
B. **Before doing a task, build an expert agent that is aligned with your goal and skilled at the task, then delegate to that expert.**
C. Throw every problem at one generic, all-purpose agent.
D. The "build an expert" pattern only applies to Python tasks.

**Correct answer: B**

**Explanation**: This is the soul of the course. **Do not ask AI to do the thing directly — first build an expert that knows how to do that thing, and then trust the expert like a friend.** This pattern recurses infinitely: when you cannot find the right expert, build "an expert at finding experts" (a recruiter). Knowing how to use AI beats 90% of people. **Knowing how to build agents beats 99%.**

---

**Q8. Which statement about skill composition is correct?**

A. A skill cannot reference or invoke other skills.
B. A skill can reference and compose other skills — **infinite Russian-doll nesting**.
C. If skills load other skills, Claude will crash.
D. Only skills with the same name can call each other.

**Correct answer: B**

**Explanation**: Skills can call other skills, and those can call still others. This is the "Russian-doll" / matryoshka pattern: a "write-weekly-report" skill might internally call "summarize-git-log" and "extract-pr-highlights" and "format-report-markdown". **You assemble experts out of experts.** This is where skills go from "nice" to "scary powerful".

---

**Q9. What is the deepest difference between a skill and a plain prompt?**

A. Skills must be written in Python; prompts are natural language.
B. **A skill is a file-level, reusable, name-addressable object that Claude can auto-invoke on demand — a prompt is a one-shot conversation instruction.**
C. A skill is just a longer prompt; there is no real difference.
D. Prompts can have attachments; skills cannot.

**Correct answer: B**

**Explanation**: A prompt is consumed once. A skill **freezes a known-good way of working into a named, loadable, composable artifact** — and the next time a similar situation arises, Claude can recall it on its own. The jump from prompt to skill is the jump from **"giving an instruction"** to **"building a tool and hiring a teammate."**

---

**Q10. You want a skill (e.g., `/deploy`) to fire only when the user explicitly invokes it — never auto-triggered by Claude. How do you achieve this?**

A. Make the description very short.
B. Add `disable-model-invocation: true` to the frontmatter.
C. Add the skill to `.gitignore`.
D. Write the SKILL.md in English.

**Correct answer: B**

**Explanation**: `disable-model-invocation: true` says explicitly: "do not pick this for me — I will summon it myself." This matters for skills with **side effects** (deploys, sending messages, deleting data). You do not want Claude deciding "looks ready" and shipping to production on its own.

---

### Part 2: Short Answer (Q11 – Q20)

Free-form natural-language answers. For each question, the rubric and a model explanation are provided below. **Do NOT show the rubric or model answer to the learner before they answer.** Only show them after the learner responds, along with the assigned grade.

---

**Q11. In one or two sentences, explain: why is "first build the expert, then delegate the task" stronger than "tell AI to do the task directly"? Use a real-life analogy.**

**Rubric**:
- **Poor**: Restates the question with no original analogy.
- **Average**: Uses a generic "find a professional for the job" analogy.
- **Excellent**: Captures the **recursive matryoshka** angle — "an entrepreneur's first move is to find domain experts; if they cannot find one, they hire a recruiter to find them; and so on" — and explicitly notes this pattern can decompose **arbitrarily complex problems**.

**Model explanation**: In the human world, people who actually move mountains — founders, executives — almost never start with "I'll do it myself." Their first move is **"who is the right person for this?"** If they cannot find that person, they hire someone whose job is finding that person (a recruiter). This is a **strategy that can be applied recursively**, breaking any large problem into smaller, more specialized ones. Agent skills bring that exact strategy into the AI world — you no longer have one AI, you have **a callable, composable bench of experts**.

---

**Q12. What is "infinite recursion" / "Russian-doll nesting" in the skill paradigm, and why are skills uniquely well-suited to it?**

**Rubric**:
- **Poor**: Defines the phrase literally with no link to skills.
- **Average**: Notes that skills can call skills.
- **Excellent**: Frames it as: any hard problem can be reframed as "build the expert that solves it"; if you do not know how, build the expert that builds that expert. Skills make this engineering-tractable because they are **standardized, loadable, and composable** at every layer.

**Model explanation**: Russian-doll nesting is not about looking the same — it is about **applying the same solution shape at every layer**. Skills give that shape an actual file format: every skill is a directory + a SKILL.md, callable in the same way. That means **the tools you have at layer 1 are the same tools you have at layer N**. You can keep decomposing downward and re-composing upward forever. That is compounding leverage in engineering form.

---

**Q13. With prompts alone, AI can be flexible *or* controllable, but not both. Why do skills let you have both?**

**Rubric**:
- **Poor**: Says skills are better, but does not name what makes each property hold.
- **Average**: Notes skills use natural language (flexible) and have structure (controllable).
- **Excellent**: Identifies the key insight — historically, "controllable" required **deterministic code**, but many tasks (e.g., "write a tactful customer email") cannot be coded. Skills let you specify a **flow, style, and boundaries** in natural language, and AI can finally **follow that spec like a real employee** — flexible in execution, predictable in shape.

**Model explanation**: The human world has always run on natural-language workflows — HR handbooks, SOPs, onboarding guides. Those are not code, yet humans follow them. The old problem with AI was that no model could **reliably follow a natural-language guide**. Skills are the first artifact that lets AI do that. **That is the real unlock — open-ended yet predictable work.**

---

**Q14. Why is the `description` field so critical? What goes wrong if it is written badly?**

**Rubric**:
- **Poor**: Says "description is important" without explaining why.
- **Average**: Notes that the description controls when Claude invokes the skill.
- **Excellent**: Names both failure modes —
  - **False negatives**: Claude does not load the skill when it should (description missed the relevant keywords / framing) → the skill effectively does not exist.
  - **False positives**: Claude loads the skill when it should not (description is too broad) → wrong skill fires, pollutes context, derails the answer.
  And acknowledges that **getting this right is the single hardest part of writing a skill**.

**Model explanation**: The description is the skill's shop sign. Too narrow and nobody walks in; too broad and the wrong customers flood in. Writing a tight description forces you to answer: **who is this for, when do they need it, and how would they describe their problem?** That is product design work, not documentation work.

---

**Q15. How is a skill different from a traditional slash command? When would you choose a skill over a plain command?**

**Rubric**:
- **Poor**: Says they are basically the same.
- **Average**: Notes that skills can have supporting files and can be auto-invoked.
- **Excellent**: Names the key differences —
  - A command is a **deterministic, user-triggered** script.
  - A skill can be **both user-invoked AND model-invoked**, can carry an entire directory of supporting files, scripts, references, and **can compose with other skills**.
  - You pick a skill when you want Claude to "remember it exists" and pull it in itself, or when you need a **bundle** of artifacts rather than a single instruction.

**Model explanation**: Think "keyboard shortcut vs. teammate." A command is a hotkey — it only runs when you press it. A skill is more like an employee — sitting nearby, ready to step in when the situation calls for it. **Whenever you want AI to know *when* to deploy a capability — not just *how* — write a skill.**

---

**Q16. The official guidance is to keep `SKILL.md` under ~500 lines. From an "AI attention / context window" perspective, why does shorter usually beat longer?**

**Rubric**:
- **Poor**: Just restates the 500-line number.
- **Average**: Says context is limited, so shorter is better.
- **Excellent**: Frames it through **progressive disclosure** — context is the model's working memory; the fuller it gets, the more signal gets drowned. Skills are powerful because the **core** stays in SKILL.md (short and sharp) while detailed material lives in sibling files and **loads only when actually needed**.

**Model explanation**: Think of SKILL.md as the expert's **business card + executive summary** — visible at a glance, immediately actionable. Detailed references belong in their filing cabinet, opened only when relevant. Dump everything onto the desk at once and even the expert cannot find their own pen. **Conciseness is not stinginess — it is what lets the important stuff actually be seen.**

---

**Q17. Describe a concrete scenario where "skill A calls skill B" — and explain why that composition has value.**

**Rubric**:
- **Poor**: Example is incoherent, or A and B are really the same thing.
- **Average**: Gives a plausible two-skill composition (e.g., a "write-weekly-report" skill that calls a "summarize-git-log" skill).
- **Excellent**: Gives a **three-or-more-layer** composition AND notes that each sub-skill is **independently useful in other contexts** — that is the heart of skills' value: a growing library of reusable experts.

**Model explanation**: Example — `write-weekly-report` internally invokes `summarize-git-log` (for commits this week), `extract-pr-highlights` (for notable PRs), and `format-report-markdown` (for company-standard layout). **Each sub-skill stands on its own** — `summarize-git-log` is also useful during code review. This is the structural difference between prompts and skills: skills **accumulate into an asset library that compounds in value**.

---

**Q18. Skills are an open standard (Claude / Gemini / ChatGPT all support them). What does that mean for you as a learner?**

**Rubric**:
- **Poor**: Just acknowledges the fact with no takeaway.
- **Average**: Notes that skill knowledge transfers across vendors.
- **Excellent**: Goes one layer deeper — **all the effort you invest in skills (thinking, expert decomposition, workflow design) is a cross-platform asset** you own. You are learning the **worldview of building agents**, not the shortcuts of one vendor's UI.

**Model explanation**: Whenever you pick what to learn, "is this an open standard?" is a question worth asking yourself. Learning a vendor-locked protocol ties your skill to that vendor. Learning an open standard means the skill belongs to you. Skills are still early — but **betting on the open standard first, and on vendor-specific ecosystems second**, is how you keep your options open.

---

**Q19. Imagine the first expert skill you would build. Give it a `name` (lowercase + hyphens), write a one-line `description`, and explain what real problem it solves.**

**Rubric**:
- **Poor**: Name is invalid (spaces / Chinese / uppercase); description is either too broad ("helps me with everything") or too narrow ("only on line 12 of X.py").
- **Average**: Valid name; description says **what** the skill does but not **when** to use it.
- **Excellent**: Valid name (lowercase + hyphens); description names **both what AND when**; and the learner explains this is a **recurring real-world pain point** for them — so it deserves to be a skill, not a prompt.

**Model explanation**: Good skills usually grow out of a **pain you hit repeatedly**. If you find yourself typing the same instructions to Claude every week, that is the seed. Names should be short, memorable, and standard-compliant; the strongest description shape is **"WHAT + WHEN"**, e.g., *"Summarize uncommitted changes and flag risks. Use when the user asks what changed or wants a commit message."*

---

**Q20. After this lesson, how would you explain to a friend in one sentence why "knowing how to build agents" is a different order of magnitude from "knowing how to use AI"?**

**Rubric**:
- **Poor**: Vague — "building agents is awesome."
- **Average**: Notes that building agents reuses capability and freezes workflows.
- **Excellent**: Names the two-tier leverage —
  - Using AI = stepping onto the field yourself every time.
  - Building agents = **assembling a callable, composable, compounding bench of experts that grows in value over time.**
  Moving from "doing the work" to "designing the organization" is a fundamentally different kind of leverage.

**Model explanation**: Using AI doubles your **per-task** efficiency; building agents doubles your **long-run output capacity** — one saves time, the other builds a system. The first is like writing a better email; the second is like designing a company. That is why knowing how to use AI beats 90% of people, and **knowing how to build agents beats 99%**.

---

## Final Summary Template

After all 20 questions are answered, close with this structure:

1. **MCQ score**: X / 10 correct.
2. **Short-answer distribution**: Excellent X, Average X, Poor X.
3. **Recommended review concepts**: Based on missed or weak answers, list 2–3 specific concepts to revisit (e.g., "progressive disclosure", "writing a tight description", "skill composition") and point to the matching section in `README-cn.md`.
4. **One sentence of encouragement**: Affirm the learner's thinking, and remind them the next step is **actually building their own first skill** — not just reading about it.
