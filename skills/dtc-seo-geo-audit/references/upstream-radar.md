---
title: 外部开源 SEO & GEO 项目雷达与持续演进日志
scope: generic
version: "1.1"
updated: 2027-01-01
---

# 外部开源 SEO & GEO 项目雷达（Upstream Radar）

> **维护规则**：每季度（或遇重大行业更新）复查本表项目与 GitHub 新星开源工具。新项目按「**吸收什么 / 不照搬什么 / 落地位置**」评估，经真实站点验证后再升版 `SKILL.md`。

## 一、已评估并吸收的核心标杆项目（2026-12-28）

| 开源项目 | 定位 / 亮点 | 已吸收到本技能的部分 | 明确不照搬的部分 | 状态 |
|---|---|---|---|---|
| **`AgriciDaniel/claude-seo`** | 通用 Claude Code SEO 审计套件（30+ 子技能 / 20 并行 Agent） | 0–100 加权评分与动态重分配、E-E-A-T 内部权重（Trust 30%）、`seo-agentic` AI 爬虫检查、Shopify `Crawler Access` 全量抓取、`seo-cluster` 防抢词集群、依赖排序行动图 | 过重的多子技能/子 Agent 编排、无关的本地/多国模块 | ✅ 已吸收 v1.0 |
| **`JohnCaiozzo/shopify-seo-audit`** | Shopify 专用 CLI 自动化审计（`--json` 输出） | 集合页膨胀、AI 爬虫阻断、Schema/死链/CWV 的每日 `diff` 回归巡检思路 | 不替代商业词与营收权重排序 | ✅ 设计已参考 |
| **`geo-optimizer-skill`（GeoReady）** | 单页 0–100 GEO 可引用性体检 & `llms.txt` 生成 | 段落级可引用性评分尺与上线前质检门槛 | Shopify 原生不改 `/llms.txt`，仅复用其事实卡结构 | ✅ 规则已吸收 |
| **`limelit-co/open` / `AI2HU/gego`** | 开源多模型 AI 可见度与竞品 SoV 追踪（`limelit-co/open` 为 MCP-first） | 固定商业问句多模型月测（提及率 + 引用域名 + 零幻觉准确度） | 初期不部署重型多库集群，先轻量化运行 | ⏳ 待接入脚本 |
| **`Meshpilot-AGI/shopify-agentic-seo-app`** | Shopify 审计结果持久化 + CI/CD 回归告警 | 「基线快照 → 每日 diff → 异常告警」持久化结构 | 严禁自动改写线上主题（保留人工确认门禁） | ✅ 架构已参考 |

## 二、后续持续追踪方向（Backlog）

- **Shopify Crawler Access 自动化抓取脚本**：补充基于官方签名与 Sitemap 的零依赖全量扫描器；
- **多模型 AI 可见度轻量 CLI**：对接 `limelit-co/open` 或只读 API 跑固定 15–20 问，自动输出竞品声量 SoV 与事实幻觉 Diff；
- **CrUX / PageSpeed Insights API**：在每日/每周脚本中加入可选 `PSI_API_KEY` 自动化采集移动端 `LCP / INP / CLS`；
- **Google AI Overviews / Agentic Commerce 新协议**：持续追踪 OpenAI / Google / Anthropic 最新商家数据规范与 `robots.txt` 爬虫标识变更。

## 三、演进变更日志

- **2026-12-28（v1.0）**：首次从通用与品牌层解耦建档，吸收 5 大 GitHub 标杆开源项目精华，沉淀 6 层架构、0–100 加权评分卡与零依赖参数化监控脚本。
- **2027-01-01（v1.1）**：吸收 AI 搜索三大商业生态变化（AI Mode 3x 查询长度 / ChatGPT Search 相关性×时效性×意图排序 / AI 购物助手推大平台标品），新增「多约束长尾问句 + 年度时效词 + 非标护城河对比词」优先级规则、诚实取舍对比公式（`Skip This If`）、误区纠偏速查表与 Off-site GEO 站外评论人话规范。
