---
name: patent-stage-07-claims-layout
description: 阶段七技能：将工程化技术方案转化为权利要求布局，设计独立权利要求、从属权利要求梯度、多主题保护、支持映射、审查风险和备选限定。
license: Internal-Use
compatibility: Designed for OpenAI Codex skills and plugin packaging. Prior-art research may need internet or patent database access.
metadata:
  version: "1.0.0"
---

# Stage 07 - 权利要求布局

## 输入

- `artifacts/06_engineering_design_document.md`
- `artifacts/02_prior_art_search_report.md`
- `artifacts/04_debate_redteam_boundary_log.md`

## 执行步骤

1. 提炼核心发明构思和区别技术特征。
2. 设计三层保护结构：核心独立权利要求、关键从属权利要求、实施例型从属权利要求。
3. 软件 / 系统类优先覆盖：方法、装置、电子设备、计算机可读存储介质、系统。
4. 机械 / 硬件类优先覆盖：产品结构、关键部件、连接关系、工作状态、替代结构。
5. 独立权利要求只放必要技术特征，避免把实施例细节全部塞入。
6. 从属权利要求形成保护梯度，覆盖参数、流程、模块、替代方式、防绕开方案。
7. 建立权利要求与说明书/附图支持映射。
8. 保存到 `artifacts/07_claims_layout.md`，并生成 `final-package/02_claims.md` 草案。

## 独立权利要求模板

```text
1. 一种【主题名称】，其特征在于，包括：
【必要技术特征 A】；
【必要技术特征 B】；
【必要技术特征 C】；
其中，【A、B、C 之间的协同关系】，以使得【解决的技术问题】并实现【技术效果】。
```

## 质量门

- 清楚、简要，得到说明书支持。
- 不缺少必要技术特征。
- 不过宽导致明显无法授权，也不过窄导致容易绕开。
- 不仅写结果，还要写实现手段。
- 术语与说明书、附图标记一致。

## Agent 协作

可使用：

- patent-claims-drafter：起草权利要求树。
- patent-red-team：从绕开和显而易见角度攻击。
- patent-quality-reviewer：检查清楚性、支持性、单一性。

## 复盘

记录权利边界取舍、缩窄原因、备选限定、需要说明书补充的内容。
