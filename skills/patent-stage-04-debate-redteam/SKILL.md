---
name: patent-stage-04-debate-redteam
description: 阶段四技能：组织发散讨论、争辩筛选和权利边界博弈；从审查员、竞争对手、工程落地者视角攻击候选方案，输出争辩记录、防绕开设计和修改建议。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 04 - 讨论、争辩与灵感激发

## 输入

- `artifacts/03_innovation_opportunity_and_solution_pool.md`
- 候选方案 A/B/C/D。

## 三轮机制

### 第一轮：发散式头脑风暴

30 分钟内不批评，只记录。每个方案必须包含技术问题、技术手段、技术效果。

### 第二轮：争辩式筛选

对每个方案进行四类攻击：

1. 是否已有技术？
2. 区别特征是否只是常规替换？
3. 技术效果能否证明？
4. 竞争对手是否容易绕开？

### 第三轮：权利边界博弈

从申请人、审查员、竞争对手、代理师四个视角讨论：

- 删除模块是否仍成立？
- 替换算法/材料是否落入保护？
- 改变步骤顺序能否绕开？
- 显而易见质疑如何反驳？
- 哪些从属权利要求必须增加？

## 输出

保存到 `artifacts/04_debate_redteam_boundary_log.md`：

- 争辩记录表。
- 方案修改建议。
- 防绕开设计清单。
- 主申请方案。
- 备选实施例。
- 后续分案或改进案候选清单。

## Agent 协作

优先使用 `patent-agent-collaboration`。建议角色：

- patent-red-team：攻击新颖性、创造性、可规避性。
- patent-tech-framer：判断工程可实现性。
- patent-claims-drafter：预判权利边界。

## 质量门

- 每个保留方案至少经受四类攻击。
- 每个重大风险都有修改建议。
- 防绕开策略应能进入权利要求或说明书。

## 复盘

记录最强反对意见、方案修改点、仍未解决的边界问题。
