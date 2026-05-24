---
name: patent-stage-13-portfolio-layout
description: 阶段十三技能：围绕核心技术、备选实施例、防绕开方案、后续改进、PCT/海外申请和商业秘密边界进行专利组合布局，输出申请路线图。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 13 - 专利组合布局

## 输入

- 主申请方案、从属实施例、防绕开方案、后续改进方案。
- 商业场景、竞品路线、海外市场、研发路线图。

## 执行步骤

1. 将方案分为核心案、防御案、改进案、外围案。
2. 判断哪些技术适合发明、实用新型、外观设计或商业秘密。
3. 识别可以分案或后续改进申请的主题。
4. 评估 PCT / 海外申请必要性和时间节点。
5. 建立组合地图：层级、申请主题、类型、覆盖场景、优先级、时机。
6. 保存到 `artifacts/13_patent_portfolio_layout.md`。

## 输出

- 专利组合地图。
- 分案/改进案候选。
- 海外/PCT 考虑。
- 商业秘密保留清单。
- 下一批申请主题。

## 质量门

- 主案覆盖核心商业场景。
- 防绕开案覆盖竞品替代路径。
- 不把应保密的 know-how 轻易公开。
- 海外申请节点需交由专业人员按最新规则确认。

## 复盘

记录组合空档、研发数据缺口、下次挖掘会主题。
