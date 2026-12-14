---
name: freshine-google-store-quality
description: Freshine 美国站（freshinelife.com）全渠道广告端（Google Top Quality Store/GMC + Meta Ads CAPI/反馈分）与技术 SEO/GEO 网站基建的长期运营专属技能。组合调用通用层 `google-store-quality-and-ads-readiness`（v2.0）。
scope: brand
brand: freshine
version: "2.0"
updated: 2026-12-14
---

# Freshine 全渠道广告基建（Google + Meta）与技术 SEO 长期运营技能

本技能组合调用通用层 `google-store-quality-and-ads-readiness`（v2.0），将 **Google 优质商店徽章 + Meta 高匹配/高反馈分 + 全站技术 SEO/GEO 底盘** 统一纳入 90 天长期运营目标，确保高客单定制窗帘（`\$800–\$1,100+`）的付费投放不失血、自然搜索稳复利。

---

## 一、Google 端（GMC Top Quality Store + Google Ads）Freshine 专属清零项

1. **交期分级防拖累**：GMC 中用 `shipping_label` 拆分「小样/现货杆轨配件（Darian/Arden）」与「`7–14 day` 定制布帘/罗马帘」，避免慢交期拖垮全店配送分。
2. **退换政策精确同步**：GMC 默认退货政策须与已上线的 `shopify/policies/return-policy.md` 及 `perfect-fit-guarantee-policy.md` 一致（区分标准品退换与定制品 4h 改退/免费重做），严禁填“不支持退货”。
3. **电子钱包手动申报**：支持免登录访客结账 + 开通 **PayPal / Google Pay / Apple Pay / Shop Pay**（按需评估 Amazon Pay 与高客单 BNPL 分期），**务必在 GMC `Business info → Accepted payment methods` 手动勾选申报**。
4. **GMC 防封与 Feed 精细化**：
   - 核查 Footer/Contact 真实实体联系信息与全套政策页一致、严禁虚假倒计时或永久虚标划线价；
   - 补齐定制品 `identifier_exists=false`、`material`/`color`/`size` 与 `custom_label` 分层，**将 `\$1.99` 小样 SKU 与成品大单隔离**防止小样抢占成品预算；
   - 确认 **PMax 已设 Brand Exclusion**（防抢 `Sales-Search-Brand` 功劳）+ 唯一主转化（`Google Shopping App Purchase`）+ 开启 Enhanced Conversions + Judge.me 商品星级同步。

---

## 二、Meta 端（Facebook / Instagram Ads）Freshine 专属清零项

1. **Pixel + CAPI 双端去重 & EMQ ≥ `7.5`**：核查 Shopify 官方 Facebook & Instagram 渠道开启 Maximum Data Sharing，确认 `Purchase` 等事件通过 `event_id` 严格去重、无重复计单。
2. **域名验证 & AEM 完整**：确认 `freshinelife.com` 已验证，全链路事件无报错；Catalog 与官网价格/库存实时同步。
3. **守护 Meta 主页顾客反馈分（≥ `4.0`，底线 `3.0`）**：严防因色差、单片/一对误解、配件遗漏导致 Meta 买家调研差评拉升 CPM 或限投。
4. **合规与归因红线**：广告创意与落地页**严禁出现 `OEKO-TEX® Standard 100`**、严禁夸大物理效果或虚假紧迫感；不拿 Meta 1d-view ROAS 横比 Google ROAS，跨渠道只认 7 日滚动 MER。

---

## 三、网站速度（CWV）与全站技术 SEO / GEO 专属清零项

1. **核心 5 页移动端 CWV 达标（LCP ≤ `2.5s` / INP ≤ `200ms` / CLS ≤ `0.1`）**：重点盯首页、`/collections/extra-long-curtains`、`Elara` / `Celina` / `Darian` PDP；治理定制选配器 JS 卡顿、清理冗余 Shopify App、首屏图 WebP + `fetchpriority="high"`。
2. **Shopify 重复 URL 与索引膨胀治理**：强制 Canonical 指向 `/products/<handle>`（禁止 `/collections/.../products/...`）；对无价值筛选 Tag、`?sort_by=`、`/search` 配 `noindex`/Canonical；确认 `robots.txt` 不拦截购物车/结账页。
3. **全站 Schema 矩阵补齐**：
   - 首页 `Organization` 配齐 **`sameAs` 关联 Houzz / Trustpilot / Instagram / Pinterest** 官方主页（强力加持 GEO 实体）；
   - PDP `Product` + `Offer` 补齐 **`shippingDetails` + `hasMerchantReturnPolicy`** + Judge.me `AggregateRating`；
   - 12/08 起新博客配 `Article` + `FAQPage` + `BreadcrumbList`（**严守不动 12/08 前老博客红线**）；新上线视频教程配 `VideoObject`。
4. **核心 Collection 集合页 SEO**：为 `Extra Long Curtains`、`Custom Linen Curtains`、`Roman Shades`、`Rods & Tracks` 等高商业大词集合页配置精准 H1 + 顶部简短导语 + 底部选型 FAQ（不把商品网格顶下去）。

---

## 四、90 天推进路线图与总管监督节拍

| 阶段 | 核心里程碑（产物落盘 `shopify/store-quality/`） | 验收标准 |
|---|---|---|
| **第 1 月（基线清零）** | GMC Scorecard 截图建档 + 手动勾选 GMC 电子钱包 + 核查 Meta CAPI/EMQ/反馈分 + 核心 5 页 CWV 测速 + GSC 索引/Schema 报错排查 + PMax 品牌排除核对 | 基线表落盘；GMC 拒登 < `1%`；Meta EMQ ≥ `7.5`、反馈分 ≥ `3.5` |
| **第 2 月（速度与结构攻坚）** | 清理冗余 App 将 3 大 PDP 移动端 LCP 压进 `≤ 2.5s`；GMC 拆分 `shipping_label` 与小样分层；补齐首页 `Organization sameAs` 与 PDP `shippingDetails/returnPolicy` Schema；升级核心集合页底部 FAQ | 3 大主力 PDP CWV 达标；Schema 零报错；GMC 短板项升级 |
| **第 3 月（冲刺徽章与复利验证）** | GMC 总分冲刺 **`Exceptional`** 拿下 **Top Quality Store 徽章**；复盘拿徽章前后 30 天 Google CPC/CTR、Meta CPM 与自然搜索流量变化 | 拿下并稳守优质商店徽章；形成双周固定体检闭环 |

- **总管监督节拍**：每 **2 周**在周一总管周报中复查 GMC Scorecard、Meta EMQ/反馈分与核心页 CWV；每 **月**查一次 GSC 索引/Schema/404 与冗余 App。
