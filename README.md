# Patent Drafting Pipeline Codex Plugin

这是一套面向 **中国发明专利 / 实用新型专利** 的 Codex skills 工作流包，用于把一个技术方向、产品痛点、研发想法或竞品启发，逐步推进到可提交前检查的专利材料包。

本包不是法律意见，也不能替代执业专利代理师或律师的最终判断。它的目标是把技术挖掘、现有技术调研、创新设计、权利要求布局、说明书撰写、附图规划、提交前质量审查和复盘记录标准化。

## 结构

```text
patent-drafting-pipeline/
├── .codex-plugin/plugin.json        # Codex 插件清单，指向 ./skills/
├── skills/                          # Agent Skills，每个技能都有 SKILL.md
│   ├── patent-pipeline-controller/  # 主控入口技能
│   ├── patent-artifact-recorder/    # 阶段文档保存与复盘技能
│   ├── patent-agent-collaboration/  # 多 agent 协作说明技能
│   └── patent-stage-*/              # 13 个阶段技能
├── assets/templates/                # 阶段成果 Markdown 模板
├── codex-agents/                    # 可选 Codex custom agent TOML
├── scripts/                         # 本地辅助脚本
└── references/                      # 流程、产物、协作、质量标准说明
```

## 安装方式

### 方式 A：作为 Codex 插件使用

保留本目录结构，插件入口是：

```text
.codex-plugin/plugin.json
```

`plugin.json` 已将技能目录设置为 `./skills/`。

### 方式 B：作为仓库级 skills 使用

把 `skills/` 下的各个技能目录复制到你的仓库：

```text
$REPO_ROOT/.agents/skills/
```

如果希望使用自定义 subagents，把 `codex-agents/*.toml` 复制到：

```text
$REPO_ROOT/.codex/agents/
```

或复制到个人目录：

```text
~/.codex/agents/
```

## 推荐入口

在 Codex 中优先显式调用主控技能：

```text
$patent-pipeline-controller 开始一个中国发明专利项目：技术方向是……，应用场景是……
```

也可以从中间阶段继续：

```text
$patent-pipeline-controller 继续阶段 7：基于 artifacts/06_engineering_design_document.md 生成权利要求布局。
```

复盘某一步：

```text
$patent-pipeline-controller 复盘阶段 5：检查评分依据、保留/放弃决策和未解决风险。
```

## 输出目录约定

主控技能会要求 Codex 创建或复用如下项目工作区：

```text
patent-workspace/<project-id>/
├── 00_project_brief.md
├── manifest.json
├── artifacts/
│   ├── 01_problem_definition_card.md
│   ├── 02_prior_art_search_report.md
│   ├── 03_innovation_opportunity_and_solution_pool.md
│   ├── 04_debate_redteam_boundary_log.md
│   ├── 05_candidate_scoring_screening.md
│   ├── 06_engineering_design_document.md
│   ├── 07_claims_layout.md
│   ├── 08_specification_and_abstract.md
│   ├── 09_drawings_plan_and_marks.md
│   ├── 10_submission_package_index.md
│   ├── 11_quality_review_checklist.md
│   ├── 12_execution_cadence_and_meeting_plan.md
│   └── 13_patent_portfolio_layout.md
├── final-package/
├── figures/
├── logs/
│   ├── worklog.md
│   ├── decision-log.md
│   └── review-log.md
├── reviews/
└── snapshots/
```

每个阶段都应保存：阶段成果文档、关键假设、证据来源、决策记录、风险和下一步动作。`snapshots/` 用于保存阶段快照，方便回滚和复盘。

## 本地辅助脚本

初始化项目：

```bash
python3 scripts/patent_workspace.py init --title "基于多源传感融合的电池热失控预警方法" --type invention
```

创建或补齐某阶段模板：

```bash
python3 scripts/patent_workspace.py stage --project-dir patent-workspace/<project-id> --stage 02
```

追加复盘记录：

```bash
python3 scripts/patent_workspace.py log --project-dir patent-workspace/<project-id> --stage 05 --summary "调整创造性评分依据，保留方案 A、C。"
```

生成快照：

```bash
python3 scripts/patent_workspace.py snapshot --project-dir patent-workspace/<project-id>
```

校验技能 frontmatter：

```bash
python3 scripts/validate_skills.py .
```

## 阶段与技能映射

| 阶段 | 技能 | 主要产物 |
|---|---|---|
| 主控 | `patent-pipeline-controller` | 项目工作区、流程状态、阶段调度 |
| 保存/复盘 | `patent-artifact-recorder` | 阶段文档、日志、快照、复盘记录 |
| Agent 协作 | `patent-agent-collaboration` | 并行调研、红队、权利要求审阅协作记录 |
| 1 | `patent-stage-01-problem-modeling` | 问题定义卡 |
| 2 | `patent-stage-02-prior-art-research` | 现有技术检索报告 |
| 3 | `patent-stage-03-innovation-brainstorm` | 创新机会与方案池 |
| 4 | `patent-stage-04-debate-redteam` | 争辩记录与防绕开清单 |
| 5 | `patent-stage-05-scoring-screening` | 候选方案评分表 |
| 6 | `patent-stage-06-engineering-design` | 技术方案工程化设计文档 |
| 7 | `patent-stage-07-claims-layout` | 权利要求布局与权利要求书草案 |
| 8 | `patent-stage-08-specification-drafting` | 说明书、摘要草案 |
| 9 | `patent-stage-09-drawings` | 附图方案、附图标记表、Mermaid 草图 |
| 10 | `patent-stage-10-filing-package` | 提交文件包索引 |
| 11 | `patent-stage-11-quality-review` | 质量审查 Checklist 与整改项 |
| 12 | `patent-stage-12-execution-cadence` | 团队执行节奏与会议计划 |
| 13 | `patent-stage-13-portfolio-layout` | 专利组合布局路线图 |

## 复盘原则

每一步完成后都要回答：

1. 本阶段输入是否充分？
2. 采用了哪些假设？哪些尚未验证？
3. 关键判断依据是什么？
4. 哪些内容应进入下一阶段？
5. 哪些内容需要回退重做？
6. 竞争对手可能如何绕开？
7. 审查员可能如何质疑？

## 注意事项

- 现有技术检索需要尽量引用可核验来源，并区分专利文献、论文、开源项目和产品资料。
- 涉及当前法律、审查指南、费用、表格、提交系统规则时，应核对官方最新信息。
- 权利要求、说明书和提交文件应由专业代理师或律师进行最终审阅。
