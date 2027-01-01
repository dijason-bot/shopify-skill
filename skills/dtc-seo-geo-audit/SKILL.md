---
name: dtc-seo-geo-audit
description: 通用 Shopify/DTC 独立站 SEO 与 GEO（生成式引擎优化）全链路检查、每日只读监控与持续演进技能。涵盖 6 层架构、0–100 加权评分、防抢词集群、AI 爬虫与 Schema 实体图谱，并内置外部开源项目持续吸收机制。
scope: generic
version: "1.1"
updated: 2027-01-01
---

# DTC SEO & GEO 通用检查与监控技能（v1.1）

本技能适用于任意 **Shopify / DTC 独立站**，提供跨品牌可复用的 **检查标准、评分卡、只读监控脚本与持续迭代协议**。具体品牌名、域名、产品参数、禁词、政策口径与私有接口须全部隔离在 `brands/<brand-slug>/` 配置层。

---

## 一、核心原则（跨品牌铁律）

1. **Revenue-First（营收优先）**：优先结合 GSC 自然词 + 付费广告高 CPC/出单词 + GA4（排除爬虫）排优先级，不追无转化的虚荣流量。
2. **Shopify 现实适配**：标准 Shopify 无法直接编辑根目录 `/llms.txt`；统一采用 **原生 `robots.txt.liquid` + 首页/PDP Schema + 站内 HTML 品牌事实页**（如 `/pages/brand-facts`）替代。
3. **Zero Hallucination（多端事实零矛盾）**：确保 PDP、集合页、博客、帮助/政策页、站外案例与 Schema 中的品牌名、核心参数、交期、退换口径 100% 一致。
4. **只读优先与上线授权**：自动化脚本一律只读（`GET` + 本地快照 `diff`）；任何线上主题改动、重定向、Schema 或页面发布前须经人工确认。
5. **持续吸收演进**：每次发现更优秀的外部开源 SEO/GEO 项目，先记入 `references/upstream-radar.md` 评估“吸什么 / 弃什么”，验证有效后再升版 `version` 并同步通用层。
6. **AI 搜索新生态适配（v1.1）**：收词优先覆盖 **多约束长尾问句（适配 3x 长度对话式搜索）**、**当季/年度时效词（强化相关性×时效性×意图匹配）** 及 **非标定制 vs 平台标品诚实对比词（抵御 AI 购物助手分流）**；内容与站外评论统一执行 `references/audit-rubric-and-checks.md` 第 6 节可读性规范。

---

## 二、六层全站检查架构

| 层级 | 名称 | 核心核查对象 |
|---|---|---|
| **L1** | 技术底盘与抓取卫生 | 根路径 `/products/<handle>`、Canonical、索引膨胀（Tag/`?sort_by=`/Shopping 参数归集）、`robots.txt.liquid`（5 大 AI 爬虫）、`sitemap.xml`、404/重定向、移动端 CWV |
| **L2** | Schema 实体图谱 | 首页 `Organization + sameAs`、PDP `ProductGroup + additionalProperty + shippingDetails + hasMerchantReturnPolicy + AggregateRating`、集合页 `CollectionPage + ItemList + BreadcrumbList`、新博客 `BlogPosting`（具象 `Person` + `dateModified`）、禁已下线 `HowTo` |
| **L3** | 多端事实与合规统一 | 品牌实体拼写、交期分级、禁词全站清零、协议摘要与正文一致、跨平台参数零冲突 |
| **L4** | Pillar 商业页面与防抢词 | 「一词一主落点」主题集群、高曝光低点击（0 点击）商业 PDP/集合页优化、品牌词下滑排查 |
| **L5** | Spoke 内容与站外背书 | 段落级 GEO 可引用性（≥ `4.0/5.0`）、BLUF 首段、定量表、站外权威案例回链 Canonical URL、UGC 真实口碑 |
| **L6** | 每日监控与商业复盘 | 每日 6 维只读脚本 `diff` 告警、固定商业问句 AI 提及率/零幻觉月测、30/60/90 天词级与转化归因 |

---

## 三、0–100 加权健康评分卡

> **动态重分配规则**：若某项因权限/抓站限制暂未核验，标 `N/A` 并按其余权重重新归一化至 100%，严禁虚构 0 分或满分。

- **内容质量 & E-E-A-T（23%）**：内部优先级 **Trust `30%` / Expertise `25%` / Authoritativeness `25%` / Experience `20%`**
- **技术 SEO & 抓取卫生（22%）**
- **On-Page SEO & 集群防抢词（20%）**
- **Schema 结构化数据（10%）**
- **移动端性能 CWV（10%）**：`LCP ≤ 2.5s / INP ≤ 200ms / CLS ≤ 0.1`
- **GEO & AI Agent 就绪度（10%）**
- **图片与多媒体 SEO（5%）**

评级：`90+` 优秀 · `75–89` 良好 · `60–74` 需攻坚 · `<60` 紧急修复。

---

## 四、通用脚本与品牌接入方式

```bash
python3 scripts/daily_seo_geo_monitor.py --config ../../brands/<brand-slug>/skills/<brand-skill>/references/brand-seo-geo-config.json
```

- 通用配置文件模板：[config/brand-config.example.json](config/brand-config.example.json)（零品牌硬编码）。
- 完整核查细则与评分尺：[references/audit-rubric-and-checks.md](references/audit-rubric-and-checks.md)。
- 外部开源雷达与演进日志：[references/upstream-radar.md](references/upstream-radar.md)。

---

## 五、标准工作流（每日 / 每周 / 每月）

1. **每日（5 分钟异常制）**：跑只读监控脚本与昨日快照 `diff`——全绿灯仅记时间戳，遇黄/红灯（`4xx/5xx`、AI 爬虫被拦、禁词回归、Canonical 漂移、Schema 报错、`HowTo` 残留）立即告警。
2. **每周**：拉取 GSC 机会词 + Ads 高 CPC/出单词，更新防抢词地图，用段落可引用性评分尺把关本周新内容。
3. **每月 / 30–60–90 天**：复评 0–100 加权分 + 15–20 问 AI 声量与事实准确度抽测 + 营收转化归因；同步检视 `upstream-radar.md` 吸收外部最新实践。
