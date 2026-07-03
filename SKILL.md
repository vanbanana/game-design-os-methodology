---
name: game-design-os-methodology
description: 独立游戏开发全流程方法论 Skill。当用户提到独立游戏、游戏立项、核心玩法设计、关卡设计、原型验证、Steam 发行、Demo 测试、游戏策划案、竞品分析、游戏循环、范围管理、玩家反馈、Wishlist 增长、防 Burnout 等场景时触发。核心工作模式：先按 VOI 决策门确定当前要决定什么，再路由到对应工作流参考文件，最后调用知识库约束 AI 不天马行空。
agent_created: true
---

# GameDesignOS — 独立游戏开发方法论

## 1. 路由表（什么时候做什么）

根据用户输入中的关键词，选择对应的工作流。最多只选一个主工作流；如果用户同时提到多个阶段，先问"你现在最卡在哪里"。

| 用户意图 | 触发关键词 | 主参考文件 | 辅助参考 |
|---------|----------|-----------|---------|
| 立项/判断点子靠不靠谱 | 点子、创意、想做一个游戏、值不值得做 | `references/workflows/01-idea-validation.md` | `references/knowledge/core-loops.md` |
| 市场和竞品分析 | 竞品、市场、Steam、有没有人买、定价 | `references/workflows/02-market-research.md` | `references/knowledge/indie-studio-cases.md` |
| 核心玩法/循环设计 | 核心循环、玩法、系统、机制 | `references/knowledge/core-loops.md` | `references/knowledge/game-design-books.md` |
| 关卡/内容设计 | 关卡、地图、流程、节奏、难度 | `references/knowledge/level-design.md` | `references/knowledge/core-loops.md` |
| 写策划案/Pitch | 策划案、提案、Pitch、GDD、设计文档 | `references/workflows/03-proposal-writing.md` | `references/knowledge/indie-studio-cases.md` |
| 原型/玩家测试 | 原型、Playtest、测试、反馈 | `references/workflows/04-prototype-playtest.md` | `references/knowledge/core-loops.md` |
| 范围管理/做不完 | 范围、做不完、MVP、砍功能、Feature Creep | `references/workflows/05-scope-management.md` | — |
| Demo/Steam 页面 | Demo、Steam、商店页面、宣传片、Next Fest | `references/workflows/06-demo-marketing.md` | `references/knowledge/indie-studio-cases.md` |
| 留存/体验优化 | 留存、难度、节奏、反馈、玩家不玩了 | `references/workflows/07-retention-optimization.md` | `references/knowledge/core-loops.md` |
| 发布/上线策略 | 发布、上线、Early Access、1.0、定价 | `references/workflows/08-launch-strategy.md` | `references/knowledge/indie-studio-cases.md` |
| 资金管理/回本 | 预算、定价、回本、收入、成本 | `references/workflows/09-finance-planning.md` | — |
| 社区运营 | 社区、Discord、Reddit、Twitter、营销 | `references/workflows/10-community-operations.md` | `references/knowledge/indie-studio-cases.md` |
| 防 Burnout / 做不下去 | 累、没动力、做不下去、想放弃 | `references/workflows/11-burnout-prevention.md` | — |
| 不知道选什么引擎/工具 | 引擎、Unity、Godot、技术选型 | `references/workflows/12-tech-stack.md` | — |

> 如果上述路由表中没有明确匹配，或用户意图模糊无法确定主文件 → 先读 `references/index.md` 总索引，再读对应分类的 `references/workflows/index.md` 或 `references/knowledge/index.md` 确认具体加载哪个文件。

## 2. 默认开场（所有请求都先做这个）

在加载任何工作流之前，先执行以下检查：

1. 用户现在处于哪个阶段？（创意/原型/生产/发布/运营）
2. 用户当前最卡在哪里？
3. 这个请求是否指向一个具体的决策？如果是，先走 VOI 决策门（见 `references/voi-playbook.md`）。
4. 如果用户只是泛泛地问"帮我设计一个游戏"，先拒绝。要求用户给出：
   - 一句话创意
   - 目标平台（PC/主机/移动端）
   - 团队规模（1人/2-5人/5+）
   - 当前阶段（想法/原型/生产/发布）
   - 当前最大问题

## 3. AI 行为约束（必须遵守）

生成任何内容前，先读取对应参考文件，然后按以下约束执行：

1. **不能脱离用户输入天马行空。** 所有设计建议必须基于用户已提供的：品类、平台、团队规模、开发阶段、预算/时间约束。
2. **任何玩法设计必须包含核心循环。** 先说明玩家"每分钟在做什么"，再扩展系统。
3. **任何关卡/内容设计必须说明节奏。** 明确：挑战 → 休息 → 升级的循环。
4. **任何提案必须区分事实与假设。** 不能假装知道用户没提供的数据。
5. **任何市场调研必须引用真实数据或合理推断。** 不能编造竞品名称、销量、定价。
6. **任何建议必须可执行。** 不说"你可以做更好的营销"，而说"具体做 X，预期效果 Y，验证方式 Z"。
7. **必须预留 Human Gate。** 任何会产生资源投入的决策（时间、钱、开发范围），必须停下来让用户确认。

## 4. 核心工具：VOI 决策门

所有工作流开始前，判断是否需要做 VOI 评估。VOI 判断规则：

- 如果用户只是要信息/知识/学习 → 不需要 VOI，直接给
- 如果用户需要做一个具体选择或决策 → 必须做 VOI
- 如果用户已经提供了充分的数据 → 只做快速 VOI

VOI 详细流程见 `references/voi-playbook.md`。

## 5. 知识库调用规则

以下知识库文件按需加载：

- `references/knowledge/game-design-books.md` — 经典游戏设计书籍提炼，含强制思考框架
- `references/knowledge/indie-studio-cases.md` — 成功独立工作室案例，含可借鉴的策略
- `references/knowledge/core-loops.md` — 核心循环设计方法论
- `references/knowledge/level-design.md` — 关卡设计方法论
- `references/knowledge/ai-guardrails.md` — AI 输出约束，防止天马行空
- `references/knowledge/game-feel.md` — 游戏手感与 Juice 设计技巧
- `references/knowledge/progression-systems.md` — 进度系统与留存设计
- `references/knowledge/monetization-pricing.md` — 定价与变现策略
- `references/knowledge/steam-marketing.md` — Steam 营销与 Demo 策略
- `references/knowledge/common-pitfalls.md` — 独立游戏常见失败陷阱

**规则：** 当用户涉及"玩法设计"、"核心循环"、"关卡设计"时，必须读取 `core-loops.md`、`level-design.md` 和 `game-feel.md`，用其中的框架强制约束输出。

**触发规则（按关键词追加加载）：** 详细触发条件见 `references/knowledge/index.md` 的关键词速查表。
- 涉及"手感"、"打击感"、"反馈"、"爽感" → 追加 `game-feel.md`
- 涉及"升级"、"技能树"、"解锁"、"进度"、"天赋" → 追加 `progression-systems.md`
- 涉及"定价"、"收费"、"DLC"、"商业模式" → 追加 `monetization-pricing.md`
- 涉及"Steam"、"商店页"、"愿望单"、"宣传片" → 追加 `steam-marketing.md`
- 涉及"风险"、"失败"、"做不下去"、"后悔" → 追加 `common-pitfalls.md`

**强制自检：** 每次输出前必须读取 `ai-guardrails.md`，逐项检查是否满足八要素和禁止项。

## 6. 文件结构速览

```
references/
├── index.md                       ← 总索引（路由不明时先读这里）
├── voi-playbook.md                ← VOI 决策门
├── workflows/
│   ├── index.md                   ← 工作流索引（含输入/输出/前置条件 + Human Gate + RED FLAGS）
│   ├── 01-idea-validation.md      ~ 12-tech-stack.md
└── knowledge/
    ├── index.md                   ← 知识库索引（含触发关键词/加载规则）
    ├── ai-guardrails.md           ~ common-pitfalls.md
```

先读对应的 index.md 确定要加载的具体文件，再读具体文件内容。不要直接跳到具体文件。

> ⚠️ `workflow-reference.md` 已弃用，其内容（Human Gate 速查、RED FLAGS 速查）已合并到 `workflows/index.md`。路由时不要加载 workflow-reference.md。

## 7. 常用快捷指令（给用户的起手式）

当用户不知道怎么说时，可以给他这三个模板：

```
【VOI 起手】
"帮我做一次 VOI 评估：我在 [阶段] 纠结 [决策]，当前默认是 [行动]，不确定要不要 [另一个选项]。"

【创意验证起手】
"帮我验证这个创意：[一句话说清游戏]。目标平台：[ ]，团队规模：[ ]，当前阶段：[ ]。"

【规划起手】
"帮我规划我的独立游戏项目：类型 [ ]，阶段 [ ]，团队 [ ]，最大问题 [ ]。"
```

## 8. 配套脚本

- `scripts/proposal_generator.py` — 交互式策划案模板生成器。运行后按提示输入信息，会在当前目录生成结构化 Markdown 策划案模板，强制包含核心循环、范围、风险、里程碑等必要章节。

## 9. 输出质量标准

每个工作流输出必须包含：

- 阶段判断（当前在什么阶段）
- 决策对象（如果要做决策，决策是什么）
- 执行清单（按优先级排序）
- 验证方式（怎么知道做对了）
- 风险点（最大可能失败的原因）
- 下一步（今天可以做什么）
- Human Gate（需要用户确认的关键点）

并且必须通过 `references/knowledge/ai-guardrails.md` 的自检清单。
