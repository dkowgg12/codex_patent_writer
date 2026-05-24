---
name: patent-stage-05-scoring-screening
description: 阶段五技能：按新颖性、创造性、技术效果、落地性、保护价值、规避难度对候选方案进行量化评分，筛选主申请、从属实施例、继续研发或暂不申请方案。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 05 - 候选方案评分与筛选

## 输入

- `artifacts/04_debate_redteam_boundary_log.md`
- 经过争辩修改的方案池。

## 评分模型

| 指标 | 权重 |
|---|---:|
| 新颖性 | 20 |
| 创造性 | 25 |
| 技术效果 | 15 |
| 落地性 | 15 |
| 保护价值 | 15 |
| 规避难度 | 10 |

## 执行步骤

1. 对每个方案逐项评分，不得只给总分。
2. 每项评分必须给出依据：来源、技术差异、实验/工程可行性、商业场景。
3. 按阈值给出结论：
   - 85 分以上：主申请核心方案。
   - 70–85 分：从属权利要求或备选实施例。
   - 60–70 分：补充实验、结构、参数或技术效果。
   - 60 分以下：暂不申请或商业秘密保留。
4. 保存到 `artifacts/05_candidate_scoring_screening.md`。

## 质量门

- 分数必须可解释。
- 分歧较大的评分应回到阶段 4 争辩。
- 创造性分低但商业价值高的方案，应考虑补充技术效果或纳入组合布局。

## 输出

- 主申请核心方案。
- 从属/备选实施例。
- 继续研发项。
- 暂不申请项。
- 评分依据与不确定性。

## 复盘

记录评分争议、证据不足、是否需要回到阶段 2/3/4。
