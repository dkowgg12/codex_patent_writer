---
name: patent-pipeline-controller
description: 入口技能：运行从技术方向、产品痛点、研发方案或竞品启发到中国发明/实用新型提交前材料包的专利撰写全流程；用于启动项目、调度阶段技能、保存阶段文档、复盘、快照、导出权利要求/说明书/附图/提交包。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
  entrypoint: "true"
---

# Patent Pipeline Controller

这是整套专利撰写流程的**唯一推荐入口**。当用户希望从技术方向、产品痛点、研发方案、商业场景或竞品启发出发，推进到中国发明专利或实用新型专利的提交前材料包时，使用本技能。

## 最高优先级工作规则

1. 始终把工作落到一个可复盘的项目工作区，而不是只在对话中输出结论。
2. 每个阶段都必须保存 Markdown 阶段成果，并追加 `logs/worklog.md` 与 `logs/review-log.md`。
3. 每个阶段都必须列明：输入、假设、依据、结论、风险、下一步。
4. 不保证授权或无侵权；对法律结论、费用、提交规则、官方表格和期限，应提示核对官方最新信息或交由代理师确认。
5. 不因信息缺失而停止；能合理推进时先标注假设并生成待确认项。
6. 输出权利要求、说明书和提交包时，将其标记为“草案/提交前材料”，并保留专业审阅事项。

## 项目工作区

默认创建或复用：

```text
patent-workspace/<project-id>/
├── 00_project_brief.md
├── manifest.json
├── artifacts/
├── final-package/
├── figures/
├── logs/
├── reviews/
├── sources/prior-art/
└── snapshots/
```

可使用辅助脚本：

```bash
python3 scripts/patent_workspace.py init --title "<项目标题>" --type invention
python3 scripts/patent_workspace.py stage --project-dir <项目目录> --stage 07
python3 scripts/patent_workspace.py log --project-dir <项目目录> --stage 07 --summary "<复盘摘要>"
python3 scripts/patent_workspace.py snapshot --project-dir <项目目录>
```

如果脚本路径不可用，手动创建同名目录和文档，仍需遵守同样的产物结构。

## 阶段调度表

| 阶段 | 应调用的技能 | 阶段产物 |
|---|---|---|
| 1 | `patent-stage-01-problem-modeling` | `artifacts/01_problem_definition_card.md` |
| 2 | `patent-stage-02-prior-art-research` | `artifacts/02_prior_art_search_report.md` |
| 3 | `patent-stage-03-innovation-brainstorm` | `artifacts/03_innovation_opportunity_and_solution_pool.md` |
| 4 | `patent-stage-04-debate-redteam` | `artifacts/04_debate_redteam_boundary_log.md` |
| 5 | `patent-stage-05-scoring-screening` | `artifacts/05_candidate_scoring_screening.md` |
| 6 | `patent-stage-06-engineering-design` | `artifacts/06_engineering_design_document.md` |
| 7 | `patent-stage-07-claims-layout` | `artifacts/07_claims_layout.md` and `final-package/02_claims.md` |
| 8 | `patent-stage-08-specification-drafting` | `artifacts/08_specification_and_abstract.md`, `final-package/03_specification.md`, `final-package/04_abstract.md` |
| 9 | `patent-stage-09-drawings` | `artifacts/09_drawings_plan_and_marks.md`, `figures/figure-list.md` |
| 10 | `patent-stage-10-filing-package` | `artifacts/10_submission_package_index.md`, `final-package/README.md` |
| 11 | `patent-stage-11-quality-review` | `artifacts/11_quality_review_checklist.md` |
| 12 | `patent-stage-12-execution-cadence` | `artifacts/12_execution_cadence_and_meeting_plan.md` |
| 13 | `patent-stage-13-portfolio-layout` | `artifacts/13_patent_portfolio_layout.md` |

`patent-artifact-recorder` 负责所有阶段的保存、版本、快照和复盘格式。`patent-agent-collaboration` 负责复杂阶段的多 agent 协作设计。

## 入口命令解释

### “开始项目”

1. 提取技术方向、场景、申请类型、已有资料、目标国家/地区。
2. 生成项目标题和 `project-id`。
3. 初始化工作区。
4. 创建 `00_project_brief.md` 与全部阶段模板。
5. 进入阶段 1。

### “继续阶段 N”

1. 读取 `manifest.json` 与已有阶段产物。
2. 检查前置阶段是否足够支撑当前阶段。
3. 调用对应阶段技能。
4. 保存阶段文档和复盘。
5. 更新下一阶段输入清单。

### “复盘阶段 N”

1. 读取阶段成果、工作日志、决策日志、审查意见。
2. 按“输入充分性、假设、证据、结论、风险、下一步”重构复盘。
3. 写入 `reviews/stage-N-retrospective.md`。
4. 若发现阻塞项，给出回退阶段和整改动作。

### “导出提交包”

1. 确认阶段 7、8、9、11 已完成。
2. 汇总 `final-package/`。
3. 生成 `artifacts/10_submission_package_index.md`。
4. 列出提交前必须人工确认的项目。

## 阶段门

- 阶段 1 未完成，不进入阶段 2。
- 阶段 2 未识别 D1 和区别特征，不进入阶段 7。
- 阶段 6 未提供实施例和支撑，不进入阶段 8。
- 阶段 7 未建立权利要求支持映射，不进入阶段 11。
- 阶段 11 有阻塞项，不输出“可提交”。

## 多 agent 协作

当用户要求“多 agent”“并行调研”“红队”“审查员视角”“竞争对手视角”，或任务规模较大时，调用 `patent-agent-collaboration`。常见协作：

- 阶段 2：专利文献 agent、非专利文献 agent、产品/开源 agent。
- 阶段 4：审查员 agent、竞争对手 agent、工程落地 agent。
- 阶段 7：宽保护 agent、授权稳定性 agent、侵权比对 agent。
- 阶段 11：专利性 agent、公开充分 agent、形式合规 agent。

所有 agent 输出必须合并进入阶段文档，冲突意见写入 `logs/decision-log.md`。

## 每阶段输出格式

每次完成阶段时，输出给用户：

```text
已完成：阶段 X - <名称>
已保存：<artifact path>
已记录复盘：<review path or logs/review-log.md>
关键结论：...
主要风险：...
建议下一步：阶段 Y - <名称>
```

## 质量标准

以 `references/QUALITY_GATES.md` 为准。若某阶段未达标，标记为 `needs-rework`，不要把它当作稳定输入。
