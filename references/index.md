# References 索引

> 本文件提供所有 references/ 下文件的快速定位。按需加载，不要在不需要的时候全部读取。

---

## 总目录结构

```
references/
├── index.md                        ← 本文件
├── voi-playbook.md                 ← VOI 决策门评估手册
├── workflow-reference.md           ← 工作流速查表（旧版，建议优先使用 workflows/）
├── workflows/
│   ├── index.md                    ← 工作流索引（导航用）
│   ├── 01-idea-validation.md
│   ├── 02-market-research.md
│   ├── 03-proposal-writing.md
│   ├── 04-prototype-playtest.md
│   ├── 05-scope-management.md
│   ├── 06-demo-marketing.md
│   ├── 07-retention-optimization.md
│   ├── 08-launch-strategy.md
│   ├── 09-finance-planning.md
│   ├── 10-community-operations.md
│   ├── 11-burnout-prevention.md
│   └── 12-tech-stack.md
└── knowledge/
    ├── index.md                    ← 知识库索引（导航用）
    ├── ai-guardrails.md
    ├── game-design-books.md
    ├── core-loops.md
    ├── level-design.md
    ├── game-feel.md
    ├── indie-studio-cases.md
    ├── progression-systems.md
    ├── monetization-pricing.md
    ├── steam-marketing.md
    └── common-pitfalls.md
```

## 文件分类与快速导航

### A. 核心手册

| 文件 | 类型 | 一句话说明 | 什么时候用 |
|------|------|-----------|-----------|
| `voi-playbook.md` | 方法论 | VOI（Value of Information）决策门评估流程 | 用户面临一个具体选择，需要判断是否值得花时间调研 |
| `workflow-reference.md` | 速查表（已弃用） | ⚠️ 旧版速查表，内容已合并至 `workflows/index.md` | 不再需要加载此文件，直接走 workflows/index.md |

### B. 工作流（12 个）

详情见 `workflows/index.md`。按阶段排列：

| 阶段 | 工作流 |
|------|--------|
| 🟢 创意期 | 01 创意验证、02 市场调研、03 策划案编写 |
| 🟡 原型期 | 04 原型测试 |
| 🟠 开发期 | 05 范围管理、12 技术选型 |
| 🔴 发布期 | 06 Demo 营销、08 发布策略 |
| 🟣 运营期 | 07 留存优化、10 社区运营 |
| ⚪ 其他 | 09 资金规划、11 防 Burnout |

### C. 知识库（10 个）

详情见 `knowledge/index.md`。按领域分组：

| 领域 | 知识库文件 |
|------|-----------|
| 设计理论 | game-design-books.md、core-loops.md、level-design.md |
| 实践经验 | indie-studio-cases.md、common-pitfalls.md |
| 专项技能 | game-feel.md、progression-systems.md |
| 商业运营 | monetization-pricing.md、steam-marketing.md |
| 约束守卫 | ai-guardrails.md |

## 加载策略

1. **SKILL.md 通过意图匹配决定主文件** → 只加载 1 个工作流 + 0~2 个知识库
2. **遇到不明确的关键词时** → 先读本索引文件确定路由方向
3. **同一轮对话中不会重复加载** → 已读文件标记为缓存，不需要重读
