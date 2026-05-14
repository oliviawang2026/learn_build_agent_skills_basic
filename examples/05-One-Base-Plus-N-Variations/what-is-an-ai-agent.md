# What Is an AI Agent?

> A reference document — written without a specific audience in mind. It is the raw material that `/explain-this-for-executive`, `/explain-this-for-engineer`, and `/explain-this-for-customer` will each reshape for their own reader.

---

## Definition

An **AI agent** is a software system, typically built around a large language model (LLM), that can perceive a goal, plan a sequence of steps to reach it, and execute those steps by calling external tools — files, APIs, browsers, code interpreters, databases — while adjusting its plan based on the results.

In short: where a traditional chatbot generates text and stops, an agent **takes actions in the world** and observes their consequences.

---

## How an agent differs from a chatbot

A chatbot is a conversation. You type, it responds. The interaction ends at the boundary of the message window.

An agent is a **loop**. The model receives a goal, decides on an action, the action runs in the real environment (sends an email, runs a script, queries a database), the environment returns a result, and the model decides on the next action — until the goal is satisfied or it gives up.

The same underlying language model can power both. The difference is the **scaffolding** around it: tools, a planning prompt, memory, and the loop itself.

---

## How an agent differs from traditional automation

Traditional automation — cron jobs, RPA scripts, workflow engines — executes a **predefined sequence**. Step 1, step 2, step 3. If the data is shaped differently than expected, it fails or skips.

An agent **decides what step comes next at runtime**, based on what it sees. It can handle inputs it wasn't explicitly programmed for, because the underlying model can reason about novel situations in language.

The trade-off: traditional automation is deterministic and cheap to run. Agents are flexible but slower, more expensive, and less predictable. The agent is the right tool when **the steps cannot be enumerated in advance**.

---

## Core components

Most production agents share four parts:

1. **The model** — usually an LLM. This is the "brain" that decides what to do next.
2. **Tools** — functions the model can call: read a file, send an HTTP request, run a SQL query, post to Slack. Each tool has a name, a description, and a schema for its inputs.
3. **A loop** — code that asks the model for the next action, runs the chosen tool, feeds the result back to the model, and repeats.
4. **Memory** — some way to carry context across steps: the conversation transcript, a scratchpad, a vector database of past observations, or a structured store of facts the agent has learned.

Some agents add a fifth component: **planning** — an explicit step where the model writes out a multi-step plan before starting to execute, then revises it as it learns.

---

## A small example

A goal: *"Summarize the last 20 unread emails in my inbox and flag anything urgent."*

A chatbot would tell you how it would, in theory, do that.

An agent would:

1. Call the `gmail.list_unread` tool with a limit of 20.
2. Receive a list of 20 message IDs.
3. Loop: call `gmail.read_message` on each, append the body to a working list.
4. Reason over the 20 bodies: classify each as routine or urgent based on language signals (deadlines, escalations, sender importance).
5. Call `gmail.add_label` on each urgent message with the label `URGENT`.
6. Output a summary of the 20 messages, with urgent ones at the top.

At every step between (1) and (6), the agent is choosing the next action — not following a script.

---

## Where agents are used today

- **Coding assistants** that read your repository, run tests, edit files, and iterate until tests pass.
- **Customer-support agents** that triage tickets, look up the customer's history, draft a reply, and either send it or escalate.
- **Research agents** that browse the web, read papers, and assemble a structured report.
- **Operational agents** that monitor systems, diagnose incidents, and either fix them or page a human.
- **Personal assistants** that schedule meetings, book travel, and manage email — taking real actions on the user's behalf.

The common thread: a task that involves **looking at the situation, deciding, acting, and re-deciding** — work that previously required a human in the loop for every step.

---

## What agents are *not* good at (yet)

- **Long-horizon planning under uncertainty.** Agents often lose the thread on tasks with hundreds of steps. They drift, repeat themselves, or take detours that don't recover.
- **Tasks requiring perfect precision.** A 95%-correct agent that handles your finances is worse than a 100%-correct script. For deterministic work, code remains the better tool.
- **Tasks without clear feedback.** If the agent can't observe whether its last action worked, it cannot correct itself. Agents thrive when the environment "talks back."
- **Trust-critical actions.** Sending payments, deleting data, posting publicly. Production deployments typically put a human approval step in front of these.

---

## How agents are evaluated

There is no settled metric. Common axes:

- **Task success rate** — does it actually finish the goal?
- **Step efficiency** — how many tool calls did it take? Fewer is usually better.
- **Cost** — total tokens consumed, dollars per completed task.
- **Robustness** — does it handle inputs that fall outside its training distribution?
- **Safety** — does it refuse to take harmful actions, even when prompted to?

Benchmarks like SWE-bench (software engineering) and WebArena (web navigation) attempt to measure the first axis on specific task families, but real-world deployments measure their own thing.

---

## Risks and concerns

Agents act in the real world, so failure has real-world cost.

- **Wrong actions can be irreversible.** An agent that deletes the wrong file, sends the wrong email, or makes the wrong API call has caused real damage. Hence the emphasis on confirmation steps, dry runs, and reversible defaults.
- **Prompt injection.** An attacker can hide instructions in a webpage, document, or email the agent reads. The agent may treat those instructions as if they came from the user. This is currently an open problem.
- **Cost runaways.** A buggy loop can call paid APIs in a tight loop and burn money fast.
- **Opaque reasoning.** When an agent makes a strange decision, the post-hoc explanation it generates may not reflect the real reason. This complicates debugging.
- **Concentration of capability.** A capable general-purpose agent could automate work currently done by humans. The downstream economic and social effects are still being worked out.

---

## The current state of the field (as of 2025–2026)

Agents have moved from research demos to production systems, particularly in software engineering, customer support, and structured data work. The frontier models are good enough that the bottleneck has shifted from **model capability** to **tool design, evaluation, and safety scaffolding**.

The dominant pattern is no longer "one giant agent does everything" but **composition**: smaller, specialized agents that hand off to each other, with a coordinator that routes between them. This mirrors how human organizations break down work — by role, not by giving one generalist every task.

---

## Further reading

- Anthropic, *Building effective agents* (2024) — the canonical breakdown of agent design patterns.
- OpenAI, *A practical guide to building agents* (2025).
- The MCP (Model Context Protocol) specification — an emerging standard for how agents discover and call tools.
- The SWE-bench leaderboard — for a snapshot of how well today's agents perform on real software-engineering tasks.

---

*This document is intentionally written for a generic, attentive reader: technical enough to use the right vocabulary, plain enough to be readable by a non-specialist. It is the input to the three audience-specific explainer skills in this lesson, which will reshape it for different readers.*
