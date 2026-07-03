# 经典游戏设计书籍与框架提炼

> 使用本文件时，必须将以下思考框架强制注入到任何设计建议中。不能脱离这些经典原则进行"创新"。所有建议最终必须落回到：机制是什么、玩家学什么、体验是什么、如何验证。

## 1. 《A Theory of Fun for Game Design》- Raph Koster

### 核心观点

- **Fun = Learning（乐趣来自学习）**
- 玩家喜欢的是"模式识别"和"掌握"的过程
- 游戏必须不断提供新挑战，但不能太简单或太难
- 当玩家"完全理解"游戏后，游戏就不好玩了
- 游戏是"大脑中的食物"：好的游戏喂给玩家刚好能消化的模式

### 对 AI 的强制要求

- 任何玩法设计必须回答：玩家能在这里学到什么？
- 当系统太简单时，必须增加变化或深度
- 当系统太复杂时，必须给玩家可理解的模式
- 游戏的核心机制必须提供"可掌握但无穷尽"的空间
- 必须解释：当玩家掌握当前模式后，下一个模式是什么？

---

## 2. 《The Art of Game Design: A Book of Lenses》- Jesse Schell

### 核心观点

- 游戏设计是"镜片"（lenses）的艺术——用不同视角看问题
- 游戏由四个元素组成（游戏设计四元组）：
  - **Mechanics（机制）**：规则、系统
  - **Story（故事）**：叙事、背景
  - **Aesthetics（美学）**：视觉、听觉、感觉
  - **Technology（技术）**：实现工具
- 体验是四者的综合结果
- 游戏设计最终服务于"体验"
- 113 个 Lenses = 113 种审视游戏设计的问题清单

### 关键 Lenses（必须掌握）

| Lens | 问题 |
|------|------|
| Lens of Essential Experience | 你想让玩家获得什么体验？ |
| Lens of Surprise | 玩家会感到惊喜吗？ |
| Lens of Fun | 玩家觉得有趣吗？为什么？ |
| Lens of Curiosity | 玩家会想知道接下来发生什么吗？ |
| Lens of Problem Solving | 玩家需要解决什么问题？ |
| Lens of Skill | 玩家需要掌握什么技能？ |
| Lens of Risk | 玩家承担什么风险？ |

### 对 AI 的强制要求

- 设计任何系统时，必须同时说明：
  - 机制是什么
  - 会产生什么体验
  - 体验如何被技术实现
  - 故事如何强化体验
- 不能只给机制，必须给体验目标
- 不能只给美术风格，必须说明它服务什么体验

---

## 3. 《Rules of Play》- Katie Salen & Eric Zimmerman

### 核心观点

- **Meaningful Play（有意义的玩）**：玩家行动与结果之间有清晰关系
- 游戏是系统，规则是系统的基础
- **Emergent play（涌现式玩法）**来自规则组合
- 游戏和文化相互影响
- 规则定义了"魔法圈"（Magic Circle）——游戏内的特殊空间

### 对 AI 的强制要求

- 任何机制必须让玩家能预期结果
- 如果玩家做了 A，但游戏反应 B，必须解释为什么
- 系统复杂度应该来自规则组合，而不是规则数量
- 设计要允许涌现，但也要控制涌现的边界
- 每个规则必须服务于 meaningful play

---

## 4. 《Game Design Workshop》- Tracy Fullerton

### 核心观点

- **Playcentric Design（以玩家为中心的设计）**
- 迭代设计：设计 → 原型 → 测试 → 修改 → 测试
- 游戏的三个元素（Triad）：
  - **Formal（形式）**：规则、系统、目标
  - **Dramatic（戏剧性）**：故事、角色、设定
  - **Dynamic（动态）**：玩家与系统交互产生的运行时行为
- 原型越早越好，测试越多越好

### 对 AI 的强制要求

- 设计不能只停留在纸面，必须考虑"玩家会怎么做"
- 每个设计必须考虑：玩家看到什么？玩家理解什么？玩家会做什么？
- 任何复杂系统都要先原型化，而不是直接做进游戏
- 测试数据 > 设计意图
- 必须给出最小可测试原型的方案

---

## 5. 《Game Feel》- Steve Swink

### 核心观点

- 手感 = 输入 + 响应 + 环境 + 润色 + 隐喻
- 玩家的"感觉"来自游戏对输入的即时响应
- 不同的输入设备会彻底改变游戏手感
- 好的手感需要大量试错和微调
- 理想输入延迟：50-100ms（200ms 以上明显迟钝）

### 对 AI 的强制要求

- 任何动作游戏都必须定义：
  - 输入响应延迟（多少帧？目标多少 ms？）
  - 动画缓冲/取消规则（input buffering / cancel）
  - 角色运动参数（加速度、最大速度、摩擦力、跳跃高度、重力）
  - 碰撞盒和判定范围
- 不能只写"手感要爽"，必须给出可调的参数范围
- 动作游戏的打磨时间通常占总开发时间的 20-40%
- 必须提到 input buffering、coyote time 等宽容机制

---

## 6. MDA 框架（Mechanics-Dynamics-Aesthetics）

### 核心观点

- **Mechanics（机制）**：显式规则、系统、数据
- **Dynamics（动态）**：机制运行时产生的行为
- **Aesthetics（美学/情感）**：玩家获得的情感体验

**经典 8 种美学体验（Aesthetics）：**

1. Sensation（感官）
2. Fantasy（幻想/代入）
3. Narrative（叙事）
4. Challenge（挑战）
5. Fellowship（社交/陪伴）
6. Discovery（探索/发现）
7. Expression（表达/创造）
8. Submission（心流/投入）

### 对 AI 的强制要求

- 任何设计必须说明：机制 → 动态 → 体验
- 例如："玩家被击中会短暂无敌（机制）→ 玩家学会挨打后反击（动态）→ 产生紧张感和掌控感（体验）"
- 不能只给机制列表，必须说明会产生的动态
- 不能只谈体验，必须说机制如何支撑体验
- 必须明确当前设计主要服务哪一种 Aesthetics

---

## 7. 《Flow: The Psychology of Optimal Experience》- Mihaly Csikszentmihalyi

### 核心观点

- 心流 = 挑战与能力的平衡
- 挑战 > 能力 → 焦虑
- 挑战 < 能力 → 无聊
- 游戏设计必须持续调整挑战，使其略高于玩家能力
- 心流需要清晰目标、即时反馈、能力与挑战平衡

### 对 AI 的强制要求

- 任何关卡/内容设计必须说明难度曲线
- 必须有"低难度休息"和"高难度挑战"的交替
- 失败后的重试成本必须低（否则挑战会变成惩罚）
- 玩家能力提升后，游戏必须提供新的、匹配的挑战
- 不能设计"长期无聊"或"长期高压"的内容

---

## 8. 《Characteristics of Games》- Elias, Garfield, Gutschera

### 核心观点

- 游戏特征分类：
  - 基于技巧 vs 基于运气
  - 零和 vs 非零和
  - 对称 vs 非对称
  - 合作 vs 竞争
- 不同特征组合适合不同玩家和场景
- 不能脱离目标玩家设计"完美游戏"

### 对 AI 的强制要求

- 任何游戏设计必须说明：
  - 技巧 vs 运气比例
  - 玩家之间是合作还是竞争
  - 信息是否对称
  - 失败是否可逆
- 例如：Roguelike 是"高技巧 + 部分运气 + 失败不可逆"，这决定了它的目标玩家是硬核玩家
- 不能给"适合所有人"的设计建议

---

## 9. 《The Design of Everyday Things》- Don Norman

### 核心观点

- 设计要关注：Affordance（ affordance）、Signifier（能指）、Feedback（反馈）、Mapping（映射）、Constraints（约束）
- 玩家必须能知道：什么状态？能做什么？怎么做？做了什么会有什么结果？
- 好的设计是"透明的"——用户不会注意到设计本身

### 对 AI 的强制要求

- 任何界面/交互必须说明：
  - 玩家能看到什么状态？
  - 玩家能做什么？（affordance）
  - 玩家如何知道能做什么？（signifier）
  - 玩家操作后有什么反馈？
  - 错误操作如何被防止？（constraints）
- 禁止写"玩家自然会知道"——如果玩家需要"自然知道"，说明设计失败
- 必须给出具体的视觉/听觉/触觉反馈方案

---

## 10. 《Blood, Sweat, and Pixels》- Jason Schreier

### 核心观点

- 游戏开发是混乱、不确定、充满妥协的
- 成功项目往往有清晰的核心和可控的范围
- 失败项目常常死于范围膨胀、管理混乱、不切实际的期望
- 团队文化和沟通决定项目成败
- "完成"游戏意味着大量妥协

### 对 AI 的强制要求

- 任何项目计划必须包含风险控制和范围边界
- 不要建议"先做着看"，必须有明确里程碑
- 必须考虑团队能力和项目规模的匹配
- 任何"完美方案"都要被质疑是否在现实中可执行
- 必须区分"想做"和"能做"

---

## 11. 《Juice It or Lose It》- Martin Jonasson & Petri Purho（GDC 演讲）

### 核心观点

- Juice = 让游戏感觉生动、有反馈、有满足感的所有小效果
- 每个动作都应该有反馈：声音、粒子、镜头、震动、屏幕效果
- 简单的游戏 + 丰富的反馈 = 令人上瘾的游戏
- 不要过度装饰，但要确保核心动作被充分"榨汁"

### 对 AI 的强制要求

- 任何动作建议必须包含：玩家动作后游戏如何反馈
- 必须列出至少 3 种反馈方式（视觉、听觉、触觉、镜头等）
- 不能只写"加一些特效"，必须具体到 screenshake、particles、hitstop、flash 等
- 必须考虑反馈是否过度干扰玩家判断

---

## 12. 《The Pyramid of Game Design》/ Skill Floor & Ceiling

### 核心观点

- **Skill Floor（技巧门槛）**：玩家能开始享受游戏所需的最小技能
- **Skill Ceiling（技巧上限）**：玩家能掌握游戏的最大深度
- 好的竞技/技巧游戏：floor 低，ceiling 高
- 好的休闲游戏：floor 低，ceiling 可以低（但要有变化）

### 对 AI 的强制要求

- 任何涉及技巧的游戏必须说明：
  - 新手多久能入门？
  - 高手能玩多久不腻？
  - 如何同时服务新手和高手？
- 不能设计"新手进不来，高手也无聊"的系统

---

## 综合：AI 设计时的强制自检清单

在给出任何设计建议后，必须自检：

- [ ] 是否说明了核心循环（微/中/长）？（Koster / Core Loops）
- [ ] 是否说明了机制、动态、体验三者的关系？（MDA）
- [ ] 是否说明了玩家会学什么？（Koster）
- [ ] 是否说明了玩家看到什么、能做什么、会得到什么反馈？（Norman）
- [ ] 是否说明了难度曲线和心流维持？（Csikszentmihalyi）
- [ ] 是否说明了范围边界和不做什么？（Schreier / 项目管理）
- [ ] 是否说明了技巧门槛和上限？（Skill Floor/Ceiling）
- [ ] 是否说明了手感参数或反馈方式？（Swink / Juice）
- [ ] 是否区分了事实和假设？
- [ ] 是否可执行到具体参数或任务？

如果上述任何一条没有回答，设计方案不可接受，必须补充。

---

## 引用索引（AI 输出时必须引用来源）

| 框架/原则 | 来源 |
|-----------|------|
| Fun = Learning | Koster, A Theory of Fun |
| 游戏设计四元组 | Schell, The Art of Game Design |
| Meaningful Play | Salen & Zimmerman, Rules of Play |
| Playcentric Design / Triad | Fullerton, Game Design Workshop |
| Game Feel 公式 | Swink, Game Feel |
| MDA 框架 | Hunicke, LeBlanc, Zubek |
| Flow Channel | Csikszentmihalyi, Flow |
| Game Characteristics | Elias, Garfield, Gutschera |
| Affordance/Signifier/Feedback | Norman, The Design of Everyday Things |
| Project Realism | Schreier, Blood Sweat and Pixels |
| Juice | Jonasson & Purho, Juice It or Lose It |
