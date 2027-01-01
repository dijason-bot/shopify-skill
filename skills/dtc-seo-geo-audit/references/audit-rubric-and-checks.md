---
title: DTC SEO & GEO 通用核查细则与评分尺
scope: generic
version: "1.1"
updated: 2027-01-01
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

## 6. AI 搜索新生态内容、可读性与站外评论规范（v1.1）

针对 **长查询对话式搜索（AI Mode ~3x 传统查询长度）**、**时效性/意图排序（ChatGPT Search）** 及 **外部 AI 购物助手直推大平台标品** 三大变化，通用 DTC 内容与站外互动统一遵守以下 6 条标准：

1. **优先采集三类高杠杆热词**：
   - **多约束长尾问句（每日 10+ 目标）**：含 3 个及以上限定维度（空间/尺寸/安装障碍/材质/对比）；
   - **年度/时效趋势词**：标题与首段锚定真实当期年份，季度刷新并同步可见 `Last Updated` 与 `BlogPosting.dateModified`；
   - **非标护城河对比词**：切入大平台通用标品/改装件难以解决的高客单非标场景，输出诚实分流对比。
2. **开头 3 秒直给裁决（BLUF）**：拒绝铺垫废话，直接给出适用结论或分流标准（谁适合 A / 谁适合 B）。
3. **主动写「Skip This If... / 什么时候别买它」**：明确列出产品局限、物理前提与替代方案，显著提升真人信任度与 LLM 引用权重。
4. **多约束决策表 + 视觉呼吸感**：手机端每段 ≤ 3 行（30–50 词），每 200 词插入一个速查表、公式、微工具或避坑框；遇社区常见误区须用实测/行业图表纠偏。
5. **非标定制 vs 平台标品诚实对比公式**：大方承认标品在轻负载/低预算/快装场景的价值，再把重负载、超规格、隐藏式与专业保障场景锚定到定制 DTC 方案。
6. **站外共识源与人话评论公式**：
   - **YouTube**：优先产 3–6 分钟实测/对比视频，上传人工校对 `.srt` 字幕、Chapters 与干净 Canonical 外链；
   - **Reddit / Quora 与评价回复**：采用 `1 句直接判断 + 2–3 条定量数字/避坑理由 + 透明身份披露（适用时）`，严禁水军与客服套话。
