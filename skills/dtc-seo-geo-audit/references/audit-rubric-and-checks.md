---
title: DTC SEO & GEO 通用核查细则与评分尺
scope: generic
version: "1.0"
updated: 2026-12-28
---

# DTC SEO & GEO 通用核查细则（References）

## 1. AI 爬虫放行基线（`robots.txt.liquid`）

| 爬虫 User-Agent | 归属平台 / 用途 | 推荐策略 |
|---|---|---|
| `OAI-SearchBot` | OpenAI ChatGPT 搜索引用 | **Allow** |
| `GPTBot` | OpenAI 检索/训练 | 按品牌策略评估（成长期建议 Allow） |
| `Claude-SearchBot` / `ClaudeBot` | Anthropic Claude 搜索/检索 | **Allow** |
| `PerplexityBot` | Perplexity 实时检索引用 | **Allow** |
| `Google-Extended` | Google Gemini / AI Overviews | **Allow** |

> 提醒：切勿在 `robots.txt` 粗暴屏蔽 Google Merchant Center 免费商品列表参数（如 `utm_content=sag_organic`），应通过干净根路径 `rel="canonical"` 收敛网页搜索权重。

## 2. Schema 现实预期与硬性规则

- **`HowTo` Schema**：Google 已下线富结果，全站严禁部署 `@type: "HowTo"`。
- **`FAQPage` Schema**：Google 已收紧/下线普通站点折叠富结果，部署目的限定为 **GEO / LLM 精准抽取问答实体**，不承诺出现 SERP 下拉摘要。
- **`BlogPosting`**：必须使用具象 `Person` 署名 + `datePublished` + `dateModified`，严禁使用 `"Admin"` 或泛组织名充当作者。
- **`ProductGroup` / `Offer`**：优先暴露 `additionalProperty`（材质/规格/关键性能）、`shippingDetails`（区分定制与小样交期）、`hasMerchantReturnPolicy`；评价星级由评论插件动态同步，严禁手写静态评分。
- **`Organization.sameAs`**：串联官方社媒、第三方评价与行业案例平台完整主页 URL（须人工校验 `200 OK`）。

## 3. 段落级 GEO 可引用性评分尺（Passage Citability · 1–5 分）

上线前抽检新内容的首段、参数对比段与每条 FAQ，目标均分 **`≥ 4.0 / 5.0`**：

| 分值 | 判据 |
|---:|---|
| **5** | 40–60 词独立成意 + 含明确品牌/产品实体 + 含具体定量参数 + 无营销空话 |
| **4** | 结论前置清晰，含具体事实或数字，仅缺 1 项次要限定词 |
| **3** | 意思正确，但依赖上下文或缺少定量支撑 |
| **2** | 偏泛泛科普或口语叙述，LLM 难以稳定摘录 |
| **1** | 营销腔、模糊表述或含矛盾参数（退回修改） |

## 4. Shopify 平台约束备忘

- **根 `/llms.txt`**：标准 Shopify 不支持直接上传或修改，请将品牌事实真源底稿发布为原生 HTML 页面（如 `/pages/brand-facts`），并配合 `Organization` / `ProductGroup` Schema 强化机器可读性。
- **全量巡检**：优先在 Shopify 后台 `Online Store → Preferences → Crawler access` 签发签名，进行无限制 Sitemap 扫描，重点清理嵌套商品链接（`/collections/.../products/...`）、空 Alt、冗余 App 拖慢 CWV 与禁词残留。

## 5. 依赖排序行动图格式（`ACTION-PLAN`）

每次全量体检统一按 `Critical (P0) → High (P1) → Medium (P2) → Low (P3)` 输出，每项含：`编号 | 问题描述与证据 | 依赖前置 | 建议责任角色 | 验收标准`。
