---
name: patent-stage-06-engineering-design
description: 阶段六技能：把候选创意转化为本领域技术人员能够实施的工程化技术方案，输出应用场景、系统组成、模块关系、方法步骤、参数、实施例、替代方案和技术效果验证。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 06 - 专利方案工程化设计

## 输入

- `artifacts/05_candidate_scoring_screening.md`
- 主申请方案和备选实施例。

## 执行步骤

1. 把创意转化为可实施技术方案。
2. 明确应用场景、系统组成、模块关系、核心步骤和技术效果。
3. 对软件 / AI 类方案，写清输入数据、预处理、特征提取、模型/规则、参数更新、阈值、输出、硬件或业务系统交互。
4. 对机械 / 硬件 / 工艺类方案，写清部件连接、结构关系、材料、工艺条件、工作状态、替代结构。
5. 建立区别技术特征之间的协同关系。
6. 设计基本实施例、优选实施例、替代实施例、应用场景实施例。
7. 保存到 `artifacts/06_engineering_design_document.md`。

## 质量门

- 本领域技术人员能根据文档实施。
- 每个权利要求可能用到的技术特征都有实施例支撑。
- 技术效果与具体技术特征对应。
- 参数范围、阈值、结构关系不能凭空出现；无依据时标为待验证。

## 输出

- 技术方案设计文档。
- 关键模块/部件表。
- 核心流程步骤。
- 关键参数/结构关系。
- 多个实施例和替代方案。
- 技术效果验证计划。

## 复盘

记录支撑不足的点、需要补充附图的点、进入权利要求的核心特征。
