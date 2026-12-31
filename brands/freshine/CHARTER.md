# Freshine 品牌总纲：长期目标、经营原则与全会话守则

> **生效日期**：2026-12-14  
> **适用范围**：Freshine（`freshinelife.com`）总管主线及全部独立专项会话。本文件沉淀**跨周期不变的长期目标、核心经营原则、红线守则与协同边界**，与短期日报/周报/活动排期解耦。

---

## 一、品牌定位与长期目标（90 天 ~ 年度）

1. **品牌定位**：面向北美家庭的**高客单定制窗帘与智能/手动窗饰 DTC 品牌**（正式单均价目标 `\$800–\$1,100+`），以「小样前端获客 → 专业测量与定制选配 → 省心保障与高口碑复购」为核心商业飞轮。
2. **四大长期经营北极星目标**：
   - **健康盈利增长**：全渠道 **7 日滚动 MER ≥ `2.5`**（警戒线 `2.0`），控制折扣侵蚀，提升高毛利附购服务 `Worry-Free Service`（目标正式单附购率 `≥ 20%`）与杆轨配件连带率。
   - **全渠道广告与店铺基建（90 天冲刺）**：拿下并稳守 **Google Merchant Center `Top Quality Store` 优质商店徽章（`Exceptional`）**；Meta 主页顾客反馈分稳守 **`≥ 4.0`**（底线 `3.0`）、CAPI `EMQ ≥ 7.5`；核心 5 页移动端 CWV 达标（`LCP ≤ 2.5s` / `INP ≤ 200ms` / `CLS ≤ 0.1`），持续压低 CPC/CPM。
   - **SEO + GEO 自然流量复利**：围绕「站内 PDP + 12/08 起新博客 + 帮助/协议页 + Houzz 案例」四节点联动，打造 Google 自然搜索与 AI 引擎（ChatGPT / Perplexity / Google AI Overviews / Gemini）可稳定引用的结构化品牌实体与内容资产。
   - **高客单信任与口碑护城河**：Trustpilot 维持 `≥ 4.5★`、站内 Judge.me 严控虚假/误导/堆砌风险、全套保障协议（Perfect Fit / Lifetime Limited Warranty / Return / Measurement Protection / Worry-Free）清晰透明、零虚假促销。

---

## 二、全会话不可逾越的经营与合规红线

### 1. 数据与归因口径红线
- **数据零幻觉**：本地只读数据统一走 `http://127.0.0.1:8090/mcp` 与确定性脚本，严禁口算或编造未拉取字段；GA4 流量查询强制 `exclude_bots: true`，全店绝对会话数以 Shopify Funnel 为准；客户历史只认 Shopify 官方全量 `orders_count / total_spent`。
- **跨时区红线**：Shopify / GA4 为美西经营日（`America/Los_Angeles`），Google Ads 为香港互动日（`Asia/Hong_Kong`）。**严禁跨时区直接用 Shopify 当日销售额 ÷ Google Ads 当日花费算平台 ROAS**；跨渠道效益统一看 **7 日滚动 MER**。
- **Meta 归因边界**：不拿 Meta 1d-view ROAS 横比 Google ROAS。

### 2. 广告修改风控铁律（强制校验）
- **原则 1（数量上限）**：同一天修改预算/出价的广告系列**绝对不能超过 2 个**，且**不能超过在投系列总数的 50%**。
- **原则 2（冷却锁定期）**：广告修改后 **3 天内严禁重复改动**（硬锁），**7 天内尽量不调整**（软冷却，让机器学习与 7 日数据跑完）。

### 3. 内容、品牌与法务合规红线
- **品牌与交期口径**：官方品牌名为 **`FreShine`**（`freshinelife.com`）；交期统一写 **正式定制订单 `7–14 day shipping`、样品/小样订单 `2–5 day shipping`**（小样费可抵扣定制单；严禁对定制单写 `2–5 day`）。
- **内容生产硬核规范（E-E-A-T）**：写任何产品相关博客/集合页/Houzz 文案前**必须先实测读取官网对应 PDP**（成分、GSM、基础遮光率、衬布材质与克重，严禁猜写）；禁 `Admin` 署名（须具象 `Person` + `BlogPosting` `dateModified`）、每节 BLUF 结论前置、附定量参数表、测量类统一链向 `/pages/measurement-tool`、不硬塞已下线的 `HowTo` Schema。
- **官方知识库强制遵循（`vendor/wiki/`）**：所有对外宣传、文案、评价与客服回复前，必须核查 `vendor/wiki/concepts/freshine/freshine-capability-facts.md`（严禁引用已推翻宣称：`Darian` 禁写“顺畅过弯”；`Aether` 禁写“停电/无电可手动拉动”；`Kaelen` 禁写“可手动拉开合”）及 `freshine-brand-identity.md`、`freshine-content-rules.md`。
- **绝对禁词**：全站 PDP、博客、Houzz、社媒、广告与邮件中**严禁出现 `OEKO-TEX® Standard 100`**。
- **博客优化边界（12/08 锁定）**：**绝不重构或优化 2026-12-08 之前的老博客**，100% 聚焦 12/08 起新博客与站内帮助/协议页。
- **SEO URL 规范**：所有商品卡片与 `rel="canonical"` 统一指向干净根路径 `/products/<handle>`（禁止 `/collections/.../products/...`）。
- **内外语言分离**：内部复盘、报告与规范使用简洁中文；面向美国消费者的网页、邮件、社媒与公开回复使用自然美式英文。

### 4. 授权与安全红线
- **⛔ 超级红线（Shopify 线上零私改，全会话最高优先级）**：**严禁任何会话擅自修改 Shopify 线上内容**（线上主主题 `freshine-shopify/main` `#183971873047`、`shopify theme push/publish/delete`、以及商品/集合/页面/博客/Metaobject/协议/导航/折扣码/设置的任何写入或发布）。默认仅允许只读检查；**即使是用户要求修改，也必须先展示改动清单与影响范围、经用户明确二次确认后，方可执行上线！**
- **其他人工确认边界**：对外群发邮件、修改广告预算或出价、删除/隐藏真实顾客评价——执行前**必须获得用户明确确认**。
- **仓库与云盘脱敏红线**：GitHub 仓库（`shopify-skill/`）与 Google Drive（`freshine/`）严禁上传 `.env`、API Token、未脱敏顾客邮箱/订单明细、过程草稿或日志文件；GitHub 公共仓库内个人邮箱一律脱敏为 `<RECIPIENT_EMAIL>`。

---

## 三、多会话协同与双库归档守则

1. **各司其职、互不越界**：各专项会话严格按 [ops/multi-session-protocol.md](../ops/multi-session-protocol.md) 的「会话分工矩阵」在专属目录落盘，通过 `ops/handoff.md` 上报区与总管对齐，不擅自改写总管全局派工区。
2. **双库同步闭环**：
   - **方法论/Skill → GitHub（`shopify-skill/`）**：通用层（`skills/`）零品牌名、品牌层（`brands/freshine/skills/`）放 Freshine 私有规则；各专项标注 `Skill 待总管验收` 后，由总管统一脱敏审计并推送 GitHub。
   - **定稿文档/报告/台账 → Google Drive（`freshine/`）**：严格遵守 [ops/gdrive-sync-protocol.md](../ops/gdrive-sync-protocol.md)，按登记好的专属 `Folder ID` 直传，修改同文件一律用 `gdrive mutate update` 原地更新。
