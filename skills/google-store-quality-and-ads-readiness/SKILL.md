---
name: google-store-quality-and-ads-readiness
description: 通用 Shopify DTC 独立站全渠道广告端（Google Ads/GMC 优质商店 + Meta Ads CAPI/评分）与技术 SEO/GEO 网站基建规范。覆盖 Google Top Quality Store、GMC 防封与 Feed 精细化、Meta Pixel/CAPI/EMQ/主页反馈分、Core Web Vitals 速度及全站 Schema/技术 SEO，系统性提升广告权重、降低 CPC/CPM 并夯实自然搜索底座。
scope: generic
version: "2.0"
updated: 2026-12-14
---

# 全渠道广告端（Google + Meta）与技术 SEO 网站基建规范（通用技能 v2.0）

Google Ads（Shopping / PMax / Search）、Meta Ads（FB / IG）与自然搜索（SEO / GEO）的流量成本与拿量权重，均由同一套**网站基建质量**决定。本技能建立零死角的跨渠道网站体检与长期提升标准。

---

## 一、Google Merchant Center（Top Quality Store 徽章）与防封红线

GMC 在域名级自动评估，总分达 **`Exceptional`** 可获 **Top Quality Store 徽章**（政策修改最长需 30 天生效）：

| 支柱 | 核心考核指标 | 高分与避坑实操 |
|---|---|---|
| **1. 配送体验（Shipping）** | Handling + Transit 时效、运费透明度/免邮门槛 | 按 `shipping_label` 拆分「现货/快发品」与「长周期定制品」，避免慢交期拖累全店；启用精准承运商时效 |
| **2. 退换体验（Returns）** | GMC 默认退货窗口（建议 ≥ 30 天）、退货费用 | GMC 与官网退换政策 100% 同步；定制类目须区分标准品退换与定制保障，严禁笼统标死「No Returns」 |
| **3. 浏览与购买体验（含电子钱包）** | 高清主图、访客结账、电子钱包、移动端可用性 | ① 主图 ≥ 1000px 无水印/无牛皮癣；② 开通 **PayPal / Google Pay / Apple Pay / Amazon Pay** 及 Shop Pay / BNPL；③ 支持免登录 **Guest Checkout**，并在 GMC `Business info → Accepted payment methods` **手动勾选申报**（防 Shopify 沙盒结账页导致爬虫漏抓） |
| **4. 商家与商品评分** | Seller Ratings 与 Shopping 商品星级 | 对接 Google Customer Reviews + 第三方评价（如 Trustpilot）+ 站内评价 App 的 Google Shopping Reviews Feed |
| **5. GMC 防封红线（Misrepresentation）** | 真实性、政策齐备、价格真实 | ① Footer 与 Contact 页具备真实可核实的实体地址/电话/邮箱；② 隐私/服务/物流/退换/账单政策齐全一致；③ 严禁虚假倒计时、虚假库存稀缺或永久虚标划线原价 |
| **6. Feed 精细化与一致性** | 价格/库存/属性 100% 同步 | 补齐 `google_product_category`、`product_type`、`color`、`material`、`size`、`custom_label_0~4`（按毛利/爆款/小样分层）、无 GTIN 定制品标 `identifier_exists=false`；价格库存与 Product JSON-LD 零差异 |

---

## 二、Google Ads 竞价端信号与账户卫生

1. **预期点击率（CTR）与转化率（CVR）**：直接决定 Ad Rank 与 CPC（靠高清主图 + 商品星级拉 CTR，靠 CRO 与速度拉 CVR）。
2. **转化信号纯净度**：开启 **Enhanced Conversions（增强型转化）**；**严禁多个 Purchase 动作同时设为 Primary 主转化**；单系列 30 天建议积累 ≥ `30` 笔干净主转化；小样与成品按真实金额回传并在 Feed 层隔离，防小样抢占成品预算。
3. **账户结构卫生**：PMax 配置 **Brand Exclusion（品牌词排除）** 防抢 Brand Search 功劳；定期清理搜索词与负向关键词；广告附加信息（Sitelinks / Callouts / 促销扩展）与当期活动同步。

---

## 三、Meta Ads（FB / IG）对网站的 6 项硬核要求

1. **Pixel + CAPI（Conversions API）双端去重与 EMQ ≥ `7.0–8.0`**：开启服务器端 CAPI（Shopify 官方渠道 Maximum Data Sharing），确保 `event_id` 严格去重，回传哈希后 email/phone/`fbp`/`fbc`，提升高客单受众匹配精度。
2. **域名验证（Domain Verification）与 AEM 事件链**：在 Meta Business Suite 完成域名验证，核查 `ViewContent → AddToCart → InitiateCheckout → Purchase` 全链路无漏报/报错。
3. **Meta Customer Feedback Score（主页顾客反馈评分 · 生死红线）**：1–5 分制；**低于 3 分惩罚推高 CPM，低于 2 分直接限投/封号**。核心依赖真实交期、实物无色差、清晰规格说明与 24h 客服响应。
4. **Catalog 目录实时同步与着陆页速度**：价格/库存/主图与网站实时一致；移动端加载 < `3s`、无强干扰弹窗，防止高跳出拉低广告 Quality Ranking。
5. **创意与落地页合规红线**：严禁夸大物理效果、虚假认证声明、误导性 Before/After 或暗示个人属性文案。
6. **跨渠道归因纪律**：Meta 含浏览归因，严禁与 Google ROAS 直接横比；跨渠道统一看 7 日+滚动 MER。

---

## 四、网站速度（Core Web Vitals）与全站技术 SEO / GEO 基建

### 1. Core Web Vitals 移动端硬门槛（同时影响 Google Ads 着陆页分 & SEO）
- **LCP ≤ `2.5s`**（首屏 Hero 图 WebP/AVIF + `fetchpriority="high"`，禁 `loading="lazy"`；视频延迟加载）
- **INP ≤ `200ms`**（精简选配器 JS、定期清理冗余第三方 Shopify App 全局脚本）
- **CLS ≤ `0.1`**（固定图框宽高比，防公告栏/星级/弹窗把加购按钮顶移）

### 2. Shopify 必查技术 SEO 5 项底盘（防权重分散与索引膨胀）
1. **根路径 Canonical 统一**：所有商品页卡片链接与 `rel="canonical"` 强制指向 `/products/<handle>`，严禁 `/collections/.../products/...` 重复收录。
2. **防止索引膨胀（Index Bloat）**：对无价值的筛选 Tag 页、排序参数 `?sort_by=`、站内搜索页 `/search?q=` 配好 `noindex` 或规范 Canonical；确保 `robots.txt` 不屏蔽购物车/结账页且 `sitemap.xml` 无 404/重定向链。
3. **全站 Schema 结构化数据矩阵**：
   - 首页：`Organization`（**必配 `sameAs` 关联 Houzz / Trustpilot / IG / Pinterest 官方页，强化 GEO 知识图谱**）+ `WebSite`；
   - 商品页 PDP：`Product` + `Offer`（含价格、库存、`shippingDetails`、`hasMerchantReturnPolicy`）+ `AggregateRating`；
   - 博客与教程：`Article`/`BlogPosting` + `FAQPage` + `BreadcrumbList` + 视频页 `VideoObject`。
4. **Collection 集合页商业大词承接**：核心品类集合页配备精准 H1、顶部简短导语 + 底部 200–400 词 SEO/GEO 选型说明与 FAQ（不把商品列表顶下去）。
5. **隐私与同意模式（Consent Mode v2 / CCPA）**：确保隐私政策、Cookie 提示与转化标签信号合规，避免再营销受众受限。

---

## 五、长期双周 / 月度巡检节拍

- **每 2 周**：查 GMC Store Quality Scorecard、Meta EMQ & Customer Feedback Score、核心 5 页移动端 CWV（LCP/INP/CLS）。
- **每月**：查 GSC 索引覆盖率 / Product Snippets 报错 / 404 死链、GMC Feed 拒登率（目标 < `1%`）、冗余 Shopify App 清理与 PMax 品牌词排除核对。
