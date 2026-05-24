---
name: patent-stage-11-quality-review
description: 阶段十一技能：对专利性、权利要求、说明书、附图和形式合规进行提交前质量审查，输出阻塞项、整改建议、审查意见答复预案和是否可进入提交整理的结论。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 11 - 质量审查 Checklist

## 输入

- `artifacts/02_prior_art_search_report.md`
- `artifacts/07_claims_layout.md`
- `artifacts/08_specification_and_abstract.md`
- `artifacts/09_drawings_plan_and_marks.md`
- `artifacts/10_submission_package_index.md`

## 执行步骤

1. 专利性检查：新颖性、创造性、实用性、区别特征、技术效果、公开在先风险。
2. 权利要求检查：清楚性、支持性、必要技术特征、保护梯度、主题覆盖、单一性。
3. 说明书检查：背景、技术问题、技术方案、实施例、参数依据、附图说明、有益效果。
4. 附图检查：编号、标记、图文一致、摘要附图。
5. 形式检查：文件名称、页码、摘要、请求书信息、发明人/申请人、特殊文件。
6. 生成阻塞项和整改建议。
7. 形成审查意见答复预案。
8. 保存到 `artifacts/11_quality_review_checklist.md`。

## Agent 协作

建议并行：

- patent-red-team：审查员和竞争对手视角。
- patent-quality-reviewer：清楚性、支持性和形式问题。
- patent-claims-drafter：权利要求修订建议。

## 结论等级

- `pass`：可进入提交包最终整理。
- `pass-with-notes`：可提交前整理，但有非阻塞项。
- `needs-rework`：需回退指定阶段。
- `blocked`：存在关键缺陷，不能视为可提交。

## 质量门

有阻塞项时，必须指明回退阶段、整改动作和影响文件。

## 复盘

记录质量问题来源、是否流程前段遗漏、如何更新模板或团队节奏。
