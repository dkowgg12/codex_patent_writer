---
name: patent-agent-collaboration
description: 多 agent 协作技能：为专利调研、创新发散、红队争辩、权利要求审阅和质量审查设计 subagent 分工、输出模板、冲突合并规则和复盘记录。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Patent Agent Collaboration

用于需要多 agent 协作的专利撰写阶段，尤其是现有技术调研、创新发散、红队争辩、权利要求审阅和提交前质量审查。

## 何时使用

使用本技能的触发条件：

- 用户明确要求“多 agent”“并行”“红队”“审查员视角”“竞争对手视角”。
- 检索范围较大，需要分头看专利、论文、开源、产品资料。
- 候选方案多于 3 个，需要争辩和量化筛选。
- 权利要求草案涉及多个主题或多个发明构思。
- 提交前需要独立质量审查。

## 建议 agent 角色

| Agent | 任务 | 典型阶段 |
|---|---|---|
| patent-tech-framer | 技术问题、系统边界、因果链建模 | 1, 6 |
| patent-prior-art-analyst | 专利文献检索、D1/D2/D3 拆解 | 2 |
| patent-npl-analyst | 论文、开源项目、行业资料检索 | 2, 3 |
| patent-invention-strategist | SCAMPER、形态分析、跨领域迁移 | 3 |
| patent-red-team | 新颖性、创造性、清楚性、绕开攻击 | 4, 11 |
| patent-claims-drafter | 独立/从属权利要求布局 | 7 |
| patent-drawing-planner | 附图类型、标记、图文支撑关系 | 9 |
| patent-quality-reviewer | 质量审查和整改项 | 11 |

可选 TOML 配置在 `codex-agents/` 中。复制到 `.codex/agents/` 或 `~/.codex/agents/` 后可作为 Codex custom agents 使用。

## 并行任务分解模板

```text
请为当前专利项目并行启动以下 agent，并在全部完成后汇总冲突意见和共同结论：
1. patent-prior-art-analyst：检索并拆解专利文献，找最接近现有技术。
2. patent-npl-analyst：检索论文、开源和产品资料，找非专利公开。
3. patent-red-team：基于已有问题定义攻击新颖性、创造性和可规避性。

每个 agent 输出：结论、证据、风险、建议写入的阶段文档位置。
```

## 汇总规则

1. 不直接拼接 agent 输出；必须综合、去重、排序。
2. 冲突意见保留在 `logs/decision-log.md`。
3. 对无法验证的信息，标记为“待确认”。
4. 所有 agent 结论都要映射到阶段产物中的具体章节。
5. 红队意见不能只列风险，还要给出修改建议。

## 阶段 4 红队问题清单

- 这是不是已有技术？
- 区别特征是否只是常规替换？
- 技术效果能否被证明？
- 竞争对手能否删除/替换/调换顺序绕开？
- 审查员会不会认为没有技术特征或只是业务规则？
- 权利要求是否缺少必要技术特征？
- 说明书是否支持权利要求的宽度？

## 输出格式

```markdown
## Agent 协作摘要

| Agent | 结论 | 证据 | 风险 | 建议进入文档位置 |
|---|---|---|---|---|

## 冲突意见

| 冲突点 | Agent A 观点 | Agent B 观点 | 主控结论 | 待验证事项 |
|---|---|---|---|---|
```
