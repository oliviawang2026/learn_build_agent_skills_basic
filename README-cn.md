# 04 - Skill + 脚本：给 AI 配一个"会算数的助手"

> 这一课，你要造的 skill **不再只靠 AI 一张嘴**——它会**捎上一段 Python 脚本**。skill 内部由 AI 和脚本**分工合作**：AI 做语义判断和创意表达，脚本做精确的计算和稳定的聚合。这是从"会用 AI"迈向"工程师式地用 AI"的关键一步。

---

## Overview

我们先把这一课要解决的痛点摆在桌上：

> **AI 擅长判断，但不擅长精确算数。Regex 擅长精确，但不擅长理解人话。这两件事**单拿一个**都干不好的活儿，**合起来**就能干漂亮。**

举个**人人都有**的例子。

你过去几个月看了一些电影、剧、纪录片，按习惯随手写了点笔记——12 个文件，散落在 `~/Documents/watchlog/` 里。**这些笔记长得**完全不一样：

- 有的标题在文件名里（`2025-01-saltburn.md`），有的标题只在正文标题里
- 有的评分写"★★★★ (4/5)"，有的写"8/10"，有的就一句"看得我哭了"
- 有的标了日期（"Sat Jan 18"），有的写"上周六"，有的没写
- 有的一个文件讲一部，有的一个文件讲三部（"这周看了三个"）
- 有的看完了，有的"20 分钟弃了"（DNF），有的是回看（"第三次"）

现在你想知道一些**很自然的问题**：

- 我这几个月一共看了多少？
- 我打过 8 分以上的都是什么类型？
- 我自己嘴上说爱悬疑片，但实际上**打高分的都不是悬疑**？这种"想象的偏好 vs. 实际的偏好"对不对得上？
- 哪些题材是我只接触过一两次但**都打了高分**——也就是我"应该多探索"的方向？

**这件事如果让 AI 一个人干**：它会**做对前半段**（从这些乱七八糟的笔记里提取出"标题/评分/类型/主题"），然后**在后半段栽跟头**——12 部片按 genre 求平均分，它**几乎必然算错**。不是它笨，是 LLM 做多步加权聚合的稳定性差。

**这件事如果让 Python 一个人干**：脚本能稳定地算平均、排序、找模式，**但前半段就过不了**——"★★★★"等于多少分？"看了 20 分钟就关了"算不算 DNF？"看得我哭了"是 9 分还是 7 分？regex 写不出来这些。

**这一课的工具就是把它们粘起来**：一个叫 [/watchlog-insights](.claude/skills/watchlog-insights) 的 skill——**AI 把散文翻译成结构化记录，Python 脚本做精确聚合，AI 再把数字翻译回人话报告**。三明治结构，每一层都做它擅长的。

---

## Learning Objectives

学完这一课，你能：

1. **理解"AI + 脚本"的本质分工**——AI 干语义、判断、表达；脚本干精确、稳定、确定性。**单一方都做不好的事，合起来就能做好**。
2. **看懂"AI 三明治"结构**——AI 把模糊输入变结构化 → 脚本聚合 → AI 把数字变叙事。这是工程师式 skill 的标配。
3. **亲手跑一次完整的三明治**——用 [/watchlog-insights](.claude/skills/watchlog-insights) 分析仓库里的示例笔记，看完整流程是怎么跑起来的。
4. **亲身验证"AI 算数会飘"**——你会做一个**对照实验**：让 AI **不用脚本**直接算同一份数据，**看它怎么错**。这种"切肤之痛"是这一课最值钱的瞬间。
5. **理解为什么脚本"不进 context"反而是优势**——脚本的源代码不消耗 token，只有 stdout 进。这让 skill 可以**带着任意复杂的代码**，又**几乎不付 context 代价**。
6. **建立"工程师式判断"的雏形**——以后遇到一个新需求，你第一反应不再是"我让 AI 干"，而是"**这件事哪一部分该让 AI，哪一部分该让脚本**"。

---

## What You'll Build / Experience

这一课的代码我们都为你**预先放好了**——你不用自己手撸 Python。你要做的事**比写代码更有价值**：

1. **跑一遍 [/watchlog-insights](.claude/skills/watchlog-insights)**——用仓库里的示例笔记 [examples/04-Skill-Plus-Python-Script/watchlog](examples/04-Skill-Plus-Python-Script/watchlog)（12 份故意做成格式不一的观影笔记），亲眼看 AI → 脚本 → AI 的完整流程。
2. **做一次"反演示"**——让 Claude **不用脚本**直接算同一份数据的某个聚合（比如"按 genre 求平均分"），把它的答案存下来，再和脚本的输出**对一下**。**99% 你会发现它错了至少一处**——这一刻你就懂为什么要脚本了。
3. **读 SKILL.md 和 analyze.py**——感受一个"AI + 脚本"型 skill 的骨架长什么样。这是你**日后造同类 skill 的模板**。
4. **训练"分工的眼睛"**——开始看出自己生活/工作里哪些事是"该让脚本干"的、哪些是"该让 AI 干"的。

---

## Key Concepts

### 1. AI 做不好什么 / 脚本做不好什么

我们先把这两边的盲区**摆开**——

**AI（大语言模型）做不好的事：**

- **精确算术**——12 个数字按某个 key 分组求平均，AI 会**算错或漏算**。不是它笨，是 LLM 的本质是"接着上下文最像的下一个 token 是什么"，**不是**"执行确定性的运算"。
- **稳定可重复**——同样的输入，AI 下一次跑可能给出**略有不同**的结果。这对**报告型**输出没关系，但对**数字**很要命。
- **大规模遍历**——你给它 200 个文件让它一个一个数过去，它会"忘记"中间几个。它的注意力是有限的。

**脚本（Python/regex）做不好的事：**

- **理解变体**——"★★★★"、"8/10"、"看得我哭了"、"年度最佳"都是"高分"——regex 怎么写？写 50 行也写不全。
- **语义推断**——"看了 20 分钟就关了"≈ DNF；长篇赞美的散文 ≈ 高分；"和老婆一起看"和"with E" 是同一类——这些**没有写在字面上**，需要**理解**才能提取。
- **容忍噪声**——一份笔记里突然冒出来一段"今天 Trader Joe's 关门了好烦"，脚本不知道**这段要忽略**；AI 能。

> **类比**：你要装修家里的水电——
>
> - 你**不会**让水电工写设计方案（他擅长执行，不擅长设计）。
> - 你**也不会**让设计师亲自接水管（他擅长想，不擅长精准操作）。
> - 你**雇两个人**，分工合作。
>
> AI + 脚本就是这个分工。**强行让一边干两边的活，最后两边都不及格**。

---

### 2. "AI 三明治"：这一课的核心结构

我们这一课的 skill 内部，**三明治**结构非常工整：

```
散文笔记（杂乱）
        ↓
┌───────────────────────────────┐
│ 第一层：AI 提取                 │   ← AI 强项：语义、变体、推断
│ 散文 → 结构化 JSON 记录         │
└───────────────────────────────┘
        ↓
   /tmp/watchlog_extracted.jsonl
        ↓
┌───────────────────────────────┐
│ 第二层：Python 脚本聚合          │   ← 脚本强项：算术、稳定、确定
│ JSONL → 统计 JSON              │
└───────────────────────────────┘
        ↓
   汇总数据 (JSON)
        ↓
┌───────────────────────────────┐
│ 第三层：AI 解读                 │   ← AI 强项：洞察、表达、推荐
│ 数据 → 人话报告                 │
└───────────────────────────────┘
        ↓
   你的观影品味画像（叙事文档）
```

**每一层为什么是它**：

- **第一层只能是 AI**——12 份笔记每份都不一样，没有任何 regex 能稳定提取。
- **第二层只能是脚本**——一旦数据被规整成 JSONL，剩下的活就是"分组、求和、排序、阈值筛选"——脚本一秒做完且**结果稳定**。
- **第三层只能是 AI**——把"drama 平均分 8.1、thriller 平均分 6.7"翻译成"你嘴上说爱悬疑，但你的口味实际上在文艺剧情这边"——**这是表达，不是计算**。

> **这就是"AI 三明治"**：模糊 → 结构化 → 模糊。**两片面包是 AI，中间那片牛肉是脚本**。

---

### 3. 解剖 [/watchlog-insights](.claude/skills/watchlog-insights)：一个三明治 skill 长什么样

打开两个文件对比着看：

- [.claude/skills/watchlog-insights/SKILL.md](.claude/skills/watchlog-insights/SKILL.md)
- [.claude/skills/watchlog-insights/scripts/analyze.py](.claude/skills/watchlog-insights/scripts/analyze.py)

你会注意到几件事：

1. **SKILL.md 里清楚地标注着 Phase 1 / Phase 2 / Phase 3**——告诉 AI "你只负责这两层，中间那层是脚本干的，别越界"。
2. **SKILL.md 给了"提取字段"的清晰 schema**——`title / year / kind / watched_at / rating / finished / rewatch / who_with / genres / themes`，**每个字段还给了变体的归一化规则**（"★★★★" → 8，"DNF after 25 min" → null）。这个 schema 就是"AI 和脚本之间的合同"——AI 输出必须符合这份合同，脚本才能正确处理。
3. **SKILL.md 明确写着 "Never compute aggregates yourself"**——这一条非常关键。如果不写，AI 经常会"好心地"把算术也包办了——然后**算错**。这条规则**强制 AI 把算术让给脚本**。
4. **analyze.py 只做一件事**：读 JSONL → 输出 JSON 到 stdout。**没有 IO 副作用、没有打印日志、没有问 AI 问题**——纯粹的 `输入 → 输出`。这种纯函数的形态让脚本极其稳定、极其可测试。

整个 skill 加起来 ~300 行（SKILL.md 113 + analyze.py 182），**已经够完整跑起来了**。

---

### 4. 关键洞察：脚本"不进 context"，所以可以任意复杂

这一节是这一课的**第二个核心爽点**——

当 Claude 跑下面这条命令时：

```bash
python .claude/skills/watchlog-insights/scripts/analyze.py /tmp/watchlog_extracted.jsonl
```

发生的事是：

- **命令本身**进入 context（一行）
- **脚本的 stdout 输出**进入 context（~50 行的 JSON）
- **脚本的源代码**——182 行 Python——**不进 context**

这是什么意思？

> **意思是你可以把任意复杂的 Python 逻辑塞进脚本里，token 代价几乎为零。**

如果你硬要让 AI 在 prompt 里**做**这个聚合：
- 你要把所有 12 份笔记的内容塞进 context（几千 token）
- 你要在 prompt 里讲清楚算法（再几百 token）
- AI 一边读一边算，**还可能算错**

而用脚本：
- 笔记内容只在第一阶段被读一次，然后变成 50 行 JSONL（**结构化后体积小很多**）
- 算法被"封装"进 .py 文件，**Claude 根本不需要看到这些代码**就能调用它
- 输出是干净的 50 行 JSON，下一阶段消化起来轻松

**所以 skill + 脚本不是"为了写脚本而写"**——它在**省 context、省 token、增加稳定性**这三件事上同时获胜。这是工程师级别的优雅。

> **类比**：你雇了一个会计帮你做年终报税。
>
> - **不专业的做法**：你把会计师叫到你家里，让他**当着你的面**，**用你家的纸和笔**，**用你能听懂的步骤**慢慢算给你看。慢、累、容易错。
> - **专业的做法**：你把账目交给他，他在他自己的事务所里用他的工具算完，**只把结论交给你**。
>
> 脚本就是会计师的事务所。**别让他在你家厨房用算盘**。

---

### 5. 什么时候该让脚本干、什么时候该让 AI 干

经过前面四节，你应该已经有感觉了。这里把判断准则**总结成一句口诀**：

> **要"对"——让脚本干。要"懂"——让 AI 干。**

具体来说，**该写脚本**的活：

- 日期/时间算术（"35 天后是几月几号"——脚本秒杀，AI 经常错一两天）
- 数值统计（求和/平均/分组/排序/百分位）
- 文件遍历 + 模式匹配（"找出所有 .csv 里 amount > 100 的行"）
- 调用外部 API（你不希望 AI 把 token 拼成 URL 后手抖打错）
- 生成确定性产物（PDF / HTML / 表格 / 图表）

**该让 AI 干**的活：

- 解析非结构化文本（散文、邮件、聊天记录、各种格式不一的笔记）
- 给数据"贴标签"（情感、主题、意图）
- 写人话（报告、邮件、推荐理由）
- 在多个候选中做"品味判断"（推荐、排序、过滤）

> **工程师式的 skill 设计 = 每次写新 skill 前，先在脑子里把要做的事按这条线"裁一刀"**——哪一刀之前归 AI，哪一刀之后归脚本，哪些环节甚至需要切来切去。**这一刀切得越准，你的 skill 越好用、越省 token、越稳定**。

---

## Exercises

### Exercise 1：跑一遍 [/watchlog-insights](.claude/skills/watchlog-insights)，看完整三明治

> **目标**：亲眼看 AI → 脚本 → AI 的完整流程。

#### What to do

1. **先随便翻一下示例笔记**——`open` 或在编辑器里点开几个文件：

   ```
   examples/04-Skill-Plus-Python-Script/watchlog/
   ```

   你会看到 12 份**故意做成格式各异**的笔记：有的写得很工整、有的就一句话、有的一个文件讲三部片、有一份是 DNF（弃剧）、有两份是回看……**这种乱才是这个 skill 的价值锚点**。

2. 在 Claude Code 里触发：

   ```
   /watchlog-insights examples/04-Skill-Plus-Python-Script/watchlog
   ```

3. **Phase 1（看 AI 提取）**：skill 会把每份笔记读一遍，挖出结构化记录写到 `/tmp/watchlog_extracted.jsonl`。然后它**停下来给你看提取的标题列表**，问你要不要 sanity check。**真的 sanity check 一下**——挑两份"格式怪"的（比如 `dnf-the-killer.md` 或 `march-mubi.md`），让 Claude 把它从那份笔记提取的 JSON 念给你听。**你会发现它的判断是有依据的**——"DNF" 是因为正文写了"25 分钟就弃了"；"march-mubi.md" 提取了 3 条记录是因为一个文件讲了 3 部片。

4. **Phase 2（看脚本聚合）**：跟 Claude 说"继续"。它会跑 `python .claude/skills/watchlog-insights/scripts/analyze.py /tmp/watchlog_extracted.jsonl`，然后**把脚本的 stdout JSON 输出给你看**。**仔细看一眼**——你会看到 `by_genre`、`recurring_themes`、`underrated_seeds`、`longest_gap_days` 这些字段——**全是脚本算的，不是 AI 算的**。

5. **Phase 3（看 AI 解读）**：脚本输出之后，Claude 会自动写一份**人话版**的"观影品味报告"。注意它**不是简单复述数据**——它把"drama 平均 8.1、thriller 平均 6.7"翻译成了一段"你嘴上说爱悬疑，但其实……"的洞察。**这就是 AI 在三明治顶层的价值**。

#### What you'll notice

- **AI 在第一阶段做得很好**——12 份格式不一的笔记，它每一份都能挖出 title/rating/themes。**这件事 regex 写不到**。
- **脚本在第二阶段做得很稳**——3 个月的观影节奏、按 genre 的平均分、"高分但稀有题材"的种子推荐——**每个数字都准、不会下次跑出不同结果**。
- **AI 在第三阶段做得很活**——同样一份数据，它能写出"你的口味画像"、"被你低估的方向"、"下个月该看什么"——**这件事脚本写不到**。

#### Key insight

> 你刚才**亲眼看到三种工具在各自擅长的层面做事**。AI 没有越界算数，脚本没有越界写散文——这是这一课"对"的样子。

---

### Exercise 2：反演示——让 AI **不用脚本**算同一份数据

> **目标**：**亲身验证 AI 算数会飘**。这种"切肤之痛"会让"为什么要脚本"这件事**永远记在你脑子里**。

#### What to do

1. **新开一个对话**（不要在跑 `/watchlog-insights` 的那个对话里——避免污染）。

2. **手动**把示例笔记的内容贴给 Claude，要求它**直接做聚合**——不许用任何脚本、不许写代码、纯靠它自己：

   > "下面是 12 份观影笔记的内容，请：
   > （1）从每份笔记里提取出 title、rating（归一化到 1-10）、genres、themes
   > （2）按 genre 求平均分，按平均分从高到低排序
   > （3）找出**只出现一次**但被打了 ≥8 分的 theme
   > 直接给我结果，不要写代码。"

   然后把 12 份笔记内容贴进去。

3. **把它的回答存下来**。

4. **跑一次 `/watchlog-insights`**，把脚本（Phase 2）的 JSON 输出**也存下来**。

5. **对一下两份输出**。重点看：

   - **`by_genre` 的平均分有没有错**？AI 经常会**少算一部、多算一部、或把某个 genre 的均分写错 0.1-0.3**。
   - **`underrated_seeds` 有没有漏**？AI 经常会**漏一个或者多算一个**。
   - **总条目数对不对**？如果有"一个文件多部片"的（比如 `march-mubi.md`），AI 可能**只算成 1 条而不是 3 条**。

#### What you'll notice

- **AI 不是次次都错，但它"不稳"**——你跑三次可能错三次不同的位置。**而脚本永远稳。**
- 你**真的看到** AI 在多步算术上"漏算一部"的时候，**那个瞬间值得你记一辈子**。从今天起你对"让 AI 帮我算"这件事会有**生理性的警惕**。
- 你会理解为什么 SKILL.md 里那一句 *"Never compute aggregates yourself"* **绝对不能省**——少了这一句，AI 会"好心地"把脚本的活也包办了，然后算错。

#### Key insight

> **这不是 AI 不行，是 AI 不擅长这件事。**就像让一个文采特别好的小说家去做高考数学题——他不是笨，他只是被用错了。**懂这个，你才算开始用 AI**——而不是被 AI 的"全能感"骗着用。

---

## Reflection: What Did We Learn?

把这一课压成几句话：

- **核心命题**：AI 做语义和创意稳，做精确算术飘；脚本做精确算术稳，做语义和创意做不了。**让每件事归各自擅长的工具**。
- **"AI 三明治"结构**：模糊输入 → AI 提取结构化 → 脚本聚合 → AI 解读 → 人话输出。**两片面包是 AI，中间那片牛肉是脚本**。
- **关键技巧**：在 SKILL.md 里**显式写 "Never compute aggregates yourself"**——不然 AI 会越界把脚本的活包办了。
- **省 context 的红利**：脚本源代码**不进 context**，只有 stdout 进。**任意复杂的逻辑都不烧 token**——这一点让 skill 可以承载工程级别的复杂度。
- **判断准则**：**要"对"，让脚本干；要"懂"，让 AI 干**。这一刀切得越准，skill 越好。
- **思维跃迁**：你从"用 AI"升级到"**工程师式地用 AI**"——每次面对一个新需求，先在脑子里把它**按工具切一刀**。

---

## Mentor's Note

**这一课我私心最想让你带走的：**

不是"我会造带脚本的 skill 了"。
也不是"我知道 AI 算数会飘了"。

而是——

> **以后我看到一个新需求，我的第一反应不再是"AI 能不能干这件事"，而是"**这件事的哪一部分该让 AI、哪一部分该让脚本**"**。

这就是从"用户"到"工程师"的身份升级。**这个升级不是炫技，是省时间、省事故、省你自己**——你越早装上这副"分工的眼睛"，你后面造的每一个 skill 都越优雅。

---

**为什么我选"分析观影笔记"作为这一课的例子：**

因为它**同时满足三件事**：

1. **人人都看东西**——电影、剧、纪录片，没人没看过。
2. **AI 在前后两端真的有价值**——把散文翻成结构化、把数字翻成洞察，**两端的工作 regex 做不到**。
3. **AI 在中间真的会出错**——按 genre 求 12 部片的平均分，AI **会**漏算或算错。

如果我选一个"AI 自己也能算对的"例子，你就**感受不到为什么要脚本**——这一课的"啊哈"就没了。

> 我特意把示例数据做成**格式各异**的——有的标题在文件名里、有的在正文里；有的评分写成星星、有的写成"看得我哭了"；有的一个文件讲一部、有的讲三部；有 DNF、有回看、有日期模糊。**这种"乱"不是 bug，是 feature**——它让你切肤地感受到"AI parse 比 regex parse 强在哪"。

---

**一个我想提前打的预防针：**

你做完 Exercise 2 的反演示，可能会想——"AI 也不是完全错啊，大致差不多吧？"

**"大致差不多"在工程上是不能接受的**。

想象一下你用同样的方法给老板算季度销售汇总——"大致差不多"的意思是**有 5% 的概率每个数字偏差 3%**。汇报会上老板问"为什么 Q3 跟你上次说的差 1.5%？"——**你这个尴尬就给得到位了**。

> Skill + 脚本的本质，是把那些"不能错的事"**从 AI 的飘移区里搬出来**，搬到一个永远给同一答案的地方。**这不是性能优化，是工程的最低保障**。

---

**最后留一个动作给你：**

> 跑完 [/watchlog-insights](.claude/skills/watchlog-insights) 之后，把它给你的"观影品味报告"**真的存到一个地方**——Obsidian、Notion、桌面的一份文档都行。
>
> **下个月再回来跑一次**——你会拿到第二份报告。**两份对一下**，你会看到自己一个月里口味的微小漂移、新冒出来的题材偏好、"被低估方向"是不是真的开始被你接触了。
>
> **这就是工程师式的"和自己对话"**——把模糊的"我感觉我最近在变"，变成两份**可比较**的数据。

如果一个月后你的 `~/Documents/watchlog/` 里多出了 5 份新笔记、并且第二份品味报告**真的捕捉到了变化**——这一课就**真的**为你装上了一只新眼睛。

---

## Quick Reference

**触发本课的主角 skill：**

```
/watchlog-insights examples/04-Skill-Plus-Python-Script/watchlog
```

或拿你自己的笔记跑：

```
/watchlog-insights ~/Documents/watchlog
```

**三明治结构（你自己造类似 skill 时的模板）：**

```markdown
---
name: your-skill
description: <这个 skill 是干什么的 + 用户什么时候该触发>
---

# Instructions

You work in three phases. Phase 1 and 3 are yours. Phase 2 is the script's.
**Never compute aggregates yourself.**

## Phase 1 — Extract structured records (AI)
[从模糊输入提取结构化 JSON 的指令 + schema]
[把结果写到 /tmp/xxx.jsonl]
[暂停，让用户 sanity check]

## Phase 2 — Run the script (deterministic)

`python .claude/skills/your-skill/scripts/analyze.py /tmp/xxx.jsonl`


## Phase 3 — Interpret the stats (AI)
[把脚本的 JSON 输出 + 原始记录翻译成人话报告]
```

**Key files in this lesson:**

- [README-cn.md](README-cn.md)（本文档）— 概念讲解
- [.claude/skills/watchlog-insights/SKILL.md](.claude/skills/watchlog-insights/SKILL.md) — 本课主角 skill 的指令
- [.claude/skills/watchlog-insights/scripts/analyze.py](.claude/skills/watchlog-insights/scripts/analyze.py) — 聚合脚本（纯 stdlib，无外部依赖）
- [examples/04-Skill-Plus-Python-Script/watchlog](examples/04-Skill-Plus-Python-Script/watchlog) — 12 份"故意做成格式各异"的示例笔记
- [.claude/skills/write-agent-skill/SKILL.md](.claude/skills/write-agent-skill/SKILL.md) — 母亲 skill（你想自己造"AI + 脚本"型 skill 时用）
- [CLAUDE.md](CLAUDE.md) — 项目入口和开发环境

---

## References

- [Agent Skills: Overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- [Use Skills in Claude Code](https://code.claude.com/docs/en/skills)
- [Agent Skills 开放标准官网](https://agentskills.io)
- [Anthropic 官方 skills 仓库（公开示例集）](https://github.com/anthropics/skills)
