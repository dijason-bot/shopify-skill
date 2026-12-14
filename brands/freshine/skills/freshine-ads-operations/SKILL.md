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
