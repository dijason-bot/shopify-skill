---
title: Freshine 品牌画像与运营上下文
scope: brand
brand: freshine
version: "1.0"
updated: 2026-11-26
summary: Freshine（freshinelife.com）美国高客单定制窗帘/窗饰 Shopify DTC 品牌核心业务模型与技术栈总览。
---

# Freshine 品牌上下文（BRAND.md）

## 1. 品牌与业务模型

- **独立站域名**：`freshinelife.com`（Shopify，美国市场，USD 计价）
- **核心品类**：高客单定制窗帘与窗饰（正式单均价区间 `\$600–\$900+`）
  - **定制布帘（Drapery）**：Celina（Floor-to-Ceiling / Extra Long）、Elara（Linen Blend）、Amara、Elowen、Seraphine、Nova、Luna 等
  - **遮阳帘（Shades）**：Roman Shades（手动 / 电动）、Roller / Cellular Shades
  - **杆轨与配件（Hardware）**：Darian Single Traverse Rod（主力连带爆款）、Collins Single Rods、Virelle Pull Wand
  - **布料小样（Swatches）**：单价约 `\$1.99` 或零元样，标题含色号 `#`（如 `Celina# 8823-05 Khaki`），作为前端高意向线索引擎
  - **高毛利附购服务**：`Worry-Free Service`（目标正式单附购率 `≥ 20%`）
- **典型顾客旅程**：选面料/订样 → 测量 → PDP 选配（尺寸/帘头/衬布） → 购物车核价/自动满减与折扣码 → 结账 → 定制生产与交付（14–28 天长周期大单占比高）。

## 2. 技术与数据栈

- **本地只读 MCP（16 工具，零 AI 依赖）**：`http://127.0.0.1:8090/mcp`（详情见 [mcp-tools.md](skills/freshine-dtc-operations/references/mcp-tools.md)），覆盖 Shopify、GA4、Google Ads、Meta Ads（MER）与 Omnisend。
- **评价系统**：Judge.me Reviews（每日 08:00 增量巡检，见 [judgeme-review-audit.md](skills/freshine-dtc-operations/references/judgeme-review-audit.md)）+ Trustpilot（每 3 天公开核查）。
- **时区规范**：Shopify / GA4 为美西经营日（`America/Los_Angeles`），Google Ads 为香港互动日（`Asia/Hong_Kong`，冬令时差 16 小时、夏令时差 15 小时），内部交接使用北京时间。

## 3. 品牌专属入口

- [Freshine 全链路运营总控 Skill](skills/freshine-dtc-operations/SKILL.md)
- [Freshine 经营分析口径](skills/freshine-dtc-operations/references/operating-analysis.md)
- [Freshine 本地 16 接口 MCP 手册](skills/freshine-dtc-operations/references/mcp-tools.md)
- [Freshine Judge.me 评价巡检约束](skills/freshine-dtc-operations/references/judgeme-review-audit.md)
- 动态状态模板：[current-campaign.template.md](ops-templates/current-campaign.template.md) · [handoff.template.md](ops-templates/handoff.template.md)
