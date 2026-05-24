---
name: patent-stage-03-innovation-brainstorm
description: 阶段三技能：基于现有技术缺陷进行创新机会识别和头脑风暴，使用 SCAMPER、形态分析、跨领域迁移生成核心方案、备选方案、防绕开方案和后续改进方案。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 03 - 创新机会识别与头脑风暴

## 输入

- `artifacts/02_prior_art_search_report.md`
- D1/D2/D3 缺陷和可突破点。

## 执行步骤

1. 从现有技术缺陷中抽取创新机会，不只复述已有研发方案。
2. 使用 SCAMPER：替代、组合、适应、修改、另作他用、消除、反转。
3. 使用形态分析法，把系统拆成模块并组合不同实现方式。
4. 生成至少四类方案：核心方案、备选方案、防绕开方案、后续改进方案。
5. 每个方案必须包含技术问题、技术手段、技术效果、可保护对象。
6. 映射到 D1 的区别技术特征和预期技术效果。
7. 保存到 `artifacts/03_innovation_opportunity_and_solution_pool.md`。

## 禁止事项

- 不接受纯功能愿望，例如“用 AI 提高准确率”，必须说明数据、模型、特征、阈值、反馈或控制逻辑。
- 不把商业规则当作技术方案，除非能落到具体技术处理。

## Agent 协作

可并行使用：

- patent-invention-strategist：生成工程改进和跨领域迁移。
- patent-red-team：同时设计绕开路径，反向生成防绕开方案。

## 质量门

- 至少一个方案能清楚区别于 D1。
- 至少一个方案可作为从属或替代实施例。
- 技术效果要和区别特征对应。

## 复盘

记录哪些方案需要实验、哪些方案创造性弱、哪些方案进入阶段 4 争辩。
