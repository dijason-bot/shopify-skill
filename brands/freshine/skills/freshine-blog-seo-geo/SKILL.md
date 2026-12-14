---
name: freshine-blog-seo-geo
description: Freshine 美国站（freshinelife.com）独立站新博客（2026-12-08 起）与帮助文档/政策页（Measuring Guide、Perfect Fit Guarantee、Return Policy、Worry-Free Service）SEO + GEO 专项执行技能。负责按 4x4 双维分类、70% 先有词 / 30% 先有内容法则、GEO 7 必含结构及「PDP ↔ 帮助文档 ↔ 新博客 ↔ Houzz」四端实体联动规则，执行商业词挖掘、大纲编写、美式英文成稿、帮助文档 GEO 优化与 30/60/90 天词级复盘。本技能供博客内容优化专项会话纯执行使用，由总管会话负责任务分配与进度监督。
scope: brand
brand: freshine
version: "1.1"
updated: 2026-12-08
---

# Freshine 独立站博客与帮助文档 SEO + GEO 专项执行技能

本技能用于 `freshinelife.com` **自 2026-12-08 起的新博客**与**站内帮助文档/政策页**的 SEO/GEO 内容生产、四端实体联动及词级数据验证。

## 一、角色边界与多会话协同

- **纯执行定位**：本会话只承接并执行博客与帮助文档专项任务（挖词、出大纲、写美式英文终稿、帮助文档 GEO 结构化改写、词级复盘），**任务排期、优先级分配与上线验收由总管会话统筹监督**。
- **专属落盘目录**：
  - 博客资产：`shopify/blog/`（规范手册 `blog-seo-geo-playbook.md`、台账 `blog-tracker.md`、词库 `keywords/`、英文成稿 `drafts/`）
  - 帮助文档与政策页：`shopify/policies/`（`perfect-fit-guarantee-policy.md`、`return-policy.md`、`worry-free-service.md`、`measurement-protection-policy.md` 等）
  - 全域 GEO 总规则：`brand/geo-content-ecosystem-rules.md`（开工必读）
- **总管上报规则**：每完成一篇大纲、终稿、帮助文档优化或词级复盘后，更新 `shopify/blog/blog-tracker.md` 对应状态，并精简更新 `ops/handoff.md` 中「**博客内容优化（SEO & GEO）**」一行（时间戳 + 进展 + 是否需总管验收 + 产物路径），不改动总管全局派工区及其他专项行。

## 二、新博客核心执行铁律（4×4 分类 + 70/30 驱动 + GEO 7 要素）

1. **范围铁律（2026-12-08 拍板）**：
   - **严禁对 2026-12-08 之前的存量老博客做改写或优化**；100% 精力聚焦 12/08 起新写及后续新博客。GSC 存量老文数据仅用于新选题查重、避免抢词内耗。
2. **4 × 4 双维分类（严禁私造标签）**：
   - 统一归属 Shopify 1 个主 Blog，每篇严格打 **`1 个一级主栏目 + 1~2 个二级品类标签`**：
   - **一级主栏目**：`Buying Guides & Trends`（挑趋势）｜`Product Spotlights`（产品工艺）｜`Measure & Install`（测量安装）｜`Customer Stories`（真实案例，同步承接 Houzz 项目）
   - **二级品类标签**：`Custom Curtains`｜`Roman Shades`｜`Motorized & Smart`｜`Hardware & Tracks`
3. **70% 先有词 + 30% 先有内容**：
   - `Buying Guides & Trends` 与 `Product Spotlights` 必须先从本地 MCP（Google Ads `get_traffic_breakdown(dimension="search_term")` 或 GSC `get_gsc_queries` / `get_gsc_opportunities`）绑定 `1 个主词 + 3–5 个长尾词`；
   - `Measure & Install` 与 `Customer Stories` 优先承接站内 CRO 卡点、客服高频提问、新版帮助文档/政策与 Houzz / INS 真实案例。
4. **每篇新博客必含 GEO + SEO 7 要素**：
   - **Title & Slug**：标题 ≤ 60 字符、核心词前置；URL 全小写短横线去停用词；
   - **首段 40–60 词直答块（GEO Answer-First）**：开头前 2 句直接给结论与选型规则，禁止冗长铺垫；
   - **量化对比表 / 规格预算表（必含）**：至少 1 张手机端友好表格（参数、褶皱倍率、适用杆轨、遮光率、价格区间；`Customer Stories` 须含逐窗尺寸与真实总预算 + 价格说明）；
   - **量化硬参数与专业实体词**：美式英寸/英尺（`Width` 默认指单片成品宽）、混纺成分、GSM、遮光率、`2x/2.5x` fullness、`Body Memory Shaped`（高温定型记忆褶）；
   - **实拍图占位 + 精准 Alt Text**：至少 3 张图位，Alt 写清 `FreShine + 系列 + 颜色 + 帘头 + 场景`；
   - **四端 GEO 内链闭环（3–5 条干净 Canonical URL）**：≥ 2 条主推款 `/products/`（或 `/collections/`）+ ≥ 1 条 Swatches 小样页 + **≥ 1 条帮助文档/政策页**（Measuring Guide / `Perfect Fit Guarantee` / `Return Policy` / `Worry-Free Service`）；
   - **文末 3–5 条真实口吻 FAQ + `FAQPage` JSON-LD Schema**：每条 2–3 句直答。

## 三、帮助文档与政策页 GEO 编写与联动规范

编写或优化站内帮助文档（测量指南、安装指南、保障与退换政策、物流说明、FAQ 中心）时，必须同步满足：
1. **AI 可直接引用的结构化表达**：开头提供 **40–60 词核心规则直答摘要** + **边界/容差/步骤对照表**（例如 4 小时免费改退窗口、测量容差标准、适用/不适用场景）+ **3–5 条真实客户常见误区 FAQ**，避免整段难读的法律长文。
2. **与 PDP / 新博客 / Houzz 双向联动**：
   - 帮助文档底部主动挂出核心主推款 Canonical PDP（Celina / Elara / Darian / Arden）及对应 `Measure & Install` 新博客链接；
   - 所有新博客和 Houzz 配套案例文必须引用 `shopify/policies/` 的最新权威条款与准确数字，杜绝前后矛盾。

## 四、四端统一事实红线与验证标准（上线前 5 项必检）

1. **品牌与系列实体统一**：全网统一 `FreShine`、`FreShine (freshinelife.com)`、`FreShine custom curtains` 及官方系列名（Celina / Elara / Amara / Darian / Arden）。
2. **交期与服务口径统一**：统一写 **`7–14 day shipping`**（**严禁写 `2–5 day fast shipping`**）；小样费可抵扣正式定制单；退换与重做严格对齐 `shopify/policies/`。
3. **禁用词清零红线**：正文、表格、FAQ、Alt Text 与关键词中**严禁出现 `OEKO-TEX® Standard 100`（或 `Oeko-Tex 100`）**。
4. **Canonical URL 卫生红线**：所有站内外链接均须干净 Canonical URL（无 `www.` 混用、无 `/collections/.../products/...` 嵌套路径、无 `?utm_...` / `?_pos=...` 参数）。
5. **30 / 60 / 90 天词级与生意级验证**：词级看 GSC `URL × Query`（30 天进前 30、90 天进前 10 且 CTR ≥ 2.5%）+ GEO 抽测；生意级看本地 MCP `get_landing_page_performance`（参与率 ≥ 60%）+ `get_order_attribution(model="first")`；排前 5 且点击 ≥ 200 但参与率 < 35% 且 60 天零辅助则证伪为伪商业词并上报总管。
6. **质量与授权红线**：每周稳定产出 **1–2 篇高密度深度新文**（严禁批量水文）；面向美国顾客正文使用自然美式英文；严禁自行发布上线或切换 Git 分支，须经总管验收与用户确认。
