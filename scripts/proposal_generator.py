#!/usr/bin/env python3
"""
GameDesignOS 提案模板生成器

用法：
    python proposal_generator.py

然后按提示输入信息，会在当前目录生成 proposal.md。

这个脚本的作用：
- 强制引导用户回答策划案必须包含的问题
- 生成结构化的 Markdown 策划案模板
- 避免遗漏关键部分（核心循环、范围、风险、里程碑）

注意：脚本不会替你填写内容，它只生成框架和提问。你仍需自己思考并填充。
"""

import sys
from datetime import datetime


def ask(question, default=""):
    """提示用户输入，允许默认值。"""
    if default:
        prompt = f"{question} [{default}]: "
    else:
        prompt = f"{question}: "
    try:
        answer = input(prompt).strip()
    except EOFError:
        answer = ""
    return answer if answer else default


def ask_multiline(question):
    """提示用户输入多行内容，输入 END 结束。"""
    print(f"{question} (输入 'END' 结束)")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip().upper() == "END":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def generate_proposal():
    print("=== GameDesignOS 提案模板生成器 ===")
    print("按提示输入信息，最后会生成一个结构化策划案模板。\n")

    # 基础信息
    game_name = ask("游戏名称")
    one_liner = ask("一句话描述你的游戏")
    genre = ask("品类（如 Roguelike、Metroidvania、模拟经营等）")
    platform = ask("目标平台（PC/主机/移动端）")
    team_size = ask("团队规模（1人/2-5人/5+）")
    dev_time = ask("预计开发周期")
    purpose = ask("策划案用途（内部执行/发行pitch/投资pitch）")

    # 核心循环
    print("\n--- 核心循环 ---")
    micro_loop = ask_multiline("微循环：玩家几十秒内反复做什么？")
    meso_loop = ask_multiline("中循环：玩家一局/一次任务做什么？")
    macro_loop = ask_multiline("长循环：玩家持续玩几周/几个月的动力是什么？")

    # 卖点
    print("\n--- 核心卖点 ---")
    selling_point_1 = ask("卖点 1")
    selling_point_2 = ask("卖点 2")
    selling_point_3 = ask("卖点 3")

    # 范围
    print("\n--- 范围 ---")
    must_have = ask_multiline("首发版本必须包含的功能/内容")
    nice_to_have = ask_multiline("有会更好但可以没有的功能/内容")
    not_doing = ask_multiline("明确不做的功能/内容")

    # 市场
    print("\n--- 市场 ---")
    target_audience = ask("目标玩家是谁")
    competitors = ask_multiline("参考竞品（至少 2 个）")
    differentiators = ask_multiline("你的差异化在哪里")
    price = ask("建议定价")

    # 技术
    print("\n--- 技术 ---")
    engine = ask("引擎")
    art_tools = ask("美术工具")
    audio_tools = ask("音频工具")

    # 里程碑
    print("\n--- 里程碑 ---")
    milestones = []
    for i in range(1, 4):
        m_time = ask(f"里程碑 {i} 时间")
        if not m_time:
            break
        m_goal = ask(f"里程碑 {i} 目标")
        m_verify = ask(f"里程碑 {i} 验证标准")
        milestones.append((m_time, m_goal, m_verify))

    # 风险
    print("\n--- 风险 ---")
    risks = []
    for i in range(1, 4):
        risk = ask(f"风险 {i}")
        if not risk:
            break
        mitigation = ask(f"  应对方案")
        risks.append((risk, mitigation))

    # 生成内容
    content = f"""# {game_name} 策划案

> 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}
> 用途：{purpose}

## 1. 一句话定位

{one_liner}

## 2. 基本信息

- 品类：{genre}
- 目标平台：{platform}
- 团队规模：{team_size}
- 预计开发周期：{dev_time}
- 建议定价：{price}

## 3. 核心循环

### 微循环（几十秒）
{micro_loop}

### 中循环（几分钟到十几分钟）
{meso_loop}

### 长循环（跨越多局/多天）
{macro_loop}

## 4. 核心卖点

1. {selling_point_1}
2. {selling_point_2}
3. {selling_point_3}

## 5. 目标玩家

{target_audience}

## 6. 竞品与差异化

### 参考竞品
{competitors}

### 差异化
{differentiators}

## 7. 范围

### 首发版本必须包含
{must_have}

### 有会更好但可以没有
{nice_to_have}

### 明确不做
{not_doing}

## 8. 技术栈

- 引擎：{engine}
- 美术工具：{art_tools}
- 音频工具：{audio_tools}

## 9. 里程碑

| 时间 | 目标 | 验证标准 |
|------|------|---------|
"""

    for m_time, m_goal, m_verify in milestones:
        content += f"| {m_time} | {m_goal} | {m_verify} |\n"

    content += f"""
## 10. 风险与应对方案

| 风险 | 应对方案 |
|------|----------|
"""

    for risk, mitigation in risks:
        content += f"| {risk} | {mitigation} |\n"

    content += """
## 11. 下一步行动

- [ ] 
- [ ] 
- [ ] 

## 12. Human Gate

- [ ] 通过，按此策划案执行
- [ ] 需要修改：具体修改项 
- [ ] 暂缓，先做原型验证
"""

    # 写入文件
    filename = f"{game_name.replace(' ', '_').replace('/', '_')}_proposal.md"
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"\n✅ 策划案模板已生成：{filename}")
        print("请打开文件，填充每个部分的内容。")
    except Exception as e:
        print(f"\n❌ 生成失败：{e}")
        sys.exit(1)


if __name__ == "__main__":
    generate_proposal()
