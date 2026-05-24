---
name: patent-stage-08-specification-drafting
description: 阶段八技能：基于权利要求和工程化设计撰写说明书、说明书摘要和摘要附图建议，确保背景技术、发明内容、附图说明、具体实施方式充分公开并支撑权利要求。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 08 - 说明书撰写

## 输入

- `artifacts/07_claims_layout.md`
- `artifacts/06_engineering_design_document.md`
- `artifacts/09_drawings_plan_and_marks.md`（若已有）

## 执行步骤

1. 拟定简洁、准确、技术化的发明名称。
2. 撰写技术领域，定位一级领域和具体方向。
3. 撰写背景技术：行业常规方案、现有工作方式、缺陷、导向技术问题。
4. 撰写发明内容：要解决的技术问题、技术方案、有益效果。
5. 撰写附图说明，与阶段 9 附图编号保持一致。
6. 撰写具体实施方式：基本实施例、优选实施例、替代实施例、应用场景实施例。
7. 撰写说明书摘要和摘要附图建议。
8. 保存到 `artifacts/08_specification_and_abstract.md`，并生成 `final-package/03_specification.md`、`final-package/04_abstract.md` 草案。

## 写作要求

- 不写营销词，如“先进的、革命性的、最佳的”。
- 不过度承认现有技术已经公开本发明核心特征。
- 有益效果必须与技术特征对应。
- 说明书必须支持权利要求的每个特征。
- 至少公开一种可实施方式。

## 质量门

- 背景技术缺陷能导向本发明技术问题。
- 发明内容中的技术方案与权利要求一致。
- 实施例支撑独立权利要求和关键从属权利要求。
- 附图说明、附图标记、步骤编号一致。

## 复盘

记录支持不足的权利要求、需要补充实施例/附图/实验数据的地方。
