---
name: patent-stage-02-prior-art-research
description: 阶段二技能：围绕问题定义卡进行现有技术深度调研，设计中英文检索式，拆解专利/论文/开源/产品资料，识别最接近现有技术、缺陷、突破点和专利风险。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 02 - 现有技术深度调研

## 输入

- `artifacts/01_problem_definition_card.md`
- 初步关键词、技术问题、核心处理过程、技术效果。

## 执行步骤

1. 生成中文关键词、英文关键词、同义词、上位概念、下位概念、缩写。
2. 设计组合检索式：技术问题 + 技术手段 + 技术效果；技术对象 + 处理方式 + 输出结果；应用场景 + 关键模块 + 参数控制。
3. 检索专利文献、非专利文献、开源项目、产品资料。
4. 对候选文献逐条拆解：技术问题、技术手段、技术效果、缺陷、可突破点。
5. 判断最接近现有技术 D1：领域相近、问题相似、共同特征最多、可作为创造性评述起点。
6. 形成现有技术缺陷总结和创新突破方向。
7. 保存到 `artifacts/02_prior_art_search_report.md`，证据材料放入 `sources/prior-art/`。

## Agent 协作

大型检索时调用 `patent-agent-collaboration`：

- patent-prior-art-analyst：专利文献。
- patent-npl-analyst：论文、开源、行业资料。
- patent-red-team：提前找公开在先风险。

## 必填输出

- 检索数据库和检索日期。
- 检索关键词和检索式。
- D1 最接近现有技术。
- D2/D3 相关现有技术。
- 非专利文献。
- 现有技术缺陷总结。
- 可创新突破点。
- 初步专利风险。

## 质量门

- 每个关键结论应指向来源。
- 区分“已公开事实”和“推断”。
- 未找到足够结果时必须扩大关键词或跨领域检索，不能直接进入撰写。

## 复盘

记录检索盲区、证据不足项、下一阶段创新机会。
