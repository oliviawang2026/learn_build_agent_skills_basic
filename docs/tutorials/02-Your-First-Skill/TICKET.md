# Build Your First Skill — and Build It With a Skill

## Objective

The point of this lesson isn't to memorize `SKILL.md` syntax. It's to install one reflex: **the next time you spot a prompt you keep retyping, your first move is to skill-ify it — and to do that with [/write-agent-skill](.claude/skills/write-agent-skill), not by hand**. This ticket walks you through using the mother skill to build a real, daily-useful `/summarize` skill, then doing the same for a real pain point in your own workflow.

Read the tutorial: [02 - Your First Skill](https://github.com/easyscale-academy/learn_build_agent_skills_basic-project/tree/02-Your-First-Skill/)

## Actionable Items

1. **Read `README.md` (or `README-cn.md`) end-to-end.** Don't skim. Pay extra attention to:
   - Key Concept 1 — the simplest skill is a named, filed-away prompt.
   - Key Concept 2 — the mother skill, `/write-agent-skill`, and how it consults its own bundled official docs.
   - Key Concept 4 — why writing a tight `description` is product design, not documentation.
   - Key Concept 5 — the recursion ladder (Level 0 → 1 → 2 → 3).

2. **Open the existing reference skill** at [.claude/skills/summarize/SKILL.md](.claude/skills/summarize/SKILL.md) and skim it for one minute. Notice the shape — that's what you're about to rebuild.

3. **Write a one- or two-sentence brief** for the `/summarize` skill before invoking anything. Something like: *"A skill called `summarize` that accepts three input types — pasted text, a local file path, or a URL — and returns a short, faithful summary."*

4. **Use the mother skill to build `/summarize`:**

   ```
   /write-agent-skill
   ```

   Hand it your brief. Let it read its references and generate the skill for you. **Don't write `SKILL.md` by hand** — even if you think you know how.

5. **Audit the generated `description` field** before accepting it. Ask:
   - Does it cover all three input types?
   - Does it give Claude enough conversational hooks to auto-invoke the skill?
   - If you read it to someone who's never seen the skill, would they know when to reach for it?

   If anything is off, tell `/write-agent-skill` to revise — iterate until it's right.

6. **Use your `/summarize` for real.** Pick something authentic — a long blog post you've been meaning to read, a 20-page PDF, a Substack article — and run:

   ```
   /summarize <your content / file path / URL>
   ```

   Verify it works for at least two of the three input types (e.g., pasted text and a URL).

7. **Now do it for *you*.** Spend two minutes identifying the highest-frequency prompt you've actually retyped in the past week. Examples: cleaning up voice memos, drafting Slack replies in your boss's tone, pulling action items out of meeting notes. **Pick one.**

8. **Build that skill with `/write-agent-skill`.** Same workflow as step 4. Then **use it the same day** — that's the rule. Don't shelve it.

9. **Take inventory.** List your `.claude/skills/<your-new-skill>/SKILL.md` files. You should have at minimum: `/summarize` and one custom skill of your own. Confirm both are discoverable in Claude Code.

**Estimated time:** 60–90 minutes (20 min reading, 20 min for `/summarize`, 20–40 min for your custom skill, 10 min auditing and testing).

## Checklist

- [ ] **Read the tutorial fully** — including the Mentor's Note, not just the bullets.
- [ ] **Wrote a one-sentence brief** for `/summarize` *before* invoking the mother skill.
- [ ] **Used `/write-agent-skill`** to generate `/summarize` — did **not** write `SKILL.md` by hand.
- [ ] **Audited the generated `description`** and confirmed it covers all three input types and reads cleanly to a fresh reader.
- [ ] **Ran `/summarize` on real content** — at least two of: pasted text, a local file, a URL — and got a useful result.
- [ ] **Identified one high-frequency prompt** from your own work or life that's worth skill-ifying.
- [ ] **Built that custom skill** with `/write-agent-skill` (not by hand).
- [ ] **Used the custom skill at least once today** — not "I'll try it later," today.
- [ ] **Two new skills are sitting in `.claude/skills/`** (or `~/.claude/skills/`) — `/summarize` plus your custom one — and both are invocable in Claude Code.
- [ ] **Can articulate, in one sentence, why you'd never write a `SKILL.md` by hand again** — without checking notes.
