# Shopify 独立站搭建、工具与 DTC 全链路运营方法论（shopify-skill）

> **项目定位**：本仓库是一套面向 **Shopify 独立站全生命周期** 的标准化运营指导、实施方案、工具封装与实战沉淀库。旨在将日常建站、工具集成与 DTC 增长经验持续提炼为**跨品牌可复用、零随意性、任何 AI 模型（Antigravity / Claude Code / Codex / Cursor / Hermes）开箱即用的系统化方法论**。

---

## 一、三大核心方法论支柱

1. **Shopify 网站搭建（Build）**：建站架构、主题开发、定制商品建模、可交互预览、CRO 体验验收、发布与回滚闭环。
2. **Shopify 工具与数据栈（Tools & Integration）**：商家后台功能地图、API / GraphQL / 本地只读 MCP 集成、第三方生态（Judge.me、Omnisend、GA4、Google Ads / Meta Ads）工程化接入与数据口径排坑。
3. **DTC 独立站全链路运营（Operate & Grow）**：每日经营分析与高管级日报、三因子对数增长拆解、广告转化周期校准与全渠道 MER、小样/EDM 自动化留存、评价风控与 SEO/GEO 口碑资产沉淀。

---

## 二、仓库导航（严格分层：通用能力 vs 品牌专属）

> 任何新增文件必须严格遵守 [CONVENTIONS.md](CONVENTIONS.md) 的目录准入与格式规范，严禁随意在根目录或跨层堆放文件。

| 入口 | 层级 | 所属支柱 | 用途 |
| --- | --- | --- | --- |
| [AGENTS.md](AGENTS.md) · [CONVENTIONS.md](CONVENTIONS.md) | 治理规范 | 全局 | 目录零随意铁律、通用 vs 品牌边界、YAML 格式标准与任意 AI 上手顺序 |
| [Shopify 项目技能](skills/shopify-project/SKILL.md) | 通用 | 搭建 / 工具 | 后台配置、商品建模、支付、开发选型与官方更新核查 |
| [页面开发与体验验证](skills/shopify-page-delivery/SKILL.md) | 通用 | 搭建 | 主题开发、可交互预览、功能测试、SimGym、发布回滚与真实订单复盘 |
| [高客单 DTC 每日经营分析](skills/dtc-daily-report/SKILL.md) | 通用 | DTC 运营 | 6 大 DTC 诊断模型、Google Ads 转化周期校准、全店 MER 与 8 页 A4 日报 |
| [Judge.me 评价风控与 SEO/GEO](skills/judgeme-review-moderation/SKILL.md) | 通用 | 工具 / 运营 | 增量断点巡检、自动跳过已隐藏评、可搜标题+邮箱、四级 SEO/GEO 矩阵 |
| [全渠道广告投放与风控](skills/dtc-ads-operations/SKILL.md) | 通用 | DTC 运营 | Google/Meta 修改防抖动铁律、跨时区口径、7 日滚动 MER 与小样隔离 |
| [全渠道店铺质量与技术 SEO](skills/google-store-quality-and-ads-readiness/SKILL.md) | 通用 | 搭建 / 运营 | GMC Top Quality Store 徽章、Meta CAPI/EMQ/反馈分、CWV 与 Schema |
| [信任保障与网站协议体系](skills/dtc-policies/SKILL.md) | 通用 | 搭建 / 运营 | 退换货、测量保障、终身质保与高客单服务保障协议起草与合规 |
| [Omnisend 邮件自动化与大促](skills/dtc-email-omnisend/SKILL.md) | 通用 | DTC 运营 | 小样跟进流、弃结账挽回、大促群发规范与多端测试 |
| [DTC 视频导演与 Seedance 2.0 脚本](skills/dtc-video-scripting/SKILL.md) | 通用 | 搭建 / 运营 | 导演思维、四维运镜法、物理锚点、Lock Line 与官网视频懒加载 |
| [全站 SEO & GEO 战略与统筹](skills/dtc-seo-geo-audit/SKILL.md) | 通用 | 运营 / 增长 | 6 层架构评分卡、防抢词治理、每日 5 源收词与 AI 引用复盘 |
| [Freshine 品牌总纲与长期目标](brands/freshine/CHARTER.md) · [BRAND.md](brands/freshine/BRAND.md) | 品牌专属 | 实战落地 | Freshine（`freshinelife.com`）长期目标、全会话守则、运营总控与专属技能库 |
| [LLM Wiki 长期知识库](.wiki/_index.md) | 知识库 | 全局沉淀 | 遵循 [nvk/llm-wiki](vendor/llm-wiki/AGENTS.md) 协议的脱敏证据、主题编译与活动日志 |

### 专项参考地图
- [商家后台功能地图](skills/shopify-project/references/merchant.md) · [开发与 API 地图](skills/shopify-project/references/development.md) · [美国定制窗饰实操手册](skills/shopify-project/references/window-coverings.md) · [官方更新与核查方法](skills/shopify-project/references/updates.md)
- [DTC 6 大诊断模型](skills/dtc-daily-report/references/dtc-diagnostic-playbook.md) · [Google Ads 转化周期校准](skills/dtc-daily-report/references/ads-maturity-calibration.md) · [8 页 A4 日报规范](skills/dtc-daily-report/references/report-spec.md)

---

## 三、方法论阶段性沉淀（Methodology Milestones）

> 在日常实战沟通中形成的有效方案、排坑经验与新规则，均按阶段汇总沉淀于此，形成可演进的运营体系。

- **阶段 1（2026-11-18）· Shopify 建站与开发底座**：完成 Shopify 商家后台、开发 API、美国定制窗饰实操与页面交付验收技能建设，接入 `nvk/llm-wiki` 协议。
- **阶段 2（2026-11-25）· 高客单 DTC 日报与数据口径方法论**：
  - 确立「确定性脚本算表 + AI 商业洞察」分离架构与 8 页 A4 高管级日报规范；
  - 攻克 Google Ads 两大工程深坑：① `segments.conversion_lag_bucket` 为枚举 ID（`16..20` 对应 `14–90 天`），非字面天数；② BigQuery 昨日花费低估 `20%–23%`，须用次日直连快照纠偏；
  - 确立「停用单日预测 → 分系列 `M(n)` 转化周期校准滚动池化 ROAS + 7 日全店 MER 护栏」的预算决策模型；
  - 确立 Omnisend「自动化流（弃结账/小样跟进）效率为群发 8~25 倍」的留存优先原则。
- **阶段 3（2026-11-26）· Judge.me 评价风控（SEO/GEO）与多品牌分层治理**：
  - 落地只读增量断点评价审核引擎（自动忽略已隐藏评、输出后台可直接搜索的完整标题+邮箱、遵守 FTC 合规绝不自动删评）；
  - 建立 SEO/GEO 四级评价影响矩阵（重点拦截伤 SEO 的重复 UGC 文案，以及伤 GEO 的真实差评——须用自然美式英文公开回复补救方案）；
  - 正式确立 `skills/`（通用）与 `brands/<slug>/`（品牌专属）双层目录治理与零随意准入规范。
- **阶段 4（2026-11-27）· 省 Token 混合定时巡检架构 & 日报通用渲染引擎沉淀**：
  - 确立「本地 macOS `crontab`（0 Token 增量初筛）+ 有新评才唤起空上下文轻量模型（`agy --model flash`）做语义级商品匹配与 SEO/GEO 复核 + Gmail 自动发信」的极致省 Token 自动化范式；
  - 沉淀通用 8 页 A4 绿白高管级 HTML/PDF 日报渲染引擎（`skills/dtc-daily-report/templates/daily_report.html` + `scripts/render_report.py`）及 Freshine 16 接口 MCP 确定性取数/对账脚本（`brands/freshine/scripts/`）。
- **阶段 5（2026-12-14）· 多会话分工矩阵、广告风控与全渠道店铺质量体系成型**：
  - 沉淀 Freshine 原则/守则/长期目标总纲（`brands/freshine/CHARTER.md`），建立总管 + 评价/邮件/社媒/竞品/博客/Policy/Houzz/广告基建的多会话协同闭环；
  - 补齐 `dtc-ads-operations` + `google-store-quality-and-ads-readiness` + `dtc-policies` + `dtc-email-omnisend` 通用技能，以及 Freshine 品牌层广告风控、店铺质量、博客 SEO/GEO、网站协议与周度 CRO 审计规范。
- **阶段 6（2026-12-31）· Shopify 线上零私改超级红线、上游 Wiki 吸收与 SEO/GEO v2.0 自主闭环**：
  - 固化 **Shopify 线上零私改超级红线** 与 **三大已推翻宣称红线**（`Darian` 过弯、`Aether` 断电手拉、`Kaelen` 手拉）至 `CHARTER.md` 及各专项 Skill；
  - 升级 `freshine-ads-operations`（2026-12 Google Smart Bidding vs Meta 学习期规则）与 `freshine-blog-seo-geo` v1.4（GEO 场景优先 + 去 AI 化表达）；
  - 落地 **SEO & GEO v2.0 无卡点自主日常闭环**（`freshine-seo-geo-master` v1.2）：每日 `08:45 CST` 自动 5 源收词 → 15 列共享热词池（含真实 GSC/Ads/Trends 流量盘子）→ 自动拆解 Top 1–2 高分未拆热词并出黄金大纲 → 6 条「让人爱读 × AI 爱引」技巧卡（含 Ripple Fold 堆布宽实测纠偏），全会话按分工协同复用。

---

[Shopify 帮助中心](https://help.shopify.com/en) · [Shopify 开发文档](https://shopify.dev/docs) · [官方 AI Toolkit](https://shopify.dev/docs/api/ai-toolkit)
