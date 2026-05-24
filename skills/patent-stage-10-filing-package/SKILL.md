---
name: patent-stage-10-filing-package
description: 阶段十技能：整理提交文件包索引，汇总请求书、权利要求书、说明书、摘要、摘要附图、说明书附图、附图标记说明、费用减缴、优先权、委托书、保密审查等文件状态。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 10 - 提交文件包整理

## 输入

- `final-package/02_claims.md`
- `final-package/03_specification.md`
- `final-package/04_abstract.md`
- `artifacts/09_drawings_plan_and_marks.md`
- `artifacts/11_quality_review_checklist.md`（若已有）

## 执行步骤

1. 汇总常见提交文件：请求书、权利要求书、说明书、说明书摘要、摘要附图、说明书附图。
2. 检查特殊文件：费用减缴、优先权、委托书、保密审查请求等。
3. 按固定命名规则整理 `final-package/`。
4. 生成缺失项清单和负责人。
5. 保存到 `artifacts/10_submission_package_index.md` 和 `final-package/README.md`。

## 质量门

- 文件索引与实际文件一致。
- 缺失项明确，不把未完成文件标记为完成。
- 涉及官方表格、费用、提交系统时，提示核对官方最新信息或交给代理机构。

## 输出

- 提交文件包索引。
- 缺失文件列表。
- 人工确认事项。
- 文件命名建议。

## 复盘

记录是否仍需回到阶段 7/8/9/11 修改。
