---
name: freshine-ads-operations
description: Freshine 美国站（freshinelife.com）全渠道广告投放与风控专属技能（Google Ads + Meta Ads）。组合调用通用层 `dtc-ads-operations`（v1.0）与 `freshine-google-store-quality`（v2.0），固化 Freshine 广告修改原则、美西/香港跨时区口径、7日MER阈值及当前系列分工。
scope: brand
brand: freshine
version: "1.0"
updated: 2026-12-14
---

# Freshine 全渠道广告投放与风控技能（v1.0）

本技能组合调用通用层 `dtc-ads-operations`（v1.0）与基建层 `freshine-google-store-quality`（v2.0），专用于规范 **Freshine（`freshinelife.com`）** 的 Google Ads 与 Meta Ads 日常投放决策、修改风控与数据复盘。

---

## 一、Freshine 广告修改不可逾越的 2 条铁律

1. **单日改动上限**：同一天修改的广告系列 **≤ `2` 个**，且 **≤ 当前在投系列总数的 `50%`**（当前 3 个在投系列：`PLA-0730`、`Sales-Performance Max-ALL`、`Sales-Search-Brand`，即**单日最多只能改 `1` 个系列**）。
2. **冷却锁定期（MCP `get_campaign_structure` 自动校验 `changes[]`）**：
   - **3 天硬锁**：任何系列调整后 **72 小时内严禁重复改动**；
   - **7 天软冷却**：调整后 **1 周内尽量不调**，优先观察 2–3 天及以上完整数据再判断。

---

## 二、时区、MER 护栏与在投系列分工

- **时区口径**：Shopify / GA4 为美西时间（`America/Los_Angeles`），Google Ads 为香港互动日（`Asia/Hong_Kong`），不可直接用美西当日 GMV ÷ 香港当日花费算 ROAS。
- **全渠道 MER 护栏**：近 7 个完整日滚动 **MER 目标 `≥ 2.5`**，**警戒线 `< 2.0`**，**红线 `< 1.8`**（触发红线须立刻排查具体拖累系列并结合冷静期单点止血）。
- **Google Ads 主力系列分工**：
  - `PLA-0730`（标准 Shopping）：高意向成品主引擎，严控小样抢量；
  - `Sales-Performance Max-ALL`：扩量系列，须开启 **Brand Exclusion** 且用 `custom_label` 隔离 `\$1.99` 小样 SKU；若 7 日表观 ROAS 明显拖垮全店 MER，优先在冷静期满后单点压预算；
  - `Sales-Search-Brand`：品牌词防守，守护高转化品牌检索。
- **Meta Ads 纪律**：不拿 Meta 1d-view ROAS 横比 Google；严守 `EMQ ≥ 7.5` 与主页反馈分 `≥ 4.0`（底线 `3.0`）；广告创意与落地页**严禁出现 `OEKO-TEX® Standard 100`**，交期口径统一 `7–14 day`。

---

## 三、与总管及网站基建的联动节拍

- **每日早盘**：通过 `ops/scripts/collect_ops_digest.py` 自动输出在投系列过去 7 天变更记录与锁定期状态，杜绝违规连改。
- **每周一复盘**：结合周一 CRO 漏斗报告（如加购→结账、结账→支付转化率）判断广告下滑究竟是流量问题还是站内结账/支付阻断，并按 `freshine-google-store-quality` 持续优化 GMC 优质商店分与 Meta 反馈分。

---

## 四、吸收自上游 Wiki 的官方投放口径与诊断门禁（2026-12-30 同步）

> 源自只读镜像 `vendor/wiki/concepts/common/ads-budget-change-impact.md` 与 `diagnostic-priority.md`（均基于 Google Ads 2026-12 官方文档）：

1. **Google Smart Bidding vs Meta 学习期差异（拒绝混用旧归因）**：
   - **Google Ads（2026-12 口径）**：调整日预算、tROAS/tCPA、定向或素材 **不清空历史数据、不触发 `Learning` 状态**（前 3 项下次竞价立即生效）；只有 **新建/重启出价策略、增删系列/组/词、大幅改转化目标** 才触发 **`≤ 7 天` Learning**。
   - **真正掉量风险**：大幅提紧 tROAS 会**下次竞价直接等比例缩量**甚至引发数据饥饿；同一转化周期内反复改目标会向算法发冲突指令；无目标 Maximize 猛调预算会抬高边际成本。
   - **Meta Ads**：大幅改预算/受众/优化目标/素材**仍可能重置 Learning Phase（约 7 天 / 50 次优化事件）**，须坚持阶梯式调整且不与 Google 同周大动。
2. **订单/ROAS 骤降排查优先级与双门禁**：
   - **双门禁**：① **过期门**（先声明各源截止日期，数据延迟未到不拿更早一天冒充）；② **样本网**（小样本/转化延迟未跑完标「样本不足」，用滚动基线 + 上一期双参考）。
   - **6 步排查序**：`1. 广告预算/目标与实花` → `2. 节假日/市场行情` → `3. 平台/网关公告` → `4. GA4 会话真实暴跌` → `5. Shopify CR 崩塌` → `6. 站内技术故障`（禁反复把已知的 GA4 覆盖率偏低当主因）。
