---
name: patent-stage-09-drawings
description: 阶段九技能：规划和草拟专利附图，选择系统架构图、流程图、模块图、结构图、数据流图等，生成附图标记表、Mermaid 草图和图文支撑关系。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 09 - 附图绘制

## 输入

- `artifacts/06_engineering_design_document.md`
- `artifacts/07_claims_layout.md`
- `artifacts/08_specification_and_abstract.md`（若已有）

## 执行步骤

1. 根据专利类型选择附图：软件/AI、机械结构、电路硬件、工艺材料、控制系统。
2. 规划图 1 至图 N：总体架构、方法流程、模块结构、数据/信号流、替代实施例、效果对比。
3. 生成附图标记表，确保与说明书术语一致。
4. 用 Mermaid 生成初步流程图/架构图草案，便于后续绘图工具重绘。
5. 建立每张图与权利要求/说明书章节的支撑映射。
6. 保存到 `artifacts/09_drawings_plan_and_marks.md` 和 `figures/figure-list.md`。

## 绘图原则

- 黑白可读，清楚简洁。
- 不出现营销文字。
- 不使用不必要的颜色、尺寸、装饰。
- 流程图步骤编号与说明书一致。
- 关键创新点应有单独图、局部放大图或关键流程图。

## Agent 协作

可使用 `patent-drawing-planner` 检查：

- 图是否支撑核心权利要求。
- 标记是否一致。
- 是否缺少替代实施例图。

## 质量门

- 附图编号连续。
- 附图标记统一。
- 摘要附图选择合理。
- 每个核心技术特征至少能在一处图或文字中得到支撑。

## 复盘

记录需要工程图细化的地方和需要代理师/制图人员确认的地方。
