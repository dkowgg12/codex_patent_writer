# AGENTS.md

当本仓库被 Codex 打开时，涉及专利撰写、发明挖掘、现有技术调研、权利要求、说明书、附图或提交前检查的任务，优先使用 `$patent-pipeline-controller`。

## 默认约定

- 所有项目产物写入 `patent-workspace/<project-id>/`。
- 每个阶段必须更新 `artifacts/` 和 `logs/`。
- 不输出“保证授权”“保证无侵权”等法律结论。
- 涉及当前官方规则、费用、期限、表格和提交系统时，核对官方最新来源。

## 复盘

每次阶段完成后，必须追加：

- `logs/worklog.md`
- `logs/review-log.md`
- 必要时 `logs/decision-log.md`
