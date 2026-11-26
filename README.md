# Shopify 项目知识库

从 [LLM Wiki](.wiki/_index.md) 开始，查看可用技能、结论和历次执行记录。

首轮官方资料核对日期为 **2026-11-18**。功能地图覆盖商家后台、主题与自建店面、应用和平台 API。项目手册结合美国定制窗饰业务，附有诊断、测试和上线步骤。每个专题提供官方入口，可按问题追查具体页面、字段和变更。

| 入口 | 层级 | 用途 |
| --- | --- | --- |
| [项目约定](AGENTS.md) · [仓库行业规范](CONVENTIONS.md) | 规范 | 目录分层（通用 vs 品牌）、YAML 格式标准、安全红线与任意 AI 上手顺序 |
| [Shopify 项目技能](skills/shopify-project/SKILL.md) | 通用 | 复用研究、配置、开发和诊断工作流 |
| [页面开发与体验验证](skills/shopify-page-delivery/SKILL.md) | 通用 | 主题开发、可交互预览、功能测试、SimGym、发布回滚与真实订单复盘 |
| [高客单 DTC 每日经营分析](skills/dtc-daily-report/SKILL.md) | 通用 | 6 大 DTC 诊断模型、Google Ads 转化周期校准、全店 MER 与 8 页 A4 日报规范 |
| [Judge.me 评价风控与 SEO/GEO](skills/judgeme-review-moderation/SKILL.md) | 通用 | 增量断点巡检、跳过已隐藏评、输出可搜标题+邮箱、四级风控与 SEO/GEO 影响 |
| [Freshine 品牌专属知识库](brands/freshine/BRAND.md) | 品牌 | Freshine（freshinelife.com）产品矩阵、运营总控 Skill 与 16 接口 MCP 契约 |
| [商家后台功能地图](skills/shopify-project/references/merchant.md) | 通用 | 商品、运营、支付、营销、渠道、B2B、POS 与分析 |
| [开发与 API 地图](skills/shopify-project/references/development.md) | 通用 | 官方技能、主题、应用、GraphQL、扩展、Headless 和 AI Commerce |
| [美国定制窗饰实操手册](skills/shopify-project/references/window-coverings.md) | 通用 | 定制商品、香港收款、样品复购、Google Feed、归因与上线 |
| [官方更新与核查方法](skills/shopify-project/references/updates.md) | 通用 | 版本基线、重点公告、更新与验证记录格式 |

从实际问题进入相应专题。例：“香港主体的 USD 订单为什么出现转换费？”先读窗饰手册的支付诊断，“如何增加按尺寸计价？”先读商品建模与开发选型。资料的覆盖粒度是功能域和实施入口。具体后台开关、地区资格及 API 字段以办理当时的官方资料与店铺验证为准。

[Shopify 帮助中心](https://help.shopify.com/en) · [Shopify 开发文档](https://shopify.dev/docs) · [官方 AI Toolkit](https://shopify.dev/docs/api/ai-toolkit) · [Fall ’26 Editions](https://www.shopify.com/editions/fall2026)

本项目已接入 [LLM Wiki 官方可移植协议](vendor/llm-wiki/AGENTS.md)。上游来源为 [nvk/llm-wiki](https://github.com/nvk/llm-wiki)，下载内容的 Git blob 为 `2b175304d72aa3e8654ef7f9ed7b7d0b6fcaf94e`。
