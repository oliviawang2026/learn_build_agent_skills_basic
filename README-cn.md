# 02 - 你的第一个 Skill：从"写 prompt"到"造 expert"的最小一步

> 上一课你建立了"先造 expert、再做事"的思维范式。这一课，你要**真的造出**第一个 expert——而且会发现："skill" 的最朴素形态，原来就是**一段被命名、被收纳、可被反复召唤的 prompt**。

---

## Overview

这一课会回答一个非常具体、也非常关键的问题：

> **造一个 skill，到底要做多少事？**

答案可能会让你松一口气：**最简单的 skill，就是一段你常用的 prompt——只是被起了个名字、放进了对的文件夹**。

不需要写代码，不需要装框架，不需要懂什么"agent runtime"。你过去手抖复制了 30 次的那段 prompt（"帮我把这段话总结成三个要点……"），把它写成一个 `SKILL.md` 文件，从此你就能用 `/your-skill-name` 一键召唤它。

但这一课**真正最重要的事**，不是教你写 SKILL.md 的语法——而是给你一把**钥匙**：

> 一个叫 [`write-agent-skill`](#母亲-skill-write-agent-skill) 的"母亲 skill"——一个**专门帮你造其他 skill 的专家**。

从这一刻起，你不需要记 SKILL.md 的格式，不需要查官方文档语法——你只要对它说"帮我做一个 X 的 skill"，它就会按规范生成给你。

**你正在第一次亲手验证 01 课讲的那个"无限套娃"**：用一个 expert 去造另一个 expert。

---

## Learning Objectives

学完这一课，你能：

1. **理解 skill 最朴素的形态**——它就是一段"被命名、可复用、可被 AI 自动识别"的 prompt。看到 SKILL.md 不再觉得是黑科技。
2. **掌握"母亲 skill"的用法**——会用 [`/write-agent-skill`](#母亲-skill-write-agent-skill) 把任何你脑子里的"一段常用 prompt"变成一个真正的 skill 文件。
3. **写出你的第一个 skill**——亲手用它造出一个简单到不行、但每天能用的 [`/summarize`](#示范-skillsummarize) skill。
4. **理解 `description` 字段为什么是"写 skill 最难的肌肉"**——并在自己的 skill 上练一次。
5. **体会"用 expert 造 expert"的递归快感**——这是 01 课"无限套娃"在你手上的**第一次落地**。

---

## Prerequisites

- 已经学完 [01 课](#)（理解"先造 expert、再做事"的范式，知道 skill 长什么样）。
- 一个能跑 Claude Code 的环境（你正在用的这个仓库就 OK）。
- 准备好"被惊艳"——这一课的"啊哈"时刻会比你想象的来得更快。

---

## What You'll Build

这一课你会**真的造出两样东西**：

1. **一个你随时可用的 `/summarize` skill**——支持三种输入：
   - 直接粘贴一段文字
   - 给一个本地文件路径
   - 给一个 URL

   造完之后，它就永远是你工具箱里的一把"通用总结刀"。

2. **更重要的：第一次"用 skill 造 skill"的肌肉记忆**——这件事一旦走通，你脑子里"我该怎么解决这个重复痛点"的反射就会**永久改变**。

---

## Key Concepts

### 1. 最简单的 skill = 被收纳的 prompt

我们先把神秘感打破。

你每天对 AI 说的话里，有多少是**反复说的同一句**？

- "帮我把这段话总结成 3 个要点。"
- "帮我把这段英文翻成中文，保留专业术语原文。"
- "帮我把这段代码加上注释。"
- "帮我把这份会议纪要拆成 action items + 决议 + 待跟进。"

每次你都要重新打一遍。打完，AI 回复，你拿到结果。下次再来一次。

> 这就像你家里每次做饭都要现写一遍菜谱——明明你已经做了 100 次番茄炒蛋。

**skill 就是把这本"菜谱"钉在墙上**。一段你认可的 prompt，存一次，下次直接 `/skill-name` 触发。

对，**就这么简单**。最朴素的 skill 没有脚本、没有 references/、没有花活——就一个 SKILL.md 文件，里面写着你那段反复用的指令。

```markdown
---
name: summarize
description: Summarize any content the user provides. Accepts raw pasted text, a path to a local file, or a URL.
---

# Instructions

[你那段反复用的总结 prompt 放这]
```

这就是一个完整的、可用的 skill。**没了**。

> **一句话总结**：你过去每次都要重写的 prompt，被起了名字、放进对的文件夹，就是一个 skill。

---

### 2. 母亲 skill：`write-agent-skill`

那问题来了——SKILL.md 格式我得记吗？frontmatter 字段有哪些？`description` 怎么写？要不要写 `# Instructions` 这个标题？

**不用记。**

我们这一课最重要的"主角"，就是一个叫 [`write-agent-skill`](.claude/skills/write-agent-skill/SKILL.md) 的 skill。它是你**第一个**应该用的 skill——因为它是**专门帮你造其他 skill 的专家**。

它的工作方式特别简单：

1. 它内部挂载了 Anthropic 关于 Agent Skills 的官方文档作为 [`references/`](.claude/skills/write-agent-skill/references/)。
2. 当你说"帮我写一个做 X 的 skill"时，它会**先读那份官方文档**，确保自己用的是最新、最规范的格式。
3. 然后按官方约定，**直接给你生成一个符合标准的 SKILL.md**。

> 你看出来了吗？这就是 01 课讲的"递归找专家"——
>
> - 你不会写 skill → 找一个**会写 skill 的专家**（`/write-agent-skill`）
> - 这个专家不能凭空知道最新规范 → 它**自己内部挂着官方文档**作为参考
>
> 你用一个 expert 造了另一个 expert。**这就是 01 课"无限套娃"在你手上的第一次落地**。

而且——你只造 `/summarize` 一次，但**未来每一个 skill 都会用 `/write-agent-skill` 来造**。这就叫"母亲 skill"。**它是你长出一支专家天团的起点**。

---

### 3. 示范 skill：`/summarize`

我们这一课要造的第一个"子 skill"是 [`/summarize`](.claude/skills/summarize/SKILL.md)。

为什么选它？因为它**符合一个真正有用 skill 的三个特征**：

1. **真的常用**——总结一段东西，是你每周可能要做十几次的事。
2. **输入很自然**——你不需要回答一堆问题，直接把内容/路径/URL 甩给它就行。
3. **足够通用**——文章、邮件、代码、聊天记录都能总结，不会用了一次就丢。

之前的早期版本里，我们做过一个叫 `summarize-url` 的 skill——只能总结网页。问题是：**它太窄了**。你下次想总结一个本地 PDF，它就用不上了。

`/summarize` 的设计是**让一个 skill 同时处理三种输入**：

- **粘贴文字**：`/summarize 这是一大段被粘贴进来的文字……`
- **文件路径**：`/summarize ~/Downloads/article.pdf`
- **URL**：`/summarize https://www.anthropic.com/news/...`

skill 内部根据输入的"形状"自动判断该走哪条路（fetch 网页 / 读文件 / 直接用文本），然后用一致的输出格式生成总结。

> **这一招值得你记住**：写 skill 的时候，**多想一步"用户的输入可能有几种形态"**。一个能吃多种输入的 skill，使用频率会高一个数量级。

---

### 4. `description`：写 skill 最难的"肌肉"

[01 课](#) 已经讲过：`description` 决定 Claude 知不知道**什么时候**该自动调用这个 skill。

这一课要让你亲手感受这件事**有多难**。

来看 `/summarize` 当前的 description：

> *"Summarize any content the user provides. Accepts raw pasted text, a path to a local file, or a URL. Use when the user types /summarize followed by content, or asks for a TL;DR of a document, article, or webpage."*

这一句话里其实**藏了三层信息**：

1. **是干什么的**："Summarize any content the user provides."
2. **接受什么输入**："raw pasted text, a path to a local file, or a URL"——告诉 Claude：用户给了文件路径或 URL，**也可以**触发我。
3. **什么时候被触发**："when the user types /summarize" + "asks for a TL;DR of..."——既覆盖显式触发，也覆盖自然语言场景。

如果当初只写了 *"Summarizes URLs"*：

- ❌ 用户粘贴一段长文字时，Claude **不会想到调用它**
- ❌ 用户给本地 PDF 时，Claude **也不会想到调用它**
- ✅ 但用户给 URL 时它会被触发

**description 写窄一寸，skill 就少用一半场景**。这就是为什么 01 课说："写 description 不是文档活，是产品设计活。"

你今天用 `/write-agent-skill` 造完 `/summarize` 之后，**一定要回头看一眼它给你写的 description**——问自己：

- 我把这段 description 念给一个不知道这个 skill 存在的人听，他会知道"什么时候用得上"吗？
- 我能想到的所有真实使用场景，都被覆盖进去了吗？

这一步会让你的 skill 价值翻倍。

---

### 5. 隐性主题：你正在体验"递归"

我们把这一课的"递归"摊开来给你看一眼——你会很爽：

- **第 0 层**：你想做"总结一段东西"这件事。
- **第 1 层**：你不直接让 AI 做，你**造一个 `/summarize` skill 替你做**。
- **第 2 层**：你不亲手写 SKILL.md，你**让 `/write-agent-skill` 替你造 `/summarize`**。
- **第 3 层**：`/write-agent-skill` 内部挂着官方文档作为 references——它的"专业知识"是**外挂的、可更新的**。

每往上一层，你做的事就更"高维"一点。你不是在"做一件事"，你是在"**造一个会做这类事的系统**"。

> 第一次完成 0 → 1 → 2 的跃迁是这一课的核心爽点。**这种爽不是娱乐性的，它会重塑你后续遇到所有重复任务时的反射**。

---

## Exercises

### Exercise 1：用 `/write-agent-skill` 亲手造出 `/summarize`

> **目标**：让你**亲身经历**一次"用 skill 造 skill"——以及验证造出来的 skill 真的能用。

#### What to do

> 💡 **小贴士**：我们已经在仓库里**预先放好了** [`/summarize`](.claude/skills/summarize/SKILL.md) 作为参考实现。但这一步**强烈建议你自己重造一遍**——亲手走一次比读 10 遍现成的更有价值。

1. **想清楚需求，再开口**。在触发 `/write-agent-skill` 之前，先用一两句话写下来：

   > 我想要一个叫 `summarize` 的 skill，它要能接受三种输入：（1）直接粘贴的文字，（2）本地文件路径，（3）URL。输出是一段简短的总结。

2. 在 Claude Code 里触发：

   ```
   /write-agent-skill
   ```

   然后把你刚才那段需求贴进去（或直接说："帮我做一个 `/summarize` skill，接受文字/文件路径/URL 三种输入"）。

3. `/write-agent-skill` 会：
   - 先读它自己挂着的 [官方文档](.claude/skills/write-agent-skill/references/extend-claude-with-skills.md)
   - 然后按官方规范生成一个 `.claude/skills/summarize/SKILL.md`

4. **审一遍它生成的内容**——尤其看：
   - `description` 写得够不够准（覆盖三种输入吗？说清楚什么时候用了吗？）
   - 指令部分是不是"你愿意每次用它都按这套来"

   如果不满意，**直接告诉 `/write-agent-skill`** "改成这样……"——它会帮你迭代。

5. **真的用一下**——挑一段你最近正在读的文章、邮件、或者一个 URL，触发：

   ```
   /summarize <把内容/路径/URL 贴在这>
   ```

   看输出是否符合你的预期。

#### What you'll notice

- **整个过程里，你没写一行 SKILL.md 的语法**——但你拥有了一个完全合规的、可用的 skill。
- **你也没查官方文档**——`/write-agent-skill` 替你查了。
- 这种"我只要描述目标，规范和实现交给专家"的体验，**就是后面所有课程的工作方式**。

#### Key insight

> 你刚才**用一个 expert 造了另一个 expert**。这是 01 课"无限套娃"在你手上落地的第一次。**今天之后，每次你想做一个新 skill，第一句话都该是 `/write-agent-skill`**——不要再亲手写 SKILL.md 了。

---

### Exercise 2：造一个**对你真正有用**的 prompt-skill（自由命题）

> **目标**：把今天学的方法用到你**自己**身上——别让今天学到的东西只停留在示范例子上。

#### What to do

1. 花 2 分钟想一下：**过去一周里，你对 AI 说过哪句话超过 3 次？**
   - 例子：
     - "帮我把这段英文翻成中文，技术词保留原文。"
     - "帮我看这段 SQL 是不是会很慢。"
     - "帮我把这段会议纪要拆成 action items / 决议 / 待跟进三类。"
     - "帮我把这段语音转写润色成正式书面表达。"

2. 选一个最高频的——就这一个，**别选三个、别选完美的，选高频的就行**。

3. 触发 `/write-agent-skill`，把这个需求交给它。

4. 造出来后，**今天就用一次**。让自己亲身体会"`/skill-name` 一秒触发"比"重新打那段 prompt"快多少。

#### What you'll notice

- 你的 `.claude/skills/` 目录现在有**两个 skill** 了——`/summarize` + 你自己造的那个。
- **这就是你专家天团的起点**。一周之后再回来看，可能就有 5 个了；一个月之后，可能就有 15 个了。

#### Key insight

> 一个 skill 的价值，不在它"多复杂"，而在它"被你触发了多少次"。**先有，再优化**。哪怕这个 skill 第一版很糙，**只要你今天就开始用它**，它就开始为你积累复利了。

---

## Reflection: What Did We Learn?

把这一课压成几句话：

- **形态上**：最简单的 skill 就是**一段被命名、被收纳的 prompt**——不需要脚本、不需要花活、不需要懂 agent runtime。
- **方法上**：用 [`/write-agent-skill`](.claude/skills/write-agent-skill/SKILL.md) 这个**母亲 skill** 来造其他 skill——你不需要记 SKILL.md 语法，描述目标即可。
- **关键肌肉**：`description` 决定 skill"被怎么用"——写窄一寸、少用一半场景。**这是产品设计活，不是文档撰写活**。
- **思维跃迁**：你今天**第一次**用一个 expert 造了另一个 expert——这是 01 课"无限套娃"在你手上的首次落地。
- **行动落点**：**重复 3 次以上的 prompt，立刻 skill 化**——这是从今天开始你应该有的反射。

---

## Mentor's Note

**这一课我私心最希望你带走的：**

不是"我学会了 SKILL.md 的语法"。
也不是"我会用 `/write-agent-skill` 了"。

而是——

> **一旦我发现自己在重复同一段 prompt，我的第一反应不再是"我再打一次"，而是"我该 skill 化它了"**。

这种反射，会**沉默地、复利地**改变你接下来一年的产出质量。

---

**为什么我把 `/write-agent-skill` 放在这一课、而不是后面：**

因为我希望你**从第一个 skill 开始，就走对"造法"**。

很多人第一次写 skill 是手撸 SKILL.md ——查文档、抄格式、纠结字段，写完发现 `description` 又被 Claude 识别不到，再回去改……一圈下来心累，然后觉得"造 skill 好麻烦"，从此再也不造了。

不要走这条路。**把"造 skill 的体力活"外包给 `/write-agent-skill`**，你只负责回答"我想要什么"。这样你才不会在第一次就被语法挫败。

> **类比**：你要装修房子，你不会自己去学砌墙——你雇个泥瓦匠，告诉他"我想要这种风格"。`/write-agent-skill` 就是你的泥瓦匠。

---

**一个我想提前打的预防针：**

第一次造完 `/summarize` 跑起来，你可能会想——"这……也太简单了吧？这就是 skill？"

是的。**真的就这么简单**。

但**"简单"不等于"没价值"**。一段被收纳的 prompt，乘以"你之后会触发它 100 次"，价值不是线性的、是**累积的**。

不要因为它简单就轻视它。**真正的工程师从不羞于做"对的事的最小版本"**——羞耻的是不停做"看起来很难但没人用"的事。

---

**下一步：**

[下一课](#)（03 - Skill 即流程），我们会把 skill 的能力**升一个维度**——从"一段 prompt"升级到"一整个多步骤流程"。你会造一个能跑完一份完整 SOP 的 skill。

但在那之前，**先把这一课的"反射"植入**：

> 每次你打开 AI 想说点什么之前，先在脑子里过一秒：**"这话我最近是不是说过？我是不是该把它做成 skill？"**

如果一周后你的 `.claude/skills/` 里多了 3 个你自己造的 skill——这门课就**真的**对你起作用了。

剩下的，咱们下一课见。

---

## Quick Reference

**触发母亲 skill 造新 skill：**

```
/write-agent-skill
```

**使用今天造的 summarize skill：**

```
/summarize 这是一段你想总结的文字……
/summarize ~/Downloads/some-article.pdf
/summarize https://www.anthropic.com/news/some-article
```

**skill 的存放位置：**

- 项目级（本仓库专用）：`.claude/skills/<skill-name>/SKILL.md`
- 个人级（跨所有项目通用，**强烈推荐 `/write-agent-skill` 放这里**）：`~/.claude/skills/<skill-name>/SKILL.md`

**最简 SKILL.md 模板（你不用记，`/write-agent-skill` 会帮你生成）：**

```markdown
---
name: your-skill-name
description: What this skill does. Use when [trigger conditions].
---

# Instructions

[自然语言写的"这个 expert 怎么干活"]
```

**Key files in this lesson:**

- [`README-cn.md`](README-cn.md)（本文档）— 概念讲解
- [`.claude/skills/write-agent-skill/SKILL.md`](.claude/skills/write-agent-skill/SKILL.md) — 母亲 skill
- [`.claude/skills/write-agent-skill/references/extend-claude-with-skills.md`](.claude/skills/write-agent-skill/references/extend-claude-with-skills.md) — 官方文档（母亲 skill 的"专业知识"外挂）
- [`.claude/skills/summarize/SKILL.md`](.claude/skills/summarize/SKILL.md) — 本课造的示范 skill
- [`CLAUDE.md`](CLAUDE.md) — 项目入口和开发环境

---

## References

本课的"母亲 skill" `/write-agent-skill` 直接挂载了下面两份官方文档作为它的知识来源：

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)

进一步阅读（可选）：

- [Agent Skills 开放标准官网](https://agentskills.io)
- [Anthropic 官方 skills 仓库（公开示例集）](https://github.com/anthropics/skills)
- [Anthropic Engineering Blog: Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)
