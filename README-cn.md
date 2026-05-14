# 06 - Skill 互相调用：让 skill 之间会「接力」

> 这一课，你要造的不是**一群独立的 skill**，而是**一条流水线**：多个 skill 平行排列，但**每个 skill 都"知道"自己的上下游是谁**——跑完自己这一棒之后，它会主动告诉用户"下一棒该交给谁"。skill 之间从「彼此互不知晓」走向「**接力配合**」。从今往后你的 `.claude/skills/` 不只是"工具箱"，开始变成**一个有协作流程的小团队**。

---

## Overview

我们先把这一课要解决的痛点摆在桌上。

> **有些事情，一个 skill 干不了——不是因为它能力不够，而是因为这件事天生就需要"多个视角轮流上场"**。
>
> **而你又不想让一个 skill 同时扮演 5 个角色——那会演成一锅粥**。

举一个**每个上班族都共情**的例子。

假设你有一个**还没想清楚的创业 idea**：你想做一个叫 **LunchPilot** 的小工具——每天 11:30 自动给上班族推荐 3 个午饭选项（结合心情、昨天吃了啥、本周身体状况、办公室周边 5 个街区），用户 30 秒选一个，AI 慢慢学你的口味。

你跟自己说："好像挺香的。" 然后呢？

**你需要找几种人聊一聊**：

- 找个**投资人**——会问你："这不就是 Yelp / 美团再裹一层 AI？护城河呢？复购率呢？"
- 找个**真实用户**——会说："我每天就那 3 家轮着吃，根本不焦虑啊。你这玩意儿要装在哪？我能不能不下载？"
- 找个**技术联创**——会皱眉："冷启动数据从哪来？模型推荐没数据等于瞎选。"
- 然后**自己再想一遍**——把这些质疑都吸收进来，写个 v2。

**这是一件单个 skill 干不了的事**——

- 你不能让一个 skill **同时**扮演 founder、VC、用户、技术联创——**人格会糊在一起**，VC 那种"逼问数字"的劲儿会被 founder 那种"激情布道"的劲儿稀释掉，**最后每个角色都讲得不像那个角色**。
- 你也不能让 4 个**互不知道彼此**的独立 skill 各自跑一遍——跑完 `/skeptical-investor` 之后，**它怎么知道下一棒该交给 `/end-user`？** 用户得自己记流程，**用错一次顺序、漏一棒，整个压力测试就废了**。

**这就是这一课的工具要解决的事**：让多个 skill **平行级别**地协作，**每个 skill 都知道自己的上下游是谁**。

**这一课的家族**：4 个角色 skill + 1 个共享的「项目状态文件」：

- [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md) ← **共享状态文件**（你的 idea 长什么样，写在这——LunchPilot 示例已经替你填好了一份）
- [/founder](.claude/skills/founder) ← 起草初版 pitch
- [/skeptical-investor](.claude/skills/skeptical-investor) ← 用投资人视角质疑
- [/end-user](.claude/skills/end-user) ← 用真实用户视角怀疑
- [/founder-revise](.claude/skills/founder-revise) ← 吸收所有反馈，写 v2

**你会亲眼看到**：跑完一个 skill 之后，**它自己会在末尾告诉你"接下来去跑 X"**。你不用记流程——**流程是写在每个 skill 自己心里的**。

**但这一课最值钱的不是"我会做流水线"** ——而是脑子里装上一双新眼睛：**任何一个"需要多角度才能想清楚"的事，第一反应是问"这件事的每一棒该由哪个 skill 跑？这些 skill 之间该怎么交接？"** 这一刀切下去，**你以后再也不会让一个 skill 扮 5 个角色**——你会**给每个角色一个独立的家**，让他们用流水线协作。这才是从"工具箱"走向"团队"的真正分界点。

---

## Learning Objectives

学完这一课，你能：

1. **看懂"水平协作 vs. 垂直继承"的区别**——05 课的 1+N 是**垂直**：一个 base 居高临下管 N 个特例，N 之间互相不打招呼。这一课的流水线是**水平**：多个 skill 在同一层级，但**前后有接力关系**。**两种模式各管一摊事，不互相替代**。
2. **建立"何时该把一件事拆给多个 skill 干"的判断**——一个 skill 一个核心人格、一个核心任务；**需要多种人格 / 多种视角 / 多个交接点的事，必须拆**。这一刀切得越早，你后面写 skill 越干净。
3. **掌握"共享状态文件"的设计**——`project-context.md` 不是 SKILL.md（不是规则），它是**项目当前状态**（数据）。所有 skill 都读它、有些 skill 写产物到旁边——**这就是 skill 之间"交换信息"的通道**。
4. **看懂 skill 怎么"知道"下游是谁**——靠**在 SKILL.md 里显式声明**："上游是 X，下游建议跑 Y"。这是"软调用"，**没有任何编程意义上的函数调用**——但 AI 跑完会自然地往下推。
5. **亲身体验"一个 idea 被四个视角轮番压力测试"**——你会拿 LunchPilot 这个例子（或者你自己的 idea）跑一遍完整流水线，**亲眼看到一个半生不熟的 idea 怎么在四轮里被打磨**。
6. **理解"为什么不能让一个 skill 扮 5 个角色"**——你会做一个**对照实验**：让一个 skill 同时扮所有角色，对比之下你会**实实在在感受到"角色糊在一起"的代价**。
7. **会自己往流水线里塞一个新角色**——加一个 `/technical-cofounder` 插在 `/founder` 和 `/founder-revise` 之间。**新角色只需要知道自己上下游是谁，整条流水线就重新连通**。

---

## What You'll Build / Experience

这一课的所有 skill 我们都为你**预先放好了**。你要做的事**比写代码更有价值**：

1. **填一份 `project-context.md`**——可以用我们准备好的 **LunchPilot** 示例，也可以**填你自己真实的 idea**（强烈推荐后者，这一课会**真的帮你压力测试一个你自己的想法**）。
2. **按顺序跑四个 skill**——`/founder` → `/skeptical-investor` → `/end-user` → `/founder-revise`。每跑完一个，你会看到它**主动建议下一棒**。
3. **读四份 SKILL.md**——感受每个 skill 怎么声明自己的上下游。这是你**日后写流水线 skill 的模板**。
4. **做一次"一个 skill 扮所有角色"对照实验**——你会**亲眼看见**单 skill 扮多角色时各个声音的力道被稀释了多少。
5. **自己往流水线里加一个 `/technical-cofounder`**——50 行就够。你会发现**加一棒**比"重做整条流水线"便宜一个数量级。
6. **训练"接力眼"**——开始在自己的工作里看出"这件事其实是个流水线"的模式。

---

## Key Concepts

### 1. 这一课和 05 课的关系：水平协作 vs. 垂直继承

我先把和 05 课的边界画清楚——这是这一课**最容易混淆**的地方。

**05 课的 1+N 是"垂直继承"**：

- 一个 base 居中，管着 N 个特例
- N 个特例之间**互相不知道彼此存在**
- 你跑 N1，不用知道 N2、N3 在哪
- **关系是单向的：N 读 base；base 不知道 N**

**06 课的流水线是"水平协作"**：

- 多个 skill 在**同一层级**——没有谁管谁
- 但**前后有接力关系**：A 跑完，B 接着跑，B 跑完，C 接着跑
- 每个 skill **明确知道**："我的上游是 X、下游是 Y"
- **关系是双向链式的：A → B → C → A'**

> **关键认知**：**1+N 解决"很多 skill 长得像"的问题；流水线解决"一件事需要多个 skill 接力"的问题**。这俩**互不替代**，**经常组合使用**——你的一条流水线里的每一棒，自身**也可能**是一个 1+N 家族里的一个特例。但今天我们先把"水平协作"这一刀切清楚。

> **类比**：05 课的 1+N 像"**总部 + 分店**"——总部定规则、各分店执行。**06 课的流水线像"**接力赛队伍**"——4 个跑步运动员，**没有谁是教练**，但**每个人都知道接力棒该交给谁**。前者管"规则一致性"，后者管"动作衔接"。

---

### 2. 为什么不让一个 skill 扮所有角色：人格糊化 与 视角衰减

你可能想："写 4 个 skill 太麻烦了，我让一个 skill **同时**扮 founder、VC、用户、技术联创，**让它自己分段讲**不就行了？"

**听起来省事，实际上是这一课最大的反面教材**。会发生 3 件事：

**(1) 人格糊化**——一个 skill 同时扮 4 个角色，**它会不自觉地"找平均"**。VC 那种"狠"和 founder 那种"暖"会**互相抵消**，**最后所有角色都讲得"差不多温和"**。**最该尖锐的地方变得圆滑**——压力测试就废了。

**(2) 视角衰减**——AI 在一段输出里写 4 个视角，**越往后越敷衍**。第一个角色（founder）写得最详细，到第 4 个（技术联创）经常只剩两三行。**这不是 AI 偷懒，是注意力本来就是有限资源**——一段输出里堆 4 个角色，每个角色平均分到的"思考预算"只有 1/4。

**(3) 上下文污染**——同一段对话里，founder 已经把 pitch 讲得天花乱坠了，**AI 接下来扮 VC 的时候，已经"被自己说服了一半"**——它会**不自觉地避开最尖锐的问题**。**最该被怀疑的部分被自己跳过了**。

> **拆分的本质不是"为了优雅"，而是"为了让每个角色都能 100% 投入自己的人格"**：
>
> - 一个 skill 一个核心人格 → AI 全力以赴扮那一个角色 → 那个角色讲出的话**完整、尖锐、有特色**
> - 多个 skill 各扮一个 → **彼此之间被"对话边界"隔开** → VC 不会被刚才 founder 的激情感染（因为它**就没看到** founder 的过程，只看到 pitch 这一份产物）

> **类比**：你公司开 brainstorming 会议。
>
> - **糟糕的做法**——让一个人同时扮"投资人 / 用户 / 技术 / 创始人"四个角色发言。这个人会**很温和**——因为他知道自己等会儿还得扮另一个角色，**不敢把投资人那个角色演太"凶"**，怕得罪自己等下要演的 founder。
> - **正常的做法**——找 4 个**不同的人**分别扮 4 个角色。**投资人那个人会真的发狠**——因为他不用为 founder 那个角色辩护。
>
> **这就是为什么压力测试一定要"分人"——不是为了好看，是为了让每个声音都尖锐**。

---

### 3. 共享状态文件：`project-context.md` 不是 base，是「项目当前状态」

到这里你可能会问："多个 skill 怎么交换信息？总不能每次都重新告诉它们我的 idea 是什么吧？"

**对，这就是 `project-context.md` 存在的理由**——但我先把它和 05 课的 base **划清边界**：

**05 课的 base SKILL.md：共享"规则"**

- 内容：how to explain（怎么讲清楚的通用原则）
- 谁写：你（设计 skill 的人）
- 谁读：所有 N 在跑的时候读
- 性质：**规则**——告诉 AI "**怎么做**"

**06 课的 `project-context.md`：共享"状态"**

- 内容：what the project is（你的 idea 长什么样、目标用户是谁、当前阶段、想测试啥）
- 谁写：**用户**（也就是你）—— 在开跑前手工填一份
- 谁读：所有四个 skill 都读它
- 性质：**数据**——告诉 AI "**做的对象是什么**"

> **一刀切的区分**：base 是"**怎么做的脚本**"；project-context 是"**做的对象的资料**"。两者都"共享"，但共享的东西**性质完全不同**。

**`project-context.md` 长什么样？** 看这一课里我们替你填好的示例 [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md)：

```markdown
# Project Context: LunchPilot

## The idea (one paragraph)

A daily AI lunch recommender for office workers. Every day at 11:30,
it pushes 3 lunch options based on: today's mood, yesterday's lunch
(no repeats), this week's body signal (light/heavy), and a 5-block
radius from your office. You pick one in 30 seconds; the AI learns.

## Target user
- Urban office workers, ages 25–40
- Eat out for lunch 3–5 days a week
- "Decision fatigue" — 5–15 min daily on what to eat

## Current stage
Idea-stage. No code, no users. Just a hunch.

## What I want feedback on
- Is "lunch decision fatigue" a real pain — or am I overthinking it?
- Does AI add value, or is this just a fancier Yelp?
- What's the moat? Why won't Yelp/美团 add this in a week?
```

**注意三件事**：

1. **结构简单**——一段 idea 描述、目标用户、阶段、想测什么。**没有什么神秘格式**。
2. **不是 SKILL.md**——它是一份普通的 markdown 数据文件。
3. **每个 skill 在跑的时候都会先读它**——这样**所有角色都基于同一份事实工作**，不会"founder 讲的是 A 版本，VC 评论的是 B 版本"。

**`project-context.md` 还承担第二个职责：装产物**

随着流水线推进，会有新文件落到旁边：

- `/founder` 跑完 → `pitch-v1.md`
- `/skeptical-investor` 跑完 → `investor-critique.md`
- `/end-user` 跑完 → `user-reaction.md`
- `/founder-revise` 跑完 → `pitch-v2.md`

**下游 skill 读上游的产物文件**——这就是"接力棒"的具体形态。**没有什么神秘的"调用"——就是读文件**。

> **关键认知**：**skill 之间的协作，本质是"共用同一个文件夹"**——所有 skill 都读 `project-context.md`，前面的 skill 把产物写到旁边的文件里，后面的 skill 读那些产物。**没有 function call，没有 API，只有"文件即接力棒"**。
>
> 这种**朴素到不像工程**的设计反而是优点——**所有交接都肉眼可见**，你哪一步出问题，去看那个文件就完了。

---

### 4. skill 怎么"知道"下游：在 SKILL.md 里显式声明上下游

这是这一课**技术层面最关键的一节**。

> **Claude Code 里 skill 之间没有"函数调用"。一个 skill"调用"另一个 skill，靠的是在自己的 SKILL.md 末尾"显式建议用户"**：跑完我之后，请跑 X。

打开 [.claude/skills/founder/SKILL.md](.claude/skills/founder/SKILL.md)，看末尾会有一段：

```markdown
## Pipeline position

**Upstream:** None (this is the entry point).
**Reads:** project-context.md
**Writes:** pitch-v1.md

## Downstream skills

After completing the pitch, suggest the user run these next, in order:
1. /skeptical-investor — to stress-test the business logic
2. /end-user — to stress-test the user value
3. /founder-revise — once both critiques are in
```

`/skeptical-investor` 末尾会有类似的一段：

```markdown
## Pipeline position

**Upstream:** /founder (must have produced pitch-v1.md first)
**Reads:** project-context.md, pitch-v1.md
**Writes:** investor-critique.md

## Downstream

After writing your critique, suggest the user run /end-user next
(if not done), or /founder-revise (if all critiques are collected).
```

**这两段做了 3 件事**：

1. **把"位置"写清楚**——上游是谁、下游是谁、自己读什么文件、自己写什么文件
2. **让 AI 在跑完之后主动建议下一棒**——用户不用记流程，**AI 自己会说"接下来你该跑 X"**
3. **让人类一眼能看懂这条流水线长什么样**——读完一份 SKILL.md，**你就知道这一棒站在哪儿**

> **关键认知**：这种"调用"是**软调用 / 显式建议**——AI 跑完会**告诉用户**下一步该跑什么，但**不是 AI 自己去调下一个 skill**。
>
> **这种"软调用"对初学者最友好**：没有黑魔法、没有"AI 偷偷 invoke 别的 skill"。**用户始终知道现在在跑哪个 skill，下一个会跑哪个**。**所有控制权在用户手里**。

> **类比**：你去办护照。
>
> - 第 1 个窗口（填表）——办完之后**柜员告诉你**："请到 3 号窗口拍照。"
> - 第 3 个窗口（拍照）——办完之后**柜员告诉你**："请到 5 号窗口缴费。"
> - 第 5 个窗口（缴费）——办完之后**柜员告诉你**："请到 7 号窗口领回执。"
>
> **每个窗口的柜员都知道下一站是哪儿**——但**不是柜员领你过去**，是**告诉你**该去哪儿。**这就是 skill 之间的"软调用"**——每个 skill 跑完会在末尾说"下一棒该跑哪个"，但**用户自己跑下一棒**。

---

### 5. 真正的杀手锏：每一棒都能独立改、单独跑

到这里你可能想：哦，所以这一课就是"教 AI 按顺序跑几个 skill"嘛。

**不，流水线模式真正的力量在后面这两点——**

#### (a) 每一棒可以独立改、单独跑

某天你觉得 `/skeptical-investor` 的质疑不够狠——**你只改它一个文件**，其他三个 skill **一字不动**，整条流水线照样跑。

如果你写的是"一个 skill 扮 4 个角色的怪物"——**你改 VC 那段时，可能会不小心动到 founder 那段**——**整段 prompt 就是一个黑洞**，每次修改都得**重新跑完整条流水线才知道有没有副作用**。

> **拆开 = 每一棒成为可独立维护的单元**。这是软件工程里**模块化**的本质——**单点修改不影响全局**。

#### (b) 每一棒可以**单独**被复用

`/skeptical-investor` 不只能用在 LunchPilot 上——**任何一个你想压力测试的 idea**，把 `project-context.md` 换成新的，**它都能跑**。**这一棒成为了一个"可拆即用"的零件**。

如果你写的是一个"整体怪物 skill"——**它只能跑完整条流水线**。你想单独让 VC 来骂一下别的 idea？**做不到**——VC 那段被锁死在那个怪物里。

> **拆开 = 每一棒成为可独立复用的零件**。这一点你日后会越来越爱——**你的 skill 库里慢慢长出一些"角色零件"**：投资人、用户、技术联创、销售、法务……**下一次有新 idea**，你可以挑选其中几个组合成新流水线，**而不是重写**。

> **类比**：餐厅厨房。
>
> - **一个厨师从买菜到摆盘全包**——任何一步出问题，**整道菜重来**；这个厨师只能服务这一道菜，**别的菜上不了他这条线**。
> - **流水线厨房：买菜、切配、炒制、摆盘各一个岗位**——切配的人切错了，**炒制的人能立刻发现并要求重切**（每一步可独立调试）；今天切配的人**还能去隔壁线帮切别的菜**（每一步可独立复用）。
>
> **拆开是为了让每个岗位都"专、可换、可复用"**。这是从"个体户"走向"现代化生产"的根本一刀。

---

### 6. 反方向的智慧：什么时候**别**用流水线

任何模式用错了都比不用还糟。流水线也一样。

**不适合流水线的场景**：

- **任务本身不需要多视角 / 多角色**——比如"翻译一段话"、"总结一篇文章"——**单 skill 干完就行**，硬拆成流水线是过度设计。
- **顺序不稳定 / 经常跳步**——流水线适合"A → B → C 大概率按这个顺序"。如果**经常 A 完了直接跳到 C，或者 B 完了要回到 A**，你需要的是"协调者模式"（后续课程会讲），不是单纯的线性流水线。
- **每一棒的输入完全不依赖前一棒的产物**——如果 B 跑的时候**根本不需要看 A 的输出**，那 A 和 B **就不是流水线关系**——他们是**两个独立任务**，应该是两个互不知道的独立 skill。

**流水线最容易写错的地方**：

- **共享状态文件长成怪物**——一开始 `project-context.md` 是干净的 4-5 段，慢慢你想"这个也加进去吧、那个也加进去吧"——**变成 50 段的怪物**。**症状**：每个 skill 都读它，但每个 skill 都**只用其中一小部分**——信息浪费。**修法**：把"每个 skill 都需要的"放 `project-context.md`，把"只有某一棒需要的"放那一棒自己的产物文件里。
- **下游"假装读"了上游**——下游的 SKILL.md 说"读 pitch-v1.md"，但实际上 AI 没仔细读，跑完的产物**根本没引用 pitch-v1 的具体内容**。**症状**：你换一个完全不同的 pitch-v1，VC 的质疑居然差不多。**修法**：在 SKILL.md 里**强制** VC 在产物里引用 pitch-v1 的至少 2 个具体段落。
- **每一棒都"想多管闲事"**——VC 在质疑里顺便把 pitch 重写了一遍。**症状**：VC 越界做了 founder-revise 的活。**修法**：在 VC 的 SKILL.md 里写**硬规则**："**不要重写 pitch**，只输出质疑。"

> **一句口诀**：**"多视角 / 多角色 / 有交接 → 流水线。否则单 skill 干完拉倒。"**

---

### 7. 解剖一遍：这一课流水线的「骨架」

把这一课的 4 个 SKILL.md **当成模板**记住——

```
.claude/skills/
├── founder/SKILL.md              ← 入口：起草 pitch
├── skeptical-investor/SKILL.md   ← 第一棒质疑：商业逻辑
├── end-user/SKILL.md             ← 第二棒质疑：用户价值
└── founder-revise/SKILL.md       ← 终点：吸收质疑，写 v2
```

**每个 SKILL.md 必须包含的"流水线声明"模块**：

```markdown
---
name: <skill-name>
description: <这个 skill 在流水线里扮演什么角色 + 触发条件>
---

# Instructions

<这个角色的核心人格描述：他是谁、看世界的角度、说话的风格>

## Pipeline position

**Upstream:** <上游是哪个 skill>（必须先跑过，因为这一棒读它的产物）
**Reads:**    <这一棒在跑的时候读哪些文件>
**Writes:**   <这一棒跑完之后产出哪个文件>

## Step 1 — Read inputs

1. Read `project-context.md`
2. Read `<上游产物.md>`

## Step 2 — Do the work

<这个角色应该做什么、不应该做什么的具体指令>

## Step 3 — Write output

Write your output to `<your-output.md>` with this structure:
<给一个产物的骨架>

## Downstream skills

After completing, suggest the user run these next:
- /<next-skill> — <为什么是下一棒>
```

**这个骨架可以原样搬到你自己的流水线里**——不管你做的是"压力测试小队"、"内容工厂"、"客户支持流程"。

---

## Exercises

### Exercise 1：跑一遍完整的"产品压力测试"流水线

> **目标**：亲眼看一个半生不熟的 idea 在四轮压力测试里被打磨成 v2。

#### What to do

1. **打开 `examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md`**——这是我们替你填好的示例上下文（LunchPilot 的产品 idea）。**先读一遍**，确保你大概知道这是个啥 idea。

2. **跑 `/founder`**：

   ```
   /founder examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **观察**：
   - 它会读 `project-context.md`，写一份 `pitch-v1.md` 到那个文件夹里
   - **跑完末尾**——它会**主动告诉你**"下一棒请跑 /skeptical-investor"
   - **打开 `pitch-v1.md`**——感受 founder 那种"卖愿景"的语气

3. **跑 `/skeptical-investor`**：

   ```
   /skeptical-investor examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **观察**：
   - 它会读 `project-context.md` **和** `pitch-v1.md`，写 `investor-critique.md`
   - **打开 `investor-critique.md`**——感受 VC 那种"狠"和"算账"的劲儿
   - **末尾**——它会建议你接下来跑 `/end-user`

4. **跑 `/end-user`**：

   ```
   /end-user examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **观察**：
   - 它读 `project-context.md` + `pitch-v1.md`（**不读 VC 的质疑**——因为用户视角应该独立于投资人视角）
   - 写 `user-reaction.md`——一种"完全从生活出发"的怀疑
   - **末尾**——建议你跑 `/founder-revise`

5. **跑 `/founder-revise`**：

   ```
   /founder-revise examples/06-Skills-That-Call-Each-Other/lunchpilot
   ```

   **观察**：
   - 它读**所有**之前的文件：`project-context.md`、`pitch-v1.md`、`investor-critique.md`、`user-reaction.md`
   - 写出 `pitch-v2.md`——**把质疑吸收进来的新版本**
   - **打开 `pitch-v2.md` 和 `pitch-v1.md` 并排对比**——感受这一刻：**"一段话被压力测试成了一段经得起挑战的 pitch"**。

#### What you'll notice

- **每个 skill 跑完，都自己告诉你下一棒**——你**没有记流程**，流程自己往前走。
- **每个角色都"完整地是自己"**——VC 是真的 VC（数字、护城河、退出），用户是真的用户（"我能不能不下载"），他们**没有互相敷衍**。
- **v2 和 v1 摆在一起，你能一眼看到差异**——v1 是激情布道，v2 多了对真实质疑的回应。**这就是流水线创造的价值**。

#### Key insight

> **你刚才看到了一件**单个 skill 做不到的事**——一个 idea 被四个独立人格轮番审视，最后产出一个**比四个人独立工作之和还多**的东西。**这不是"加法"，是"乘法"**。从今往后你写 skill 的时候，第一反应不再只是"我要造一个会做 X 的 skill"，而是问"X 这件事**需要几种视角**？需要几棒才能跑完？"

---

### Exercise 2：用流水线压力测试**你自己**的真实 idea

> **目标**：让这一课不只是练手——**真的帮你想清楚一个你心里有的想法**。

#### What to do

1. **想一个你自己的 idea**——不必是创业 idea，**任何一个"我有个想法，但还没想清楚"的东西都可以**：
   - 一个想做的副业
   - 一个想推动的工作流程改革
   - 一个想给家人提议的事（搬家、换学校、买房）
   - 一个想写的文章主题

2. **新建一个文件夹**：

   ```bash
   mkdir -p ~/Documents/my-pitch
   ```

3. **填一份你自己的 `project-context.md`**——参考 LunchPilot 的格式：

   - `## The idea`——一段话讲清楚你想做啥
   - `## Target user`——谁会用 / 谁会被影响
   - `## Current stage`——现在在哪一步
   - `## What I want feedback on`——你最想被压力测试的 3 个点

4. **按顺序跑 4 个 skill**：

   ```
   /founder ~/Documents/my-pitch
   /skeptical-investor ~/Documents/my-pitch
   /end-user ~/Documents/my-pitch
   /founder-revise ~/Documents/my-pitch
   ```

5. **读 `pitch-v2.md`**——**老实问自己**：里面的质疑你之前自己想过吗？v2 是不是比你最初的想法更扎实？

#### What you'll notice

- **这一刻这一课从"练习"变成"工具"**——你不是在演练，你是在真的给自己做一次 brainstorming。
- **80% 的人会发现 VC 或者用户问出了**他自己一直回避的问题**——那个问题**之前在你心里飘了很久但没成形**。
- **你会想再跑一遍**——把 v2 拿去再做一轮压力测试，得到 v3。**这就是为什么流水线值得做**。

#### Key insight

> **流水线最值钱的瞬间，不是你看技术多酷——是你**真的被自己造的 skill 帮到了**。当这件事发生过一次，你以后写 skill 的态度会彻底变——你会**为了自己造**，而不是"练一下"造。**那一刻就是你从"用 AI 的人"走向"为自己造 AI 团队的人"的真正分水岭**。

---

### Exercise 3：往流水线里塞一个新角色 `/technical-cofounder`

> **目标**：体验"加一棒比重做整条线便宜得多"。

#### What to do

1. **想清楚 `/technical-cofounder` 该插在哪儿**——
   - **插在 `/founder` 和 `/skeptical-investor` 之间？** 不合适——技术联创应该看着 pitch 给出技术可行性反馈，**但 VC 不需要等技术联创讲完**。
   - **插在 `/end-user` 和 `/founder-revise` 之间？** 合适——**这样 founder-revise 时能同时吸收"商业 + 用户 + 技术"三方反馈**。

   **决定：插在 `/end-user` 之后、`/founder-revise` 之前**。

2. **新建目录、写 SKILL.md**：

   ```bash
   mkdir -p .claude/skills/technical-cofounder
   ```

   **参照 `/skeptical-investor` 的骨架**，只写这几件事：

   - **frontmatter**：name + description（什么时候触发这个 skill）
   - **角色描述**：一个有 8 年经验的技术联创，关心冷启动数据、模型可行性、3 个月内能不能上线 MVP、技术债
   - **Pipeline position**：
     - Upstream: `/end-user`（必须先跑过）
     - Reads: `project-context.md`、`pitch-v1.md`
     - Writes: `tech-critique.md`
   - **Step 1-2-3**：读哪些文件 / 做什么 / 写到哪儿
   - **Downstream**：建议下一棒跑 `/founder-revise`

3. **同时改两个邻居的 SKILL.md**——这是流水线模式的"代价"：

   - **`/end-user/SKILL.md`** 的"Downstream skills"那一段：把建议从 `/founder-revise` 改成 `/technical-cofounder`
   - **`/founder-revise/SKILL.md`** 的"Reads" 那一段：加上 `tech-critique.md`；并在指令里说"把技术联创的反馈也吸收进 v2"

4. **跑一遍新流水线**（重新用 LunchPilot 或你自己的 idea）：

   ```
   /founder ...
   /skeptical-investor ...
   /end-user ...
   /technical-cofounder ...     ← 新加的
   /founder-revise ...
   ```

5. **对比 v2**——这次的 v2 比 Exercise 1 那次的 v2 **多了对技术可行性的回应**。

#### What you'll notice

- 你新写了**50–80 行的 SKILL.md**——就给流水线加了一棒。
- 你**没动 founder、investor、end-user 那三个 skill 的核心内容**——只动了两个邻居的"上下游声明"。**这就是"局部修改"的好处**。
- 如果你写的是"一个 skill 扮 4 个角色的怪物"——**加一个技术联创视角**，你得**改那个怪物 skill 的核心 prompt**——**风险高得多**。

#### Key insight

> **加一棒的代价 = 写一个新 SKILL.md + 改两个邻居的上下游声明**——这是 O(1) 的开销，**不管你的流水线有多长**。
>
> **以后你的工作里，凡是"再加一个视角 / 再加一个步骤"的需求**，第一反应就该是："**新写一棒、改两个邻居就够，不要重做整条线**"。

---

## Reflection: What Did We Learn?

把这一课压成几句话：

- **流水线模式**：多个 skill **平行级别**协作，**每个 skill 知道自己的上下游**。跑完一棒，AI 自己建议下一棒——用户不用记流程。
- **和 1+N 的边界**：1+N 是"垂直继承"（共享规则）；流水线是"水平协作"（共享上下文 + 接力交接）。**两者不替代，可以组合**。
- **为什么必须拆开**：一个 skill 扮多角色 = 人格糊化 + 视角衰减 + 上下文污染。**拆开 = 让每个角色 100% 投入自己的人格**。
- **怎么"调用"**：没有函数调用，**在 SKILL.md 里显式声明上下游 + AI 跑完建议用户跑下一棒**。**软调用，控制权在用户**。
- **共享什么、怎么共享**：共享一个**项目状态文件**（`project-context.md`）——所有 skill 都读它；**前一棒的产物落到旁边的文件，后一棒读那个文件**。**文件即接力棒**。
- **杠杆在哪**：每一棒**可独立维护**、**可独立复用**——加一棒只需要 50 行，**不要重做整条线**。

---

## Mentor's Note

**这一课我私心最想让你带走的——**

不是"我会写流水线 skill 了"。
也不是"我知道 skill 之间能接力了"。

而是——

> **以后我看到一件**需要多种视角才能想清楚**的事，我的第一反应不再是"让一个 AI 给我讲讲"——而是：(1) 这件事**需要几种人格**？(2) 这些人格**有先后顺序吗**？(3) **每个人格写成一个独立的 skill，让他们接力跑**。**别让一个 AI 一肩挑——让一支团队轮流上**。**

这是从"用 AI 工具"走向"造 AI 团队"的第一刀。

---

**为什么这一刀这么重要：**

你回想一下你过去问 AI 的样子——

- "帮我评估一下这个 idea"——AI 给你一段**"四不像"的分析**：有点像 VC、有点像用户、有点像技术——**但每一面都没讲透**
- "再帮我用 VC 视角分析一遍"——AI 再写一遍，**但它脑子里还残留着上一段的语气**，VC 不够狠
- "再用用户视角分析"——同上，**用户也不够"接地气"**
- 三轮之后你**自己**得手工把三段融合起来，**累、还容易漏**

**这是大多数人用 AI 的"前流水线"状态**——**让一个通才同时扮所有专家**，结果**所有专家都演得稀松**。

流水线是你**第一次**让 AI 真正变成一支团队：

- 每个角色有自己**独立的 SKILL.md**——人格不被稀释
- 每个角色**只看自己该看的输入**——视角不被污染
- 跑完之后**自己往下传**——你不用当流程管家
- **改一个角色不影响其他角色**——可维护、可复用

**你越早开始这样想，你的 AI 用法就越早从"找个智囊"升级为"养一只团队"**。

---

**一个我想提前打的预防针：**

你做完 Exercise 1 之后，可能会想——**"那我以后所有事都拆成流水线吧"**。

**不要**。**模式有它的代价**。

流水线的代价是**"协调成本"**：

- 你要设计 `project-context.md` 的格式
- 你要决定哪些产物文件落在哪里
- 你要给每个 skill 写上下游声明
- 用户跑流水线时**要按顺序跑 N 次**

**只有当任务真的"需要多视角 + 有先后顺序"时，这些代价才值得**。**如果一个 skill 一次就能干完——别拆**。

**判断口诀**（再重复一遍）：**"多视角 / 多角色 / 有交接 → 流水线。否则单 skill 干完拉倒。"**

---

**一个我想留给你的动作：**

跑完这一课所有的 Exercise 之后，**真的去找一件你工作里"需要多视角才能想清楚"的事**——

- 一个**重大决定**（要不要换工作 / 要不要搬家 / 要不要创业）
- 一份**需要多次评审**的提案（季度规划、产品方案、营销 campaign）
- 一个**多角色都有意见**的方案（家庭聚餐安排、装修选择、孩子学校）
- ……

**把它写成 `project-context.md`，造 3-4 个对应角色 skill 跑一遍**——你会发现**你心里那些"还没敢面对的问题"被一一逼出来了**。

> **一个月以后回头看**——**你的 `.claude/skills/` 里第一个真正的"团队"诞生了**。从那一刻起，你不再是"会用 AI 的人"——你是**"为自己造了一支 AI 团队，并且让他们替你想问题"的人**。

---

## Quick Reference

**这一课流水线触发顺序：**

```
/founder examples/06-Skills-That-Call-Each-Other/lunchpilot
/skeptical-investor examples/06-Skills-That-Call-Each-Other/lunchpilot
/end-user examples/06-Skills-That-Call-Each-Other/lunchpilot
/founder-revise examples/06-Skills-That-Call-Each-Other/lunchpilot
```

**也可以拿自己的 idea 跑**（在任意目录下放一份 `project-context.md`）：

```
/founder ~/Documents/my-pitch
/skeptical-investor ~/Documents/my-pitch
/end-user ~/Documents/my-pitch
/founder-revise ~/Documents/my-pitch
```

**流水线 skill 的骨架（造你自己的流水线时直接抄）：**

```markdown
---
name: <skill-name>
description: <这个 skill 在流水线里扮演什么角色 + 触发条件>
---

# Instructions

<这个角色的核心人格——一段描述：他是谁、看世界的角度、语气>

## Pipeline position

**Upstream:** <上游 skill>
**Reads:**    project-context.md, <上游产物.md>
**Writes:**   <your-output.md>

## Step 1 — Read inputs
1. Read project-context.md
2. Read <upstream-output.md>

## Step 2 — Do the work
<具体指令：做什么、不做什么>

## Step 3 — Write output
Write to <your-output.md> with this structure:
<产物骨架>

## Downstream skills

After completing, suggest the user run:
- /<next-skill> — <为什么>
```

**判断"该不该拆成流水线"的一句口诀：**

> **多视角 / 多角色 / 有交接 → 流水线。**
>
> **单视角 / 单角色 / 一次能干完 → 单 skill 拉倒。**

**Key files in this lesson：**

- [README-cn.md](README-cn.md)（本文档）—— 概念讲解
- [.claude/skills/founder/SKILL.md](.claude/skills/founder/SKILL.md) —— **第 1 棒**：起草初版 pitch
- [.claude/skills/skeptical-investor/SKILL.md](.claude/skills/skeptical-investor/SKILL.md) —— **第 2 棒**：投资人视角质疑
- [.claude/skills/end-user/SKILL.md](.claude/skills/end-user/SKILL.md) —— **第 3 棒**：用户视角怀疑
- [.claude/skills/founder-revise/SKILL.md](.claude/skills/founder-revise/SKILL.md) —— **第 4 棒**：吸收质疑写 v2
- [examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md](examples/06-Skills-That-Call-Each-Other/lunchpilot/project-context.md) —— LunchPilot 示例上下文
- [CLAUDE.md](CLAUDE.md) —— 项目入口和开发环境

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills 开放标准官网](https://agentskills.io)
- [Anthropic 官方 skills 仓库（公开示例集）](https://github.com/anthropics/skills)
- [Unix philosophy: Do one thing and do it well](https://en.wikipedia.org/wiki/Unix_philosophy) —— "每个程序做一件事，做好它，并能与别的程序协作"——流水线模式的精神源头
