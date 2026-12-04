---
name: dtc-daily-report
description: 通用高客单 Shopify DTC 每日经营分析与高管级日报制作技能。适用于需要深度复盘每日/盘中经营数据、执行三因子对数增长拆解、红绿灯异常诊断、广告转化周期校准、全店 MER 评估与可执行行动闭环的任意 Shopify DTC 品牌。
scope: generic
version: "2.0"
updated: 2026-11-26
---

# Shopify DTC 每日经营分析与决策指导（通用技能）

本技能将独立站日常“看数”升级为**有商业洞察、有口径洁癖、能直接指导当天 P0/P1/P2 行动**的高管级经营决策系统。执行特定品牌任务时，配合 `brands/<slug>/BRAND.md` 读取该品牌的 SKU、时区与接口契约。

## 4 步标准工作流

1. **读动态状态（规则与状态分离）**：先读取工作区当期大促排期与昨日交接台账（`ops/current-campaign.md`、`ops/handoff.md`），确认昨日巡检闭环与当期活动节点。
2. **确定性脚本取数与对账（零幻觉）**：
   - 所有比率、漏斗、折扣分摊与对账恒等式优先由确定性脚本计算，禁止口算或编造字段；
   - 严守数据源时区与同步边界：绝不把未收口会话表与完整日订单混算 CVR，绝不跨时区硬算平台 ROAS。
3. **6 维 DTC 深度诊断**（详见 [dtc-diagnostic-playbook.md](references/dtc-diagnostic-playbook.md)）：
   - 增长动力拆解（三因子对数分解 `Δln(GMV) = Δln(会话) + Δln(转化率) + Δln(客单价)` + 订单量/客单金额拆解）；
   - 收入质量与风险（正式单 vs 样品单、Top 3 大单集中度警戒、新客 vs 老客）；
   - 转化漏斗与选配阻力（同源四步漏斗分母校验、GA4 商品漏斗埋点倒挂排查）；
   - 样品/线索引擎与 EDM 自动化效率（自动化 vs 群发每千封产值）；
   - 全渠道 MER 与转化周期校准广告看板（详见 [ads-maturity-calibration.md](references/ads-maturity-calibration.md)）；
   - 真实折扣强度、高毛利附购服务与广告后贡献毛利守护。
4. **交付 8 页高管级日报 + 行动闭环**（详见 [report-spec.md](references/report-spec.md)）：
   - 每页主标题必须是一句带数字或明确判断的商业结论句；
   - 必含「昨日巡检闭环」「今日仅做 3 项高杠杆动作（P0/P1/P2）」「1 条结合当日数据的 DTC 精进短课」「数据边界声明」。

## 铁律红线

- **不越界下结论**：小样本（分母 `<50`）、未满期归因、Top 3 集中度 `>45%`、缺失可变成本时，必须显式写出「不能下什么结论」及「待补什么证据」。
- **跨渠道比较口径**：严禁把含浏览归因的 Meta ROAS 直接与 Google Search/Shopping ROAS 横比；跨渠道统一看 **7 日+滚动全店 MER**。
- **零排版瑕疵**：导出 PDF 后视觉检查中文渲染、表格换行、对账恒等式与 1:1 精确分页。

## 参考文档与通用资产

- [DTC 6 大诊断模型](references/dtc-diagnostic-playbook.md)
- [Google Ads 转化周期校准方法论](references/ads-maturity-calibration.md)
- [8 页 A4 日报结构与红绿灯规范](references/report-spec.md)
- 通用报告资产：[daily_report.html](templates/daily_report.html) · [render_report.py](scripts/render_report.py) · [report_config.example.json](config/report_config.example.json)
