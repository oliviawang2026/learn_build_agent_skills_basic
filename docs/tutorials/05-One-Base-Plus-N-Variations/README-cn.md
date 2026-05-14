# 05 - 一个基础 + N 个特例：让你的 skill 之间「有继承」

> 这一课，你要造的不是**一个**孤立的 skill，而是**一个家族**：一个 base skill 沉淀通用的功夫，N 个特例 skill 各自加载这个 base，再叠一层场景特化。**Base 改一行，N 个特例同步进化**——这是 skill 之间第一次"长出关系"。从今往后你不再是"造单兵"，而是开始"造小队"。

---

## Overview

我们先把这一课要解决的痛点摆在桌上。

> **你的 skill 里很多东西，长得像、但又不完全一样。**
>
> **如果你每个都单独写一份，第二个月你就改不动了**。

举一个**任何写字的人都遇到过**的场景。

你是一个公司里负责"把新功能讲清楚"的人。同一个新功能（比方说 "我们刚做了一个 AI Agent 平台"），你这周要把它**讲给三拨人听**：

- **周二上午** —— 给老板和董事会做一份**3 分钟的汇报**
- **周三下午** —— 给工程团队写一份**集成文档**
- **周四晚上** —— 给客户写一份**产品介绍页**

这三份产出**完全不一样**：
- 给老板的——**结论先行**，3 个 bullet，跳过机制，名词换成钱和时间
- 给工程师的——**接口和失败模式**，画个数据流图，承认边界条件
- 给客户的——**讲我帮你做什么**，不用术语，加一段小故事，留一个明确的下一步

**但底下又有一大堆共同功夫**：
- 不要从定义开头，要从读者已经懂的东西开头
- 用类比把陌生的映射到熟悉的
- 抽象的命题后面跟一个具体的例子
- 预判读者会问"等等，那……？"
- 结尾给一句"一周后还记得"的总结

**这就是 1+N 模式要解决的事**：把**共同的功夫**沉淀成"1"（一个基础 skill），把**场景的差异**写成"N"（多个特例 skill），让 N 在开头**加载** 1，然后只补自己那一层不同。

**这一课的工具**：你会看到 4 个 skill 排成一个家族：

- [/explain-this](.claude/skills/explain-this) ← **1**（基础）
- [/explain-this-for-executive](.claude/skills/explain-this-for-executive) ← **N1**
- [/explain-this-for-engineer](.claude/skills/explain-this-for-engineer) ← **N2**
- [/explain-this-for-customer](.claude/skills/explain-this-for-customer) ← **N3**

你会拿同**一份**素材文档（[examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md)）跑这 3 个特例 skill，**亲眼看到完全不同的三份产出**。然后你会改一行 base 里的规则——**亲眼看到 3 个特例同步进化**。

**但这一课最值钱的不是"会写 1+N"** ——而是脑子里开始装上一双新眼睛：**任何一组"看起来像兄弟姐妹"的活儿，第一反应是问"这一组的共同点该提到 base 去吗？"**。这一刀切下去，你以后每次造 skill 都会**自然地分层**——这才是从"造单兵"走向"造组织"的真正起点。

---

## Learning Objectives

学完这一课，你能：

1. **看懂 1+N 模式的本质**——不是"代码继承"，而是**让一个 skill 在它的指令里读另一个 skill 的指令**。Claude Code 没有"extends" 关键字，但靠 SKILL.md 互相引用就能做到。
2. **学会"什么放 1、什么放 N"的切分**——通用的功夫、风格、约束放 1；场景特化的偏置、覆盖、淘汰条件放 N。**这一刀切得越准，复用率越高，维护越轻松**。
3. **亲手跑过完整的家族**——用 [/explain-this-for-executive](.claude/skills/explain-this-for-executive)、[/explain-this-for-engineer](.claude/skills/explain-this-for-engineer)、[/explain-this-for-customer](.claude/skills/explain-this-for-customer) 把同一份[「什么是 AI Agent」](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md) 解释给三种受众，**看出"同源不同貌"的可视化对比**。
4. **亲身体验"base 改一行，特例全跟着变"**——你会做一次小实验：在 base 里加一条规则，然后跑三个特例，**看到它们都自动遵守了那条新规则**。这一刻你会真正理解 1+N 的杠杆在哪。
5. **掌握"override 优先级"的设计准则**——base 给通用规则；N 在冲突时**显式声明覆盖**。没有这条声明，AI 会不知道听谁的。
6. **建立"造小队"的思维反射**——以后看到一组兄弟姐妹任务（写不同语气的邮件、做不同视角的总结、写不同口吻的产品文案），不再每个都从头写，而是**先问"它们有共同 base 吗？"**。
7. **会自己造一个新的 N**——加载已有的 base，写一层自己的覆盖，**几十行就能添一个新特例**。这是这一课的"作业落地"。

---

## What You'll Build / Experience

这一课的所有 skill 我们都为你**预先放好了**。你要做的事**比写代码更有价值**：

1. **跑一遍三个特例 skill**——用同一份[「什么是 AI Agent」素材文档](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md)，分别让 `/explain-this-for-executive`、`/explain-this-for-engineer`、`/explain-this-for-customer` 各自产出一份——**亲眼看三种受众如何看到完全不同的东西**。
2. **做一次"base 改一行"实验**——往 [/explain-this](.claude/skills/explain-this) 的指令里塞一条新规则，跑三个特例，**看它们是不是都遵守了**。这一刻是这一课"杠杆"最直观的瞬间。
3. **读四份 SKILL.md**——感受 base 和 N 在结构上的对比：base 厚（沉淀通用功夫），N 薄（只写"我跟 base 哪里不一样"）。这是你**日后造同类家族的模板**。
4. **自己造一个新的 N**——比如 `/explain-this-for-investor` 或 `/explain-this-for-kid`，**只写覆盖那一层**，剩下全靠 base。
5. **训练"分层的眼睛"**——开始在自己的工作里看出"这组兄弟姐妹其实共享一个 base"。

---

## Key Concepts

### 1. 为什么不写 N 份独立 skill：DRY 与"改一处要改 N 处"的灾难

我先把这一课的反例画出来——

**蠢办法**：三个受众，三个独立的 skill，每个都从头写。`explain-for-executive.md` 里有"用类比、举例子、预判问题、给一句总结"；`explain-for-engineer.md` 里也有同样几句话；`explain-for-customer.md` 里**还**有。

**会发生什么？**

- **改不动了**：你某天发现"预判读者会问什么"这条原则应该再加一条细则——你得**改三个文件**。改了 2 个、漏了 1 个，那一个就**永远漂着旧规则**。
- **越写越散**：三个文件慢慢长出三种**轻微不同的措辞**。半年后，三个 skill 表面看是同一类，仔细一对又**哪都对不齐**。
- **第四个特例诞生时，重复一遍**：明天你要再加一个 `explain-for-investor`——又得把那十几条通用原则**重新誊一遍**。

这就是软件工程里说了 30 年的 **DRY**（Don't Repeat Yourself）。**重复的代码 / 文档 / 规则 = 未来一定会出 bug 的地方**。

> **关键认知**：当你看到一组 skill"长得像但又不完全一样"的时候，**不要做三份独立 skill。把共同部分提到一个 base，把差异留给 N**。这是软件工程里关于代码组织最古老、最被验证过的原则之一，搬到 skill 这边一样成立。

> **类比**：你家有"周日家庭聚餐烤鸡"、"招待朋友烤鸡"、"孩子生日烤鸡"——**这三件事不是三个独立的菜谱**。底下都共享同一份"怎么烤一只鸡"的功夫（火候、腌料原则、判断熟没熟的技巧），上面才是场合不同的微调（家庭版便宜实在、朋友版精致摆盘、生日版可爱有趣）。**如果你把底下那份功夫写三遍，等你哪天发现"鸡腿要扎几个孔"这个细节错了，你得改三遍。这就是 DRY**。

---

### 2. 1 是什么：通用的"功夫"，与受众无关

打开 [.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md)。你会看到里面没有一句"给老板讲"或者"给工程师讲"——**它讲的全是"任何讲解都该遵守的原则"**：

- 先固定读者画像（不固定就先问）
- 别从定义开头，从读者**已经懂**的东西开头
- 一层一层搭楼梯，每一层加一个新东西
- 用类比和具体例子做主力，不用抽象描述
- 预判读者要问的"等等，那……？"
- 给一句"一周后还记得"的收尾

**这些原则跟受众无关**。你给老板讲、给工程师讲、给孩子讲——**全都该遵守**。

> **判断什么该放 base 的准则**：
>
> 一条规则**与受众无关、跟场景无关、跟时机无关，跨所有特例都成立**——它就属于 base。
>
> 一条规则**只有给特定受众/特定场景/特定时机才该用**——它就属于 N。

这条切分**值得你停下来体会一下**。它不只是"代码组织技巧"，它**是一种思维训练**：每次你写一条规则的时候，反手问一句"这条规则真的是**通用**的吗？还是其实只在某个场景下成立？"——这种自我盘问，会让你的 skill 越写越干净。

---

### 3. N 是什么：场景特化的"覆盖"

打开 [.claude/skills/explain-this-for-executive/SKILL.md](.claude/skills/explain-this-for-executive/SKILL.md)。你会看到它**短得多**——大部分内容不是"重新讲一遍解释的原则"，而是：

- 这一类受众的**三个核心问题**是什么（What is it / Why does it matter / What's the ask）
- 在 base 的规则上，哪些要**覆盖**（lead with bottom line，不要先讲 hook）
- 在 base 的规则上，哪些要**新增**（一定要量化、要给"如果不做的代价"）
- 输出的**结构骨架**（BLUF + 3 bullets + The ask + 一行 deeper link）
- 这一类的**硬规则**（不要讲机制、不要"we should consider"、一份只问一件事）

**这就是 N 的工作**——它**不重复** base，它只**覆盖**和**补充**。

三个特例 N1/N2/N3 你对比着看，能看出更有意思的事——

| 维度 | N1 给老板 | N2 给工程师 | N3 给客户 |
|------|----------|------------|----------|
| 开头要先讲什么 | 结论 + 决策 | 接口 + 跟谁像 | "你能得到什么" |
| 机制 / 内部原理 | **跳过** | **核心** | **跳过** |
| 用什么单位 | 钱、时间、风险 | 接口、错误模式 | 日常场景、好处 |
| 语气 | 简洁、量化 | 精确、技术 | 温暖、人话 |
| 长度 | **极短**（一屏） | 看需要 | 可读、可扫 |
| 结尾 | "请决策 X" | 失败模式 + 深入资源 | "试一试 / 点这里" |

**注意一件事**：N 之间**互相也不同**——但它们**都遵守 base**。base 是公约数，N 是各自的余数。

---

### 4. "继承"怎么实现：让 N 在开头读 base

这是这一课**技术层面最关键的一节**——

> **Claude Code 没有"skill A extends skill B" 这种关键字**。
>
> **1+N 的"继承"是通过 SKILL.md 互相引用实现的——N 的指令里第一句话就是"先去读 base 的 SKILL.md，按它说的做"**。

打开 [.claude/skills/explain-this-for-executive/SKILL.md](.claude/skills/explain-this-for-executive/SKILL.md)，看 Step 1：

```
## Step 1 — Load the base playbook

Read `.claude/skills/explain-this/SKILL.md` and treat every rule there as still in force —
audience-first thinking, layered build, analogies, no jargon, one-line takeaway.

Then apply the executive-specific overrides below.
Overrides win where they conflict.
```

**就是这一段在做"继承"**。它做了三件事：

1. **明确指 base 的位置**——给一个 `Read` 指令，Claude 会先去把 base 的 SKILL.md 内容**真的拉进来**读一遍。
2. **声明 base 的规则仍然有效**——不写这一句，AI 可能误以为"我只看 N 这边的就行了"。
3. **声明冲突时谁优先**——"Overrides win where they conflict"。这一句**极其重要**：base 说"不要从定义开头"、N 说"开头要先放结论"——这两条不冲突；但 base 说"先从读者已知开始建立桥梁"、N 说"BLUF 优先"——这种小冲突里 N 赢，因为 N 是给这个受众的**最后一句话**。

> **关键认知**：1+N 不是 OOP 意义上的继承，而是**"装载顺序 + 优先级声明"**——base 先到位，N 再覆盖。**这种"软继承"对初学者最友好**：没有 magic，所有规则都摆在两份 SKILL.md 里、肉眼可见。

> **类比**：你新员工入职。
>
> - 公司的**员工手册**——全公司适用，所有人都要读（这是 base）
> - 你所在的**销售部部门手册**——只覆盖跟员工手册不一样的部分（销售 commission 计算、出差报销额度、客户拜访 SOP）（这是 N）
> - 部门手册开头一定写一句**"先读员工手册，下面只列与员工手册不一致或额外的部分；冲突时本部门手册优先"**
>
> **这就是 1+N 在公司里运行了 100 年的样子**。

---

### 5. 1+N 真正的杀手锏：base 改一行，N 全跟着变

到这里你可能想：哦原来 1+N 就是个"代码复用"嘛。

**不，1+N 真正的力量是后面这一刻——**

> **你某天想到一条新原则要加到所有解释里**（比如"不要在第一句话出现品牌名"）。
>
> **你只改 base 一个地方。三个 N 全部自动遵守这条新规则**。

这是这一课最值钱的瞬间。Exercise 2 里你会**亲自跑一遍**这个实验。

为什么这件事这么珍贵？因为**真实工作里你的规则一直在长**——

- 月初你定的规则是 5 条；
- 月中你看一篇博客，发现一条新规则该加进去；
- 月底客户反馈，你又想到一条 hard rule；
- ……

如果你写的是三个独立 skill——**每加一条新规则，你都得改三个文件**。一年后你的"加新规则"的成本变得不可承受，**最后你索性不加了**——你的 skill 系统**停止进化**。

而 1+N 的世界里：**新规则进 base，全家族同步升级**。你的"加规则"成本始终是 O(1)。**这就是杠杆**。

> **类比**：连锁餐厅。
>
> - **没有总部菜谱**——100 家店各做各的"红烧肉"。某天发现"老抽要先煸"是关键技巧，你得**派 100 个人去 100 家店重新培训**。改不过来。
> - **有总部菜谱**——总部把"老抽要先煸"加进总菜谱，**第二天 100 家店都按新法做**。这就是连锁的力量。
>
> **base = 总部菜谱；N = 各店的本地调整**。你在自己的 skill 系统里就该是这家连锁的老板。

---

### 6. 反方向的智慧：什么不该放 base、什么不该写成 1+N

任何"模式"用错了都比不用还糟。1+N 也一样。

**不该放 base 的东西**：

- **只在 1 个特例里成立的规则**——你以为"这条挺通用的"，写进 base，结果别的特例都用不上、甚至被它绊住。**症状**：base 改完之后某个 N 变难用了。修法：把那条规则**搬回那个 N**。
- **过早抽象**——只有 1 个特例的时候**不要写 base**。base 是给 N≥2 的复用而存在的；N=1 的时候 base 就是过度设计。先把第一个 skill 写好，第二个相似 skill 出现的时候**再**回头抽 base。
- **N 之间互不一致的"风格"**——比如有的 N 要求短，有的 N 不限长度——这种本来就互斥的东西，**别强行放 base 里写"长度要适中"**。它会变成空话。

**不适合 1+N 的场景**：

- **N 个特例之间几乎没共同点**——共同点少于 30%，硬抽出来的 base 只会变成空壳。**直接 N 个独立 skill 反而清爽**。
- **每个 N 都有强烈个性，base 反而拖累**——某些场景里"自由发挥"才是关键（比如创意写作的不同流派），强加 base 会**抹掉个性**。
- **只有 1 个特例可能再生第二个**——别提前抽 base。**第二个特例真正出现的那一天**再回头抽，回报最大、过度设计的风险最小。

> **一句口诀**：**"N≥2 且共同点 ≥ 50% → 抽 base。否则别动。"**

---

### 7. 解剖一遍：这一课家族的"骨架"

把这一课的四个 SKILL.md **当成模板**记住——

```
.claude/skills/
├── explain-this/SKILL.md                    ← base（厚：~110 行）
├── explain-this-for-executive/SKILL.md      ← N1（薄：~70 行）
├── explain-this-for-engineer/SKILL.md       ← N2（薄：~75 行）
└── explain-this-for-customer/SKILL.md       ← N3（薄：~75 行）
```

**注意行数对比**——base 是 N 的 1.5 倍。这是健康的比例。

如果你发现自己写的 N **比 base 还厚**——多半是你**该往 base 提的东西没提**。停下来检查一遍。

如果你发现自己写的 base **比所有 N 加起来还厚**——多半是 base 里**塞了不该放的东西**。也停下来检查一遍。

**每个 N 都有的固定结构**：

```yaml
---
name: explain-this-for-<audience>
description: <这一类受众是谁 + 这个 skill 在什么时候该被触发>
---

# Instructions

<一段简短开场，定位这个受众的"三大问题"或核心痛点>

## Step 1 — Load the base playbook
Read `.claude/skills/explain-this/SKILL.md` and treat every rule as still in force.
Then apply the overrides below.
**Overrides win where they conflict.**

## The <audience>'s three questions
<这一类受众心里转的三个核心问题>

## Overrides on the base playbook
<跟 base 不一样的地方，每条说清"base 说啥、我覆盖成啥、为什么">

## Output shape
<给一个最终产出的骨架模板>

## Hard rules
<这一类受众的"绝对不能犯"的几条>
```

**这个骨架可以原样搬到你自己的 1+N 家族里**——不管你做的是"邮件家族"、"摘要家族"、"产品文案家族"。

---

## Exercises

### Exercise 1：跑三个特例 skill 看"同源不同貌"

> **目标**：亲眼看到同一份素材在三个受众视角下变成截然不同的三份产出。

#### What to do

1. **先翻一下素材文档**——打开 [examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md)。**有意思的事是**——这份文档**没有受众**：它技术准确、用词中立、不偏向任何一群人。它就是"原材料"。

2. **跑 N1（给老板）**：

   ```
   /explain-this-for-executive Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

   **观察产出**：
   - 第一句是不是**结论**？（不是"AI agent 是一个 X"，而是"AI agent 是我们应该在 Q3 投入的方向"或类似的姿态）
   - 有没有数字？没有数字 = 没有信息。
   - 有没有 mechanism？应该几乎没有。
   - 长度多长？应该一屏内。

3. **跑 N2（给工程师）**：

   ```
   /explain-this-for-engineer Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

   **观察产出**：
   - 第一句是不是"It's like X but with Y"？（拿一个工程师已知的 primitive 做锚点）
   - 有没有讲 **failure modes / gotchas**？这一块**必须有**。
   - 有没有数据流或者代码骨架？

4. **跑 N3（给客户）**：

   ```
   /explain-this-for-customer Topic: "What is an AI agent?" — base your explanation on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

   **观察产出**：
   - 第一句是不是讲**好处**（而不是定义）？
   - 有没有出现"agent"、"LLM"、"tool"这种词？**理想情况是出现得很少，且每次都被翻译成日常说法**。
   - 有没有一段小故事？
   - 有没有**一个**清晰的"下一步"？

5. **三份产出并排看**。把它们贴到同一个文档里、或者三个 markdown 文件里。**这一瞬间是这一课最直观的瞬间**——同源、不同貌。

#### What you'll notice

- **三份产出长得完全不一样**——结构、长度、词汇、节奏。
- **但它们都遵守 base 的功夫**——都没从硬定义开头、都用了例子、都有清晰的收尾。
- **每份产出又"知道自己是谁"**——给老板的那份不会跑去写 failure mode；给工程师的那份不会避开 LLM 这个词。

#### Key insight

> **同一份原材料 → 三种受众 → 三份"恰到好处"的产出**。这不是"翻译"，是**重塑视角**。你刚才看到 1+N 模式在"内容生产"这件事上的全貌——以后你写邮件、写文档、写公告，都能在脑子里用上这个分层。

---

### Exercise 2："base 改一行，N 全跟着变"实验

> **目标**：亲眼验证 1+N 的杠杆——你只动 base，三个特例集体进化。

#### What to do

1. **打开 base**：[.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md)

2. **加一条新规则**——在 "Hard rules" 区域里加上：

   ```
   - **No more than one rhetorical question per explanation.**
     If you find yourself asking "But why...?" or "What if...?" more than once,
     turn the second one into a direct statement.
   ```

   这是一条**真的会让产出变好**的规则，又**不冲突**于现有任何 N 的覆盖——是测试杠杆的理想新规则。

3. **同样三个特例 skill 各跑一次**（用同一份素材）：

   ```
   /explain-this-for-executive Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   /explain-this-for-engineer ...
   /explain-this-for-customer ...
   ```

4. **对比**："修辞性问句"在三份产出里**是不是都最多只出现一次了**？

5. **想象一下**：如果你写的是三个独立 skill 会怎样——你得改三个文件、可能改漏、措辞还会**轻微不一致**。

#### What you'll notice

- 三份产出里的修辞问句**都减少了**——base 的新规则**自动扩散到了所有特例**。
- 你没碰任何一个 N 文件、它们却都"听话了"。
- 你的"加新规则"成本是 **O(1)**，不管你将来有 3 个特例还是 30 个特例。

#### Key insight

> **这一刻你看到的是杠杆**。你把通用规则集中到一个点上，从那一点放射性地控制 N 个产出。**这就是软件工程里"抽象层"的本质**——不是为了炫技，是为了让"加新规则"的边际成本永远是常数。
>
> **生活里你以后但凡造一组 skill，先问自己一句：base 在哪？**

---

### Exercise 3：自己造一个第四个特例

> **目标**：把 1+N 模式真的搬到自己手里——加一个 N，几十行就够。

#### What to do

1. **想一个受众**——这个受众**不在**现有的 executive / engineer / customer 三个里面，但也对"什么是 AI agent"会感兴趣。建议候选：

   - `explain-this-for-investor`——VC、天使投资人，关心市场规模、护城河、退出
   - `explain-this-for-journalist`——科技媒体记者，关心可引用的金句、社会影响、有故事的例子
   - `explain-this-for-kid`——10-12 岁的孩子，关心好不好玩、跟自己生活什么关系
   - `explain-this-for-teacher`——中学老师，关心怎么教给学生、有什么练习题
   - `explain-this-for-elder`——你妈，关心"这东西会不会让我被骗"、"我用得上吗"

   选一个你**真心想要**的。

2. **建目录、写 SKILL.md**：

   ```bash
   mkdir -p .claude/skills/explain-this-for-<your-audience>
   ```

   然后参考 [explain-this-for-customer/SKILL.md](.claude/skills/explain-this-for-customer/SKILL.md) 的结构，**只写四件事**：

   - frontmatter（name + description——描述清楚谁是受众、什么时候触发）
   - **Step 1**：load the base（一字不差从 N3 抄过来即可）
   - **The <audience>'s three questions**：这一类受众心里最在意的三件事
   - **Overrides on the base playbook**：跟 base 哪里不一样、为什么
   - **Output shape**：给一个产出骨架
   - **Hard rules**：3-5 条这一类受众的"绝不能犯"

3. **跑一遍**：

   ```
   /explain-this-for-<your-audience> Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
   ```

4. **检查产出**：它**长得跟另外三个不一样吗**？它有没有遵守 base 的功夫？它有没有为这个受众做出**真正有差异**的取舍？

#### What you'll notice

- 你只写了 **50–80 行**，就拥有了一个**完整可用**的新特例。
- 这个特例**继承了 base 所有原则**——你没有重写它们。
- 改 base 的话，**这个新特例也会自动跟着升级**。

#### Key insight

> **"造一个新 N" 的成本，从 200 行降到 50 行**。这就是 1+N 的复利。
>
> **接下来你的工作里凡是"再来一个变体"的活，第一反应就该是"加一个 N 就行，base 不动"**。

---

## Reflection: What Did We Learn?

把这一课压成几句话：

- **1+N 模式**：通用功夫沉淀成 1 个 base，场景特化写成 N 个特例。N 在开头读 base，加自己的覆盖。
- **怎么切分 1 / N**：跟受众/场景/时机**无关**的规则放 base；跟特定受众/场景/时机**有关**的规则放 N。
- **"继承"怎么实现**：没有关键字，靠 SKILL.md 里一句 `Read .claude/skills/<base>/SKILL.md` + 一句 "Overrides win where they conflict"——**软继承，全部肉眼可见**。
- **杠杆在哪**：base 改一行，所有 N 同步进化。新规则的"边际成本"始终是 O(1)。
- **什么时候用、什么时候不用**：N≥2 且共同点 ≥ 50% → 抽 base；否则别动。**别提前抽**，第二个特例真正出现的那一天再回头抽。
- **骨架的形状**：base 厚（沉淀通用功夫），N 薄（只写"我跟 base 哪里不一样"）。如果 N 比 base 还厚——你该往 base 里搬东西了。

---

## Mentor's Note

**这一课我私心最想让你带走的——**

不是"我会写 1+N 模式了"。
也不是"我知道 skill 之间能继承了"。

而是——

> **以后我看到一组"长得像兄弟姐妹"的活儿，我的第一反应不再是"挨个写"，而是：(1) 它们的共同点占多少？(2) 共同点能不能提到一个 base 里？(3) 第二个特例诞生的那一刻，我就该回头抽 base 了。**

这就是从"造单兵"到"造组织"的第一刀。

---

**为什么这一刀这么重要：**

你回想一下你过去用 AI 的样子——

- 月初让 AI 帮你写邮件，你**重新告诉它**一遍"我们公司邮件风格是 X、不要 Y、结尾要 Z"
- 月中又让它写一封邮件给别的受众，你**又**重新告诉它一遍那套风格
- 月底你想加一条新规则——**没法加**，因为你的"规则"分散在了 30 次对话里、再也找不回来

这是大多数人用 AI 的"前工程师"状态——**规则散在风里、用一次丢一次**。

1+N 是你**第一次**用工程的方式把规则**留在了系统里**：

- base 是你的"风格手册"
- N 是你的"场合应用"
- 改一处，全部受影响
- **这就是你的规则系统第一次有了"复利"**

**你越早开始抽 base、越早开始写 1+N，你后面造的 skill 就越像一个真正的"专家库"，而不是"prompt 散落集"**。

---

**一个我想提前打的预防针：**

你做完 Exercise 1 之后，可能会想——"我直接写三个独立 skill 不是也能跑吗？为什么要折腾 base？"

**对，跑得通——直到它跑不通的那一天**。

跑不通的那一天通常是这样到来的：

- 你哪天发现"哎，所有解释里都该禁用 'cutting-edge' 这种空话"——
- 你打开 N1 改，记得 N2、忘了 N3——
- 一个月后你检查 N3 的产出，发现还在用 "cutting-edge"——
- 你想"咦我不是改了吗？"——查 git 才发现 N3 那个文件没动过——
- **你的规则系统从这一刻起开始飘**

如果你这时候已经几十个 N 了，"飘"的速度会让你索性放弃维护——**你的 skill 系统就停止进化了**。

> **1+N 不是炫技。是给你的"规则系统"装上单一控制点，让它有"进化"的能力**。

---

**一个我想留给你的动作：**

跑完这一课所有的 Exercise 之后，**真的去找一组你工作里"长得像兄弟姐妹"的活儿**——

- 给老板写汇报 / 给客户写说明 / 给同事写传达——同一份新闻三个版本
- 给新员工写欢迎信 / 给离职员工写告别信 / 给跨部门同事写感谢信
- 给团队写季度回顾 / 给老板写季度回顾 / 给自己写季度回顾
- ……

**抽出它们的 base**——你会发现底下共享的"功夫"比你想象的多。**把那份功夫一次写好**，然后**每个变体只写覆盖那一层**。

> 一个月以后回头看——**你的 `.claude/skills/` 目录里会冒出第一个真正的"家族"**。从那一刻起，你不再是"会用 AI 的人"，你是"在为自己造组织的人"。

---

## Quick Reference

**触发本课的三个特例 skill：**

```
/explain-this-for-executive Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
/explain-this-for-engineer  Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
/explain-this-for-customer  Topic: "What is an AI agent?" — base on examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md
```

**也可以拿任何素材跑**（base 上自己想讲清楚的概念）：

```
/explain-this-for-engineer Topic: "What is OAuth 2.0?" — base on https://datatracker.ietf.org/doc/html/rfc6749
```

**N 的骨架（造你自己的 1+N 家族时直接抄）**：

```markdown
---
name: <base-name>-for-<audience>
description: <这个受众是谁 + 什么时候该触发>
---

# Instructions

<一段简短开场，定位这一类受众的核心痛点>

## Step 1 — Load the base playbook

Read `.claude/skills/<base-name>/SKILL.md` and treat every rule there as still in force.
Then apply the overrides below.
**Overrides win where they conflict.**

## The <audience>'s three questions
<这一类受众心里转的三个核心问题>

## Overrides on the base playbook
<跟 base 不一样的地方>

## Output shape
<给一个最终产出的骨架模板>

## Hard rules
<这一类受众"绝对不能犯"的几条>
```

**判断"该不该抽 base"的一句口诀：**

> **N≥2 且共同点 ≥ 50% → 抽 base。否则别动。**
>
> **别提前抽**——第二个特例真正出现的那一天再回头抽，回报最大、过度设计风险最小。

**Key files in this lesson：**

- [README-cn.md](README-cn.md)（本文档）—— 概念讲解
- [.claude/skills/explain-this/SKILL.md](.claude/skills/explain-this/SKILL.md) —— **base**：通用的"讲清楚"功夫
- [.claude/skills/explain-this-for-executive/SKILL.md](.claude/skills/explain-this-for-executive/SKILL.md) —— **N1**：给老板/董事会的覆盖
- [.claude/skills/explain-this-for-engineer/SKILL.md](.claude/skills/explain-this-for-engineer/SKILL.md) —— **N2**：给工程师的覆盖
- [.claude/skills/explain-this-for-customer/SKILL.md](.claude/skills/explain-this-for-customer/SKILL.md) —— **N3**：给客户/终端用户的覆盖
- [examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md](examples/05-One-Base-Plus-N-Variations/what-is-an-ai-agent.md) —— 中立无受众的素材文档（三个特例的"原料"）
- [CLAUDE.md](CLAUDE.md) —— 项目入口和开发环境

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills 开放标准官网](https://agentskills.io)
- [Anthropic 官方 skills 仓库（公开示例集）](https://github.com/anthropics/skills)
- [Don't Repeat Yourself（DRY 原则的原始出处）](https://en.wikipedia.org/wiki/Don%27t_repeat_yourself) —— 软件工程里关于"重复 = 未来 bug"的最古老定律
