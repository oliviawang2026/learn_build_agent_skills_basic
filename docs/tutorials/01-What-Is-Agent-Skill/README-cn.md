# 01 - 什么是 Agent Skill：从"用 AI 做事"到"造一个 expert 替你做事"

> 这一课不教你怎么用 AI——它教你**改变做事的入口**：先造一个跟你目标一致的领域专家，再把活托付给他。

---

## Overview

恭喜你走到这一步。

绝大多数人对 AI 的用法，止步于"输入问题、复制回答"。这一课要做的，是把你从这个层次**抬上去一个量级**。

我们要讲一个朴素却被严重低估的范式——

> **做一件事之前，先不要让 AI 直接去做这件事，而是先造一个"擅长做这件事、并且和你目标一致"的领域专家，再把这件事像托付给一个朋友那样托付给他。**

听起来好像只是绕了一步？不。这是一切复杂能力得以**无限扩展**的入口。

Anthropic 给这种"专家"起了个名字：**Agent Skill**（简称 skill）。它是一个开放标准（agentskills.io），Claude、Gemini、ChatGPT 都在跟进。我们选择从 Claude 学起，因为这个标准是 Anthropic 起草和推动的，工具链最成熟，文档最齐全；**学的是范式，迁移到别的平台只是搬家**。

---

## Learning Objectives

**为什么你要学这件事？**

会用 AI 的人多了。但**会"造 agent"的人**是另一个量级——他们不是把 AI 当工具用，而是在用 AI **搭建一支可以被反复召唤、互相组合、随时间复利增长的"专家天团"**。

打个不那么委婉的比方：

- 会用 AI = 你的单次效率翻倍 → **能打败 90% 的人**。
- 会造 agent = 你的长期产出能力翻倍 → **能打败 99% 的人**。

这一课是这条路的起点。学完之后，你会：

1. **理解"先造专家、再做事"的思维范式**——并能用日常生活的语言把它讲给一个不懂 AI 的朋友听。
2. **能讲清楚 Agent Skill 是什么**：一个 `SKILL.md` 文件、一段 frontmatter、一个目录——为什么这种结构同时具备"灵活"和"可控"。
3. **理解 skill 为什么强的四个支柱**：开放标准、自然语言可控流程、可互相组合（无限套娃）、按需加载。
4. **能识别一个 skill 该不该被触发**——并明白这背后最难的部分是 `description` 怎么写。
5. **走完一场 20 题的 quiz**，把上面所有概念过一遍并得到针对性反馈。

---

## Prerequisites

- 一个能跑 Claude Code 的环境（已经在用本仓库的环境就 OK）。
- 不需要写代码——这一课全是**阅读 + 思考 + 一次 quiz**。

---

## What You'll Build / Experience

这门课没有"写代码"的作业。**这一课的"动手"形式比代码更接近真实学习——你要亲历一场 quiz**。

具体来说：

- 你会读完下面的「Key Concepts」，建立心智模型。
- 然后你会触发一个我们已经为你准备好的 skill：`/what-is-agent-skill-quiz`。
- 这个 skill 本身**就是一个 expert**——它的领域专业是"主持一场 20 题的 agent skill 测验"。它知道一次只出一题、知道答完后立即讲解、知道结束时给你针对性的复习建议。
- 你跟它对话半小时——这就是你的作业，也是你**第一次以学生身份被一个 skill"教过"**。

**别小看这次体验**。你正在做的事情其实是这样的——

> 我们没有让 AI"教你 agent skill"，我们造了**一个 agent skill 老师**，再把"教你"这件事托付给它。

这就是这门课的全部精神。你今天体验的方式，就是你未来会反复用的方式。

---

## Key Concepts

下面的几节是这一课的核心。读完它们再去做 quiz，否则你就只是在背答案。

### 1. 范式转变：不是"让 AI 做事"，是"造一个会做这件事的 expert"

想象一下一个真正能办大事的人——比如一个企业家。

他遇到一个新问题（比如"我要进军 A 国市场"）的时候，他**第一反应**是什么？

不是自己上。是——

1. 找到"懂 A 国市场的人"。
2. 如果他不认识这种人，他会去找"擅长找这种人的人"——也就是猎头。
3. 如果连合适的猎头都没有，他会去找"擅长找猎头的人"。
4. ……

你发现没有？这是一个可以**无限递归**的策略。**每一层都把问题变小、变专、变具体**。这是人类世界几千年来真正复杂、真正高杠杆的事情得以被完成的方式。

而 AI 来了之后，绝大多数人是怎么做的？

> "Claude 你帮我做 X"——然后期待 AI 一发入魂。

这是"自己亲自上场"的思路，不是"建一支专家天团"的思路。

**Agent skill 让你把人类社会运转了几千年的策略——"造组织 / 找专家 / 委派任务"——搬到 AI 世界里**。你手上不止有 AI，你手上是一支可以被你随时召唤、互相组合的"专家天团"。

> **金句**：以前你做事，你是球员；学完 skill 你做事，你是教练。

---

### 2. "无限套娃"：为什么这个范式能撑起任何复杂度

刚才说"递归地找专家"——这件事的工程实现，就是 **skill 可以互相调用**。

举个例子。假设你想让 AI 帮你策划一次家庭旅行：

- 一个 `plan-family-trip` 的 skill 内部会调用：
  - `find-flights`（按预算、时间、转机偏好筛选机票）
  - `book-hotel`（按预算、位置、家庭友好度选酒店）
  - `plan-daily-itinerary`（按天安排景点、用餐、休息节奏）
  - `make-packing-checklist`（根据目的地天气、行程长度、家庭成员生成打包清单）

更妙的是——这些子 skill **没有一个是"旅行专用"**的：

- `book-hotel`——下次你**出差**就直接拿来用。
- `make-packing-checklist`——你**搬家**、**送孩子去夏令营**、甚至**回老家过年**都能用。
- `find-flights`——你帮父母订**探亲**机票的时候同样能用。
- `plan-daily-itinerary`——可以摇身一变成 `plan-conference-schedule`（安排会议日程）或者 `plan-study-week`（安排学习周计划）。

所以你**写一次 `make-packing-checklist`，它就永远是你工具箱里的一把锤子**。**每写一个 skill，你都在给自己积累一份不断增值的资产**。

这就是"无限套娃"——

- **向下拆**：复杂问题永远可以再拆成更小的"专家可解"的子问题。
- **向上组**：小专家可以拼成大专家。
- **横向复用**：一个专家可以被很多大专家共享。

这一招在工程上不复杂，但在**思维**上是一次跃迁。从"我要做这件事" → "我要造能做这件事的专家" → "我要造能造这类专家的专家"。

> 现在你应该能体会到：**"会造 agent"打败 99% 的人**——不是因为造 agent 这件事有多难，而是因为绝大多数人根本没有走到"造"这一步。他们还停留在"用"。

---

### 3. 什么是 Agent Skill：技术层面看是个啥

回到具体的东西。一个 skill 长什么样？

它是一个**目录**，至少包含一个名为 `SKILL.md` 的文件。最小例子：

```
.claude/skills/
└── summarize-changes/
    └── SKILL.md
```

`SKILL.md` 的结构是这样的：

```markdown
---
name: summarize-changes
description: Summarize uncommitted changes and flag anything risky. Use when the user asks what changed, wants a commit message, or asks to review their diff.
---

# Instructions

Summarize the diff in 2-3 bullet points, then list risks
like missing error handling, hardcoded values, or tests
that need updating. If the diff is empty, say so.
```

注意三件事：

1. **frontmatter（开头那段 `---` 之间的 YAML）** 里有两个字段：
   - `name`：这个 skill 叫什么，影响你用 `/summarize-changes` 触发它。
   - **`description`**：**这个 skill 是干什么的、什么时候该用它**。
2. **正文是自然语言写的指令**——不是 Python，不是 JSON——就是你交代一个人怎么做事的口吻。
3. **目录里可以放更多东西**：`scripts/`（脚本，Claude 可以执行）、`references/`（参考资料）、其他 `.md`（详细文档）……

> Claude Code 会自动扫描 `~/.claude/skills/`（个人级）和 `.claude/skills/`（项目级）下的所有 skill。**你不需要"注册"它，把文件放对地方就行。**

---

### 4. 为什么 Skill 强：四个支柱

接下来我们逐个讲透"为什么这个东西强"。

#### 支柱一：开放标准

Skill 是一个**开放标准**——它不绑定 Anthropic。今天你为 Claude 写的 skill，未来在 Gemini、ChatGPT 上也大概率能跑（或者最多做一些小迁移）。

这对你意味着什么？

> **你今天投入到 skill 上的所有功夫（拆解专家、设计 description、沉淀工作流）都是跨平台的资产。**

学的是"造 agent 的世界观"，不是"某个 IDE 的快捷键"。

#### 支柱二：用自然语言写出"既灵活又可控"的流程

以前给 AI 派活，你只能二选一：

- 写**代码**——可控，但僵硬。很多事情根本写不成确定的程序，比如"帮我写一封得体的客户邮件"。
- 写 **prompt**——灵活，但不稳。下一次同样的需求，结果可能完全不同；多次会话之间，AI 记不住"我们这家公司是这么做事的"。

Skill 第一次让 AI 能像**真人员工**那样工作：

> 你可以用自然语言（就像写一份入职手册或 SOP）告诉 AI："**在这种情境下、按这套流程、注意这几条边界**"，AI 会按这份指南办事——既能跟着流程走，也能在流程里临场发挥。

人类世界从来没靠"写代码"来组织协作，靠的就是这种**自然语言的工作流**——HR 手册、客户服务 SOP、新员工入职指南。skill 把这种最朴素、最 powerful 的方式终于带进了 AI 世界。

#### 支柱三：互相加载、可以组合（无限套娃）

上面已经讲过了，这里只再强调一句——

> **一个 skill 可以在它的指令里调用另一个 skill。**

正是因为这点，你能像搭积木一样，**用专家组装更大的专家**。skill 之于 prompt，本质差距就在这——**它会变成一笔不断复利的资产**。

#### 支柱四：可显式触发，也可按需自动加载

Skill 有两种被使用的方式：

1. **显式触发**：用户输入 `/skill-name`，明确说"用这个专家"。
2. **自动加载**：你只是普通对话，Claude 根据 skill 的 `description` 判断"这事我有现成的专家可以用"，**自动把它请出来**。

第二种是真正神奇的——你不用记得自己有哪些专家，Claude 替你记着。但要让它"识别得准"，你的 `description` 必须写得**该加载就加载、不该加载就不加载**。

这件事**很难**——它是写 skill 最难的一步。description 写得太窄，Claude 看不见你；写得太宽，乱触发污染 context。**写好 description 不是文档活，是产品设计活：你必须先想清楚"这个专家在什么情境下被需要"。**

---

### 5. 一个附加但重要的角度：AI 的注意力是有限的

> 这一段我们刻意放在后面——因为对学习者来说，关键是先掌握"造专家"的思维范式，"省 token"这种工程优化属于次要。但它**真的很重要**，所以我们至少要让你听过一耳朵。

AI 的"工作记忆"（context window）是有限的。塞给它的东西越多，它越没法聚焦——就像把一个人塞进 100 份文件里，他读三分钟就累了。

Skill 用一种叫 **progressive disclosure（渐进式披露）** 的机制解决了这个问题：

- 所有 skill 的 `description` **一直**在 Claude 的视野里（很短，几乎不占什么空间）。
- skill 的**正文（SKILL.md 的 body）**，只在被触发的时候才被加载进 context。
- skill 目录里的其它文件（scripts/、references/ 等），**Claude 用到的时候再去读**。

这样设计的结果是：**你可以同时拥有非常多的 skill，但只为正在用的那一个付出 context 代价**。

这也是为什么官方建议：

> **SKILL.md 的正文最好控制在 500 行以内。**

超出的部分，请拆到同目录的其它文件里。在 SKILL.md 里只放索引和说明。Claude 用到再去读。

> **一句话总结这个支柱**：精简不是吝啬，是为了让真正重要的东西能被看见。

---

### 6. Skill vs Prompt vs Slash Command：一张心智地图

很多初学者会问："这跟我直接写一个 prompt 有啥区别？跟传统 slash command 又有啥区别？"

用一张心智图说明：

- **Prompt** = 一次性的指令。说完即用，下次再来一次。
- **传统 Slash Command**（`.claude/commands/<name>.md`）= 一个**只能由用户主动触发**的固定脚本。像键盘快捷键——你按了它才动。
- **Skill** = 一个 expert。**既可以被用户显式 `/` 调用，也可以被 Claude 按情景自动调用**；可以挂一整套支持文件；可以跟其他 skill 组合。像你雇的同事——平时在那，遇到合适的事 ta 自己接手。

> 一句话：**只要你希望 AI "知道在什么情境下该调谁"，就该写成 skill。**

> （事实上，新版 Claude Code 里 `.claude/commands/` 已经被 skill 体系吸收了——老的 command 文件依然能跑，但 skill 是新的标准。）

---

## Exercises

### Exercise 1：跑一场 quiz，让一个 skill 来"教"你

> **目标**：把上面所有概念走一遍，并被一个我们为你准备好的"测验主持人专家"打分 + 反馈。

#### What to do

1. 在 Claude Code 中输入：

    ```
    /what-is-agent-skill-quiz
    ```

2. 这个 skill 会自动主持一场 20 题的测验：
   - 前 10 题是**选择题**，每题 4 个选项。
   - 后 10 题是**问答题**，你用自然语言回答。
3. **一次只出一题**。你回答之后，它会**立刻**：
   - 给出正确答案（选择题）或评级（问答题，分"差 / 普通 / 优秀"三档）。
   - 给一段讲解：为什么对、为什么错、好答案长什么样、关键洞察是什么。
4. 答完 20 题后，它会给你：
   - 选择题对了几道。
   - 问答题"优秀 / 普通 / 差"各几道。
   - **针对性的复习建议**——指出哪几个概念你需要回头看本文档的哪一节。

#### What you'll notice

- 你正在被一个 **skill** 教学——而不是被通用 AI 教学。它**只做这一件事**，所以它做得格外稳：题目顺序固定、评分标准固定、收尾结构固定。
- 这种"稳"，就是 skill 相比纯 prompt 最大的价值。如果只用 prompt，你下次让 Claude 出题，每次出的题都不一样、评分尺度也漂——根本没法当教学工具用。
- 你回答问答题的时候，**不要查文档**。答得"差"或"普通"完全没关系——quiz 的目的是让你知道**你脑子里目前装着多少**，再据此查漏补缺。

#### Key insight

> 你不是在做一次"测验"。你是在体验一次**"被 skill 服务"**的过程——感受一下当一个领域专家被很好地造出来之后，使用者的体验有多顺。这也是你下一阶段要学会造的那种东西。

---

## Reflection: What Did We Learn?

让我们把这一课压缩到几句话：

- **范式上**：做事之前，先造一个跟你目标对齐、擅长这件事的 expert，再把活托付给它。这是一个**可以无限递归**的策略——找不到 expert 就造一个"擅长造 expert 的 expert"。
- **技术上**：Skill 就是一个目录 + 一个 SKILL.md。frontmatter 里的 `description` 决定 Claude 知不知道什么时候用它；body 是用自然语言写的工作指南。
- **为什么强**：开放标准、自然语言流程（灵活+可控）、可互相组合（无限套娃）、按需加载（注意力可控）。
- **最难的一步**：写一份 description，让它"该加载就加载、不该加载就不加载"——这是产品设计，不是文档撰写。
- **下一个量级**：会用 AI 打败 90%，**会造 agent 打败 99%**。

---

## Mentor's Note

**这一课为什么真的重要：**

我做这一课的时候，反复在斟酌一个问题——"应不应该一上来就讲 progressive disclosure 和省 token？"

最后我把它砍到了后面。

不是因为它不重要——它对从业者来说**真的是杀手锏**。而是因为，当你刚开始学这件事的时候，**真正决定你未来上限的，不是省 token 的技巧，而是"造 expert"的思维范式**。

技巧可以慢慢补；范式如果走偏了，越走越远。

我希望你从这一课带走的，不是"我学到了一种新的 Claude Code 写法"，而是——

> **以后每次你想让 AI 帮你做事的时候，你的第一反应不再是"Claude 帮我做 X"，而是"我应该先造一个会做 X 的专家"。**

哪怕你今天还不会写 skill 也完全没关系。**先有这个反应，再去学怎么写**——次序不能错。

---

**几条关键 insight 我想再点一次：**

- **造 expert 是人类社会一直在做的事**——企业家、HR、猎头，整套体系都在干这件事。AI 时代不是发明了新的策略，是让你**第一次有能力以个人身份**去执行这套策略。
- **Skill 不是"更长的 prompt"**——它是一个**有名字、可加载、可组合、可继承、跨平台**的对象。这些属性合起来，性质和 prompt 完全不同。
- **写 description 是设计活**——别把它当文档撰写。每写一个 skill 之前，先问自己："这个专家在什么情境下被需要？用户会怎么描述这个问题？"

---

**下一步：**

下一节课开始，我们就要**真的去造 skill** 了——会有具体的场景、具体的拆解、具体的 description 写法。

但在那之前，你只需要做一件事：

> **把"先造 expert，再做事"这件事，在心里多过几遍。**

如果你能把这一句话顺溜地讲给一个不懂 AI 的朋友听——你已经领先 90% 的人了。

剩下的，咱们一起一步步走。

---

## Quick Reference

**触发 quiz：**

```
/what-is-agent-skill-quiz
```

**Skill 的存放位置：**

- 项目级（这个仓库专用）：`.claude/skills/<skill-name>/SKILL.md`
- 个人级（跨所有项目）：`~/.claude/skills/<skill-name>/SKILL.md`

**最简 SKILL.md 模板：**

```markdown
---
name: your-skill-name
description: What this skill does. Use when [trigger conditions].
---

# Instructions

[自然语言写的"这个 expert 怎么干活"]
```

**Key files in this lesson:**

- `README-cn.md`（本文档）— 概念讲解
- `.claude/skills/what-is-agent-skill-quiz/SKILL.md` — 测验主持专家
- `CLAUDE.md` — 项目入口和开发环境

---

## References

本文档主要参考自 Anthropic 的两篇官方文档：

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)

进一步阅读（可选）：

- [Agent Skills 开放标准官网](https://agentskills.io)
- [Anthropic Engineering Blog: Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
