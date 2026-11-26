---
title: Shopify Skill & LLM-Wiki 行业规范
scope: generic
version: "1.0"
updated: 2026-11-26
summary: 面向所有 AI 模型（Antigravity / Claude Code / Codex / Cursor / Hermes）的目录分层、文件格式、脱敏安全与维护规范。
---

# Shopify Skill 仓库规范（CONVENTIONS.md）

本仓库采用 **「通用能力层 (`skills/`) + 品牌专属层 (`brands/<slug>/`) + 长期知识库 (`.wiki/`)」** 三层架构，确保运营方法论跨品牌复用、品牌私有上下文严格隔离，且任何 AI 模型均可在 3 分钟内零歧义接手。

---

## 1. 目录分层规范（通用 vs 品牌）

| 目录 | 定位 | 允许存放的内容 | 严禁存放的内容 |
|---|---|---|---|
| `skills/<skill-name>/` | **通用层（Generic）** | 跨任何 Shopify DTC 店铺可复用的方法论、SOP、通用脚本、规则模板（如日报诊断、Google Ads 周期校准、Judge.me SEO/GEO 审核、Shopify 开发验收） | 特定品牌名、SKU 名、私密接口地址、折扣码、真实营收数字 |
| `brands/<brand-slug>/` | **品牌层（Brand-Specific）** | 某单一品牌的定位（`BRAND.md`）、产品矩阵、专属 Skill（组合调用通用 Skill）、私有 MCP/API 契约、状态文件模板 | API Token / `.env`、顾客真实邮箱/手机号、未脱敏订单明细 |
| `tools/` | **工具层（Tools）** | 通用 MCP 封装、CLI 工具与本地辅助脚本 | 硬编码凭据 |
| `.wiki/` | **知识库层（LLM-Wiki）** | 遵守 `vendor/llm-wiki/AGENTS.md` 协议的长期沉淀、脱敏实测证据、索引与变更日志 | 未脱敏 PII 与临时草稿 |

### 判断归属的黄金法则
> **问自己一句话**：“如果明天我们要运营第二个完全不同的 Shopify 品牌（比如卖咖啡机或户外装备），这份文档/脚本还能直接用吗？”
> - **能直接用** → 放 `skills/`（通用层）；
> - **需要改产品名、改活动规则、改内部接口字段** → 放 `brands/<brand-slug>/`（品牌层）。

---

## 2. 任意 AI 模型快速上手协议（Onboarding Order）

任何 AI Agent 进入本仓库后，按以下顺序渐进式读取（Progressive Disclosure），避免一次性灌爆上下文：

1. 读根目录 `AGENTS.md`（总原则与语言/安全红线）；
2. 读本文件 `CONVENTIONS.md`（理解分层与格式规范）；
3. 根据当前任务类型，仅激活对应的通用技能 `skills/<skill-name>/SKILL.md`（按需展开 `references/`）；
4. 若任务涉及特定品牌（如 Freshine），再读取 `brands/<brand-slug>/BRAND.md` 及该品牌下专属 Skill 与 `ops/` 动态状态文件。

---

## 3. 文件与命名格式规范（Agent Skills 标准）

1. **命名规范**：所有目录名与 Markdown 文件名统一使用小写 `kebab-case`（如 `dtc-daily-report`、`judgeme-review-moderation`、`ads-maturity-calibration.md`），核心入口文件固定大写（`AGENTS.md`、`README.md`、`CONVENTIONS.md`、`SKILL.md`、`BRAND.md`）。
2. **YAML Frontmatter（强制）**：
   - 所有 `SKILL.md` 必须包含标准 YAML Frontmatter（兼容 Antigravity / Claude Code / Codex / OpenHands）：
     ```yaml
     ---
     name: <kebab-case-skill-name>
     description: 一句话明确说明能力边界与触发场景（供 AI 路由匹配）。
     scope: generic # 或 brand
     brand: freshine # 仅 scope: brand 时填写
     version: "1.0"
     updated: YYYY-MM-DD
     ---
     ```
   - `SKILL.md` 正文建议控制在 **60–120 行**，将长篇方法论、接口字段表和阈值字典拆到同级 `references/*.md`。
3. **脚本与配置规范**：
   - 通用脚本优先零第三方依赖（Python 3.8+ 标准库），支持 `--help`；
   - 配置文件提供 `*.example.json` / `.env.example` 模板，真实凭据只读环境变量或本地 `.env`。

---

## 4. 目录与文件零随意准入铁律（Directory Governance）

为防止长期迭代导致仓库腐化，所有贡献者与 AI 模型必须严格遵守以下准入规则：

1. **根目录白名单（严禁在根目录随意新增文件或目录）**：
   - 允许的根目录文件仅限 4 个：`README.md`、`AGENTS.md`、`CONVENTIONS.md`、`.gitignore`。
   - 允许的一级目录仅限 6 个：`skills/`、`brands/`、`tools/`、`vendor/`、`wiki/`、`.wiki/`。
2. **新增文件前 3 步必查**：
   - ① **定层级**：按“通用 vs 品牌黄金法则”确定落位（`skills/` vs `brands/<slug>/` vs `.wiki/`）；
   - ② **合格式**：文件名小写 `kebab-case`，Markdown 必须含标准 YAML Frontmatter；
   - ③ **同步索引**：每次新增技能、方法论或重大规则变更，必须同步更新 `README.md`（导航表 + 阶段性沉淀）与 `.wiki/log.md`。
3. **禁止提交临时产物**：草稿、一次性测试脚本、未脱敏导出表、`.env` 严禁进入仓库。

---

## 5. 安全与合规红线（铁律）

1. **零凭据入库**：严禁提交任何 `.env`、API Token、OAuth 密钥、数据库密码。
2. **零 PII 入库**：严禁将真实顾客邮箱、姓名、地址、电话或原始订单表提交到 Git（案例说明须脱敏）。
3. **只读优先与授权边界**：对外发邮件、修改广告预算/出价、发布主题、删除客户评价前，必须获得人工明确确认；客户评价审核严格遵守美国 FTC 评论合规要求（绝不自动删评）。
4. **内外语言分离**：仓库文档与内部分析使用简洁中文；面向欧美消费者的页面文案、邮件与公开评价回复使用自然美式英文。
