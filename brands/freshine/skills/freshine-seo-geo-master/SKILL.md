---
name: freshine-seo-geo-master
description: Freshine 美国站（freshinelife.com）全站 SEO 与 GEO 战略统筹专属技能。组合调用通用层 `dtc-seo-geo-audit`（v1.0），固化 Freshine 品牌红线、四节点生态、Shopify /llms.txt 替代方案、防抢词治理与 30/60/90 天复盘口径。
scope: brand
brand: freshine
version: "1.1"
updated: 2026-12-28
---

# Freshine SEO & GEO 战略与全站统筹技能（v1.1）

本技能组合调用通用层 **`skills/dtc-seo-geo-audit/`（v1.0）**（6 层检查架构、0–100 加权评分卡、外部开源雷达与参数化只读监控脚本），专门用于 **Freshine SEO & GEO 独立统筹会话**。本会话管全局规划、技术底盘、词库分配、实体图谱与效果验证，**不抢单篇博客、单页设计或 Houzz 具体执行**。

---

## 一、职责边界（上下游协作）

| 专项会话 | 与本会话边界 |
|---|---|
| **SEO & GEO 统筹（本会话）** | 全站战略、6 层架构、GSC/Ads 唯一主词分配（防抢词）、技术 SEO/Schema 蓝图、每日监控与 AI 引用月测、30/60/90 天复盘 |
| **博客与帮助文档会话** | 纯执行：承接防抢词表派单，编写 12/08 起新博客与帮助文档 |
| **网站页面设计与内容整理会话** | 执行：集合页 / 专题页 / PDP 线框、文案、内链与主题模板改造 |
| **Houzz / 评价 / Policy 会话** | 执行：站外权威案例、口碑星级与保障协议口径统一 |

---

## 二、Freshine 专属红线与现实适配

- **官方品牌名**：`FreShine`（`freshinelife.com`）。
- **交期口径细分**：正式定制单 **`7–14 day shipping`**，小样/样品单 **`2–5 day shipping`**（小样费可抵扣定制单）。
- **绝对禁词**：全站正文、图片文件名、Alt、Schema、FAQ **严禁出现 `OEKO-TEX® Standard 100`**。
- **老博客红线（12/08 锁定）**：**绝不重构或优化 `2026-12-08` 之前的老博客**，100% 聚焦 12/08 起新博客 + 集合页/PDP/帮助/协议页。
- **Shopify `/llms.txt` 替代**：标准 Shopify 无法直接编辑根 `/llms.txt`，统一采用 **`robots.txt.liquid` + 首页/PDP Schema + HTML 品牌事实页（`/pages/brand-facts`）** 替代。
- **URL 与 Schema 铁律**：商品卡片与 Canonical 统一干净根路径 **`/products/<handle>`**；禁用已下线 `HowTo` Schema；文章禁 `Admin` 署名（需具象 `Person` + `BlogPosting dateModified`）；`FAQPage` 仅作 LLM/GEO 语义抽取，不承诺 SERP 折叠富摘要。
- **语言与授权**：内部策略/报告用简洁中文，对外文案/Schema 用自然美式英文；线上主题、重定向、Schema、协议或页面发布前必须经用户明确确认。

---

## 三、通用脚本调用与专属配置

- **通用监控脚本**：`shopify-skill/skills/dtc-seo-geo-audit/scripts/daily_seo_geo_monitor.py`
- **Freshine 专属配置**：[references/brand-seo-geo-config.json](references/brand-seo-geo-config.json)（已校准 `/collections/sheer-curtain` 等实测 handle，不含任何私有凭据）
- **运行命令示例**（只读巡检）：
  ```bash
  python3 shopify-skill/skills/dtc-seo-geo-audit/scripts/daily_seo_geo_monitor.py --config shopify-skill/brands/freshine/skills/freshine-seo-geo-master/references/brand-seo-geo-config.json
  ```

---

## 四、共享信息源、落盘目录与持续迭代

- **核心共享文件**：`brand/freshine-charter-and-long-term-goals.md`、`brand/geo-content-ecosystem-rules.md`、`shopify/seo-geo/seo-geo-architecture-master-table.md`、`shopify/seo-geo/keywords/keyword-ownership-map-2026-12-28.md`、`shopify/blog/blog-tracker.md`、`shopify/policies/README.md`。
- **本地专属目录**：`shopify/seo-geo/`（`seo-geo-architecture-master-table.md`、`audits/`、`keywords/`、`schema/`、`scripts/`、`reports/`）。
- **云盘归档**：沿用既有 `freshine/SEO/`（Folder ID: `1h16DAd-DxgOCbS_yk-ETOyWvjioJvq05`）。
- **持续优化机制**：外部优秀开源 SEO/GEO 项目统一沉淀至通用层 `skills/dtc-seo-geo-audit/references/upstream-radar.md`，验证有效后同步升级通用与品牌层版本并报总管验收推送 GitHub。
