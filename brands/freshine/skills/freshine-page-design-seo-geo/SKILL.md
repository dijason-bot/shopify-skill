---
name: freshine-page-design-seo-geo
description: Freshine 美国站（freshinelife.com）网站页面设计、内容整理与站内内链优化专属技能。统筹集合页、专题落地页（如隔热+蛇形帘结合页、品牌故事、视频教程页）与 PDP 的排版结构、SEO/GEO 关键词承接、四节点双向内链矩阵（页面 ↔ 12/08起新博客 ↔ 帮助文档/协议 ↔ Houzz）、CWV 性能与 Freshine 合规红线。
scope: brand
brand: freshine
version: "1.1"
updated: 2026-12-24
---

# Freshine 网站页面设计与内容整理技能（SEO + GEO + 内链）

本技能用于 **Freshine 网站页面设计与内容整理专项会话**，承接全站商业落地页、集合页（Collections）、品牌故事、视频教程页及商品页内容重组，确保**视觉体验（CRO）+ 速度（CWV）+ 搜索收录（SEO）+ AI 引用（GEO）+ 站内互链**五位一体。

---

## 一、必须继承并遵守的 Freshine 上游规范

每次设计新页面或整理页面内容前，须对照以下本地权威文件（严禁自创冲突口径）：
1. **品牌总纲与红线**：`brand/freshine-charter-and-long-term-goals.md`（长期目标、语言分离、人工确认边界）
2. **四节点生态与内链规则**：`brand/geo-content-ecosystem-rules.md`（PDP ↔ 帮助/协议 ↔ 12/08 起新博客 ↔ Houzz）
3. **网站评级与技术 SEO/CWV 标准**：`.agents/skills/freshine-google-store-quality/SKILL.md`（LCP `≤ 2.5s` / INP `≤ 200ms` / CLS `≤ 0.1`、Canonical、Schema）
4. **博客与词库台账**：`shopify/blog/blog-seo-geo-playbook.md`、`shopify/blog/blog-tracker.md`、`shopify/blog/keywords/keyword-bank-2026-12-07.md`
5. **官方政策与信任保障**：`shopify/policies/README.md` 及 5 份正式协议（Perfect Fit、Return、Measurement Protection、Lifetime Warranty、Worry-Free）
6. **当期大促口径**：`ops/current-campaign.md`
7. **PDP 设计与跨品类衍生细则**：[references/pdp-design-and-geo-rules.md](references/pdp-design-and-geo-rules.md)（含 6 大原则底层逻辑、`How to Style`、Gemini 比对 Schema 与电动/捏褶/罗马帘衍生表）

---

## 二、页面设计与内容结构标准（5 项必含）

1. **首屏高转化布局（Above the Fold）**：
   - 唯一且精准包含核心 SEO 主词的 **H1**（不堆砌关键词）；
   - **GEO Answer-First 导语（40–60 词）**：首段直接说清“该页面/系列适合什么空间、核心材质/功能差异、价格/交期区间与核心保障”；
   - 清晰主 CTA（Shop Collection / Order Swatches / Measure Guide），不把商品网格顶到首屏以下过深位置；**严禁强干扰弹窗**（遵守 Google Ads `Answer 1722122` 着陆页体验规范）。
2. **量化选型对比表与参数模块**：
   - 面向定制窗帘高频决策点（遮光率 Blackout vs Light Filtering、帘头 Ripple Fold vs Pinch Pleat、交期 `7–14 day`、尺寸/超高窗拼接规则、适配杆轨 Darian / Arden）提供手机端不撑破排版的对比表。
3. **四节点双向内链矩阵（相互内链核心）**：
   - **向上/向品**：链接至高转化主力 PDP（如 Celina / Elara / Darian / Arden）与 `\$1.99` 小样入口；
   - **向信任**：链接至对应帮助文档（Measuring Guide）及 `Perfect Fit Guarantee` / `Return Policy` / `Lifetime Limited Warranty`；
   - **向内容（SEO+GEO 双向互喂）**：挂载 `2026-12-08` 起的新博客（`blog-tracker.md` 中的 B-01~B-07、H-10/H-11/H-13），同时在台账或新博客内反向补齐回链该专题/集合页；
   - **向案例**：关联对应 Houzz 实拍案例。
4. **结构化 FAQ 与 Schema 标记**：
   - 页面底部配置 **3–5 条真实买家痛点 FAQ**（每条 2–3 句直答，覆盖测量、单片/一对、洗护、交期、安装），同步输出对应的 JSON-LD Schema（`CollectionPage` / `Product` / `FAQPage` / `VideoObject` / `BreadcrumbList`）。
5. **移动端性能（CWV）约束**：
   - 首屏主图使用 WebP、合理宽高比防布局偏移（CLS `≤ 0.1`），首屏主图**禁止** `loading="lazy"`（配 `fetchpriority="high"`），不引入多余全局第三方脚本。

---

## 三、Freshine 绝对红线（零容忍）

- **官方品牌名**：`FreShine`（`freshinelife.com`）。
- **交期口径**：统一写 **正式定制订单 `7–14 day shipping`、样品/小样订单 `2–5 day shipping`**（小样费可抵扣定制单；绝不将正式定制单写为 `2–5 day`）。
- **参数真源与测量入口**：集合页/专题页引用的面料成分、GSM、遮光率与衬布参数须以 `freshinelife.com` 实时 PDP 为准；测量引导统一链向 `/pages/measurement-tool`。
- **绝对禁词**：全站任何页面、文案、Alt 文本、FAQ 中**严禁出现 `OEKO-TEX® Standard 100`**。
- **URL 与博客边界**：所有商品链接与 `rel="canonical"` 统一指向干净根路径 `/products/<handle>`（禁止 `/collections/.../products/...`）；**绝不改动 2026-12-08 之前的老博客**。
- **内外语言分离**：内部线框方案、内链映射表、验收清单使用简洁中文；面向美国顾客的页面文案、标题、Alt、Meta、FAQ 使用自然美式英文。
- **发布授权**：涉及 Shopify 线上主题发布、页面正式上线，必须先获得用户明确确认。
- **已推翻宣称永久停用（对齐 `vendor/wiki/concepts/freshine/freshine-capability-facts.md`）**：① `Darian` 杆轨禁写“滑车/挂钩顺畅过弯”；② `Aether` 电动轨（含套装）禁写“停电/无电可手动拉动”（含轻拉启动均需电池有电）；③ `Kaelen` 有线电动轨禁写“可手动拉开合”。

---

## 四、产物落盘、上报与归档

1. **本地专属目录**：`shopify/pages/`（建议按页面建子目录或文件，如 `shopify/pages/thermal-ripple-fold-curtains.md`、`shopify/pages/brand-story.md`、`shopify/pages/video-tutorials.md`、`shopify/pages/internal-linking-matrix.md`）。
2. **总管协同**：每次完成页面方案、内链盘点或上线准备后，更新 `ops/handoff.md` 的「网站页面设计与内容整理」上报行。
3. **云盘归档**：遵循 `ops/gdrive-sync-protocol.md`，定稿 `.md` 上传至 `freshine/09_品牌资产与店铺质量/`（Folder ID: `1fx9NhtRAMqJZsyzOFRUFQwuJ5IEymVp6`），修改同文件用 `gdrive mutate update` 原地更新。
