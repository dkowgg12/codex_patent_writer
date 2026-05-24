---
name: patent-artifact-recorder
description: 保存和复盘技能：在专利 pipeline 中创建、更新、版本化每个阶段的 Markdown 成果，维护 worklog、decision-log、review-log、snapshot，并保证每一步可追溯、可复盘。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Artifact Recorder

用于所有阶段的文档保存、版本管理、日志、快照和复盘。主控技能或阶段技能在完成任何实质输出后，都应使用本技能的规则。

## 产物保存原则

1. 所有阶段产物保存为 Markdown。
2. 文件名固定，便于后续阶段引用。
3. 不覆盖关键结论；需要修改时，在“变更记录”说明修改原因。
4. 重要阶段完成后创建 snapshot。
5. 未验证的信息必须标记为“假设”或“待确认”。

## 标准元信息

在每个阶段文档顶部保留：

```yaml
---
project_id: ""
project_title: ""
stage: ""
artifact: ""
version: "v0.1"
status: "draft | under-review | accepted | needs-rework"
created_at: ""
updated_at: ""
owner: "Codex"
source_inputs: []
linked_artifacts: []
---
```

## 固定区块

每个阶段文档至少包含：

1. 阶段目标
2. 输入材料
3. 关键假设
4. 执行过程摘要
5. 阶段成果
6. 决策记录
7. 风险与不确定性
8. 下一阶段输入
9. 复盘问题
10. 变更记录

## 日志规则

### worklog

每次执行动作追加到：

```text
logs/worklog.md
```

字段：时间、阶段、动作、输入、输出、操作者。

### decision-log

凡是出现“选择 A 而不是 B”“放弃某方案”“缩窄权利要求”“改变发明构思”的决策，追加到：

```text
logs/decision-log.md
```

字段：时间、阶段、决策、理由、影响、待验证事项。

### review-log

每个阶段完成后追加到：

```text
logs/review-log.md
```

字段：时间、阶段、复盘问题、结论、后续动作。

## 复盘模板

```markdown
# Stage <N> Retrospective

## 1. 本阶段输入是否充分

## 2. 使用了哪些假设

## 3. 关键判断依据

## 4. 输出是否达到阶段门

## 5. 风险与未解决问题

## 6. 是否需要回退

## 7. 下一步动作
```

## 快照规则

当完成阶段 2、5、7、8、11 时，建议生成快照：

```bash
python3 scripts/patent_workspace.py snapshot --project-dir <项目目录>
```

快照用于复盘和回滚，不能替代当前工作区。

## 输出给用户

保存后简要告知：

- 保存路径
- 更新了哪些日志
- 当前阶段状态
- 下一步建议
