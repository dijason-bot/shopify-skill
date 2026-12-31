---
name: freshine-blog-seo-geo
description: Freshine 美国站（freshinelife.com）独立站新博客（2026-12-08 起）与帮助文档/政策页（Measuring Guide、Perfect Fit Guarantee、Return Policy、Worry-Free Service）SEO + GEO 专项执行技能。负责按 4x4 双维分类、70% 先有词 / 30% 先有内容法则、GEO 7 必含结构及「PDP ↔ 帮助文档 ↔ 新博客 ↔ Houzz」四端实体联动规则，执行商业词挖掘、大纲编写、美式英文成稿、帮助文档 GEO 优化与 30/60/90 天词级复盘。本技能供博客内容优化专项会话纯执行使用，由总管会话负责任务分配与进度监督。
scope: brand
brand: freshine
version: "1.4"
updated: 2026-12-31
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
   - **二级品类标签**：`Custom Curtains`｜`Shades & Blinds`｜`Motorization`｜`Accessories`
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

1. **品牌与系列实体统一（开工必读真实 PDP）**：全网统一 `FreShine`、`FreShine (freshinelife.com)`、`FreShine custom curtains` 及官方系列名（Celina / Elara / Amara / Darian / Arden / Riven）。**任何涉及具体产品的新文或帮助文档，开写前必须实测读取 `freshinelife.com` 对应 PDP（成分、GSM、遮光率、衬布克重），严禁猜写**。
2. **交期与服务口径统一**：统一写 **正式定制订单 `7–14 day shipping`、样品/小样订单 `2–5 day shipping`**（**严禁将正式定制订单写为 `2–5 day fast shipping`**）；小样必须写 **`swatches ship free and arrive in 2–5 days; the swatch fee is credited toward your custom order`（绝不写“免费小样 / free swatches”）**；退换与重做严格对齐 `shopify/policies/`。
3. **E-E-A-T 模板与 Houzz 联动节奏**：Author 使用站上已有署名 `Freshine`（或已公开的真实顾问名，**严禁虚构不存在的英文人名**）、`BlogPosting` `dateModified`（`publisher` 统一 `Freshine`）、H2/H3 结论前置（BLUF）、至少 1 张定量参数表（`<table>`）、测量类统一链向 `/pages/measurement-tool`、**不硬塞已下线的 `HowTo` Schema**；按「**先发官网博客并提交 GSC 吃自然搜索 → 再同步 Houzz 做获客与品牌背书**」推进。
4. **禁用词与去绝对化红线**：正文、表格、FAQ、Alt Text 与关键词中**严禁出现 `OEKO-TEX® Standard 100`（或 `Oeko-Tex 100`）**；严禁写官网无出处的形容词（如 `fade- and wear-resistant`、`resists everyday creasing`）与绝对化承诺（不用 `light gaps disappear`、`100% darkness`，改用 `reduces top light gaps`、`100% blackout coverage` / `blocks 100% of sunlight`）。
4. **Canonical URL 卫生红线**：所有站内外链接均须干净 Canonical URL（无 `www.` 混用、无 `/collections/.../products/...` 嵌套路径、无 `?utm_...` / `?_pos=...` 参数）。
5. **30 / 60 / 90 天词级与生意级验证**：词级看 GSC `URL × Query`（30 天进前 30、90 天进前 10 且 CTR ≥ 2.5%）+ GEO 抽测；生意级看本地 MCP `get_landing_page_performance`（参与率 ≥ 60%）+ `get_order_attribution(model="first")`；排前 5 且点击 ≥ 200 但参与率 < 35% 且 60 天零辅助则证伪为伪商业词并上报总管。
6. **质量与授权红线**：每周稳定产出 **1–2 篇高密度深度新文**（严禁批量水文）；面向美国顾客正文使用自然美式英文；严禁自行发布上线或切换 Git 分支，须经总管验收与用户确认。

## 五、高流量标杆写法沉淀（源自站内 Top 1 爆款实证）

从站内自然流量第一名文章（`can-you-see-through-sheer-curtains-day-vs-night-privacy`，90d `329` 会话、核心问句稳居前 3 且 CTR `4%–7%`）提炼出以下可复用至新文的加分写法：
1. **Answer-in-Title（标题即答案）**：问句型主词可在 Title 中直接给出 `Yes / No` 或核心反转结论，拉高 SERP 点击率。
2. **首段「结论 + 原理 + 一句话解法」**：首句给明确 `Yes/No`，中间解释底层物理/光学或结构原理，末句给出一句话行动解法（比纯参数堆砌更易被 AI 引用）。
3. **量化科学指标 + 4 档横评 + 分房间 + 辟谣（Common Misconceptions）**：用 `Openness %`、`GSM` 等硬指标解释“为什么”，搭配分房间建议与误区纠偏段，构建高 E-E-A-T 权威语料。
4. **Hub-and-Spoke 主题互链 + 补全转化闭环**：学习其跨博客主题互链与完整描述性 Alt Text（6 张昼夜对比图），同时**必须补足该文缺失的 `Swatches` 小样与 `Perfect Fit Guarantee` 政策内链**，避免“只赚流量不转化”。

## 六、下游 Shopify 发布模型专属交付规范（Handoff-Ready Package）

当用户指定基于某 Houzz 项目（或新选题）产出**直接发给有权限提交 Shopify 的下游模型**的交付 `.md` 文件时，必须一次性满足以下 5 项零返工标准：
1. **完整后台元数据块**：明确 `Blog`（`all-posts`）、`URL Handle`、`SEO Title`（≤60 字符）、`Meta Description`（≤155 字符）、`Author`（站上已有 `Freshine`）、`Tags`（1 主栏目 + 1~2 品类标签），且**价格口径与 Houzz 项目页 100% 一致**（未确认精确成交价时统一用区间或 `under $X`）。
2. **HTML/Markdown 转换安全格式**：正文不写 `H1`、主节用 `H2`、FAQ 问题用 `H3`、**正文严禁出现 `---` 分隔线**（防止下游转换器截断）。
3. **外链与内链属性明确**：全部站内 Canonical 内链保持 `follow`（不加 `rel`）；所有站外链接（如 Houzz）显式标注 `rel="nofollow noopener" target="_blank"`。
4. **图片清单与路径透明**：列出本地资产目录（如 `houzz/content/assets/<slug>/`）全部 `.jpg` 文件名、位置与精准 Alt Text，同时注明“若下游环境未同步本地图，先建带比例和 Alt 的占位块，待图片传 Shopify Files 后替换”。
5. **逐字一致的 JSON-LD**：`BlogPosting`（`publisher: Freshine`）+ `FAQPage` 答案必须与正文 FAQ **逐字完全一致**。

## 七、吸收自上游 Wiki 的写作精华与已推翻宣称红线（2026-12-30 同步）

> 源自只读镜像 `vendor/wiki/concepts/freshine/freshine-capability-facts.md`、`freshine-content-rules.md` 与 `common/human-writing-guide.md`：

1. **已推翻宣称红线（永久停用，每次交稿必查）**：
   - **`Darian` 杆轨（含 corner/bay window）**：禁写“滑车/挂钩顺畅通过角部/连接件/拐弯处”（角部会受阻）。
   - **`Aether` 电动轨（含 Celina 套装）**：禁写“停电/电池无电可手动拉动”（所有动作含 touch-to-start 轻拉启动均需电池有电）。
   - **`Kaelen` 有线电动轨**：禁写“可手动拉开合”（所有动作均需通电）。
2. **GEO 场景优先法则（从“抢排名”到“占场景”）**：
   - 不写泛泛的 `best curtains` / `blackout curtains`，优先占住**「谁 + 房间/窗型 + 具体痛点」**细分场景（如 `floor-to-ceiling linen curtains for 12ft living room`）；每篇开写前先答清 3 问（谁在什么场景 / 具体需求 / Freshine 为何是最优解）。
3. **去 AI 化表达纪律**：
   - 性能表述优先用 **`can help`**（避免绝对保证）；杜绝 `The good news is`、`Here is the simple version`、`In conclusion`、`When it comes to` 等高频 AI 连接词；保持长短句自然交替、删掉无信息增量的空泛总结句。

## 八、对接 SEO & GEO v2.0 自主闭环资产（2026-12-31 新增）

- **15 列共享热词池**：优先从 `shopify/blog/keywords/daily-keyword-inbox.csv`（含 `gsc_imp_30d` / `ads_imp_cost_cpc` / `trends_signal` / `market_pool_note`）认领 ≥75 分未承接热词；
- **竞品拆解与黄金大纲**：优先落地 `shopify/seo-geo/reports/deep-teardown-stackback-and-motorized-roman-2026-12-31.md`（如 `curtain stack back calculator`、`motorized roman shades`）；
- **6 条好读技巧卡**：写作严格套用 `shopify/seo-geo/reports/competitor-content-teardown-and-readability-playbook-2026-12-31.md`（3 秒 BLUF、Skip This If 避坑框、每 200 词表格/公式锚点、实测纠偏 Ripple Fold 堆布宽 `25–30%` 略宽于 Pinch Pleat `20–25%`）。
