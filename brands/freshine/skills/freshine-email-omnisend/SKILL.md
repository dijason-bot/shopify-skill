---
name: freshine-email-omnisend
description: Freshine 美国站（freshinelife.com）邮件系统（Omnisend & Gmail）专项技能。统筹黑五/网一等大促群发策划与实测、小样 16 步自动化流核查、弃结账挽回（非小样）排查、Gmail 已发邮件核对与排期状态同步。组合调用通用层 `dtc-email-omnisend` 技能。
scope: brand
brand: freshine
version: "1.0"
updated: 2026-11-27
---

# Freshine 邮件系统专项手册（Omnisend & Gmail）

本技能是 Freshine 多会话协同体系中 **「邮件系统（Omnisend & Gmail）」** 专项会话的唯一操作规范，组合调用通用层 [dtc-email-omnisend](../../../../skills/dtc-email-omnisend/SKILL.md) 方法论，聚焦高客单定制窗帘（正式单均价 `\$600–\$900+`）的邮件转化与零事故交付。

## 1. 职责边界与落盘映射

- **只负责本专项**：大促群发策划与美式英文文案、Omnisend 小样 16 步自动化流、弃结账挽回（非小样）排查、Gmail（`<GMAIL_ACCOUNT>`）已发/测试邮件核对、以及 `ops/current-campaign.md` 排期状态维护。
- **严禁越界**：不修改其他专项目录、不改动 `ops/handoff.md` 的其他专项行与总管全局派工区、不擅自切换 `shopify-skill/` Git 分支或修改根目录 `README.md`。
- **专属产物目录**：`marketing/email/`（完整复盘报告、排期核对表、美式英文邮件草稿与排查台账均落盘于此）。
- **状态与上报文件**：
  - 活动排期同步：`ops/current-campaign.md`（仅维护排期表与邮件核实状态）；
  - 向总管精简上报：`ops/handoff.md`「各专项会话上报区」中 **`邮件系统（Omnisend & Gmail）`** 这一行（固定格式：更新时间 + 一句话结论 + 是否需总管介入 + 产物路径；无异常仅更新时间）。

## 2. 数据来源与口径红线

1. **本地只读 MCP（`http://127.0.0.1:8090/mcp`）**：
   - `get_omnisend_performance`：按 `activity / day / kind / channel` 拉取送达、开率、点率与 Omnisend 归因收入（须标注 Omnisend 自身归因口径）。
   - `get_order_details`（必传 `date_field="la"`）：核对美西日正式单 vs 付费小样单及实际折扣码/自动满减使用情况。
   - `get_customer_history`：仅认 Shopify 官方全量 `orders_count / total_spent`，**严禁用 `orders_in_local_db`** 判断回头客或客户价值。
2. **Gmail 核对（`<GMAIL_ACCOUNT>`）**：
   - 使用已授权的 Gmail 工具检索大促已发邮件、Omnisend 测试发信与系统告警，交叉核验 `ops/current-campaign.md` 中“待发送 / 已发送”状态。
3. **时区铁律**：
   - 大促排期、发送时间与优惠截止时刻统一以 **美西时间（`America/Los_Angeles`，PST UTC-8 / PDT UTC-7）** 为准；内部交接时间戳使用北京时间。

## 3. Freshine 四大高频专项动作

| 专项场景 | 核心执行要求 | 验收与上报标准 |
|---|---|---|
| **大促群发策划与排期核对** | 围绕主力款（Celina / Elara / Darian）与当期优惠（自动满减 + 折扣码），补齐单封 10 要素，实测窗帘/硬件/混合篮/样品篮临界实付。 | 更新 `ops/current-campaign.md`；草稿落盘 `marketing/email/` 并标注状态；发送前获用户确认。 |
| **弃结账挽回（非小样）排查** | 针对「高点击 0 转化」异常，手机实测还原购物车链接能否保留定制尺寸/帘头/衬布，核查折扣码填充与叠加。 | 输出排查结论与截图证据至 `marketing/email/`；若确认链接或折扣故障，上报行标「需纳入今日派工」。 |
| **小样 16 步自动化流核查** | 核对近期付费小样单是否 100% 进入并保持 Active；校验已购成品者自动退出、有签收依据才写已送达。 | 按 7/14/30 天成熟批次追踪样品→成品升级率；异常卡滞立即标 P1 上报。 |
| **Gmail 已发内容核对** | 核对已发黑五/网一及测试邮件的主题、优惠文案、链接与落地页是否与站内一致。 | 产出核对表落盘 `marketing/email/`，同步刷新 `ops/current-campaign.md` 与 `ops/handoff.md`。 |

## 4. 安全与授权红线

- **授权边界**：对外群发 Omnisend 邮件、修改生效中的自动化流、通过 Gmail 正式对外发信前，**必须获得用户明确确认**。
- **脱敏红线**：写入 Git 仓库的文档与案例严禁出现真实个人邮箱、顾客邮箱/订单 PII、API Token 或 `.env`；一律用 `<GMAIL_ACCOUNT>`、`<RECIPIENT_EMAIL>`、`<OMNISEND_API_KEY>` 占位。

## 5. 按需查阅

- [Freshine 邮件流实操与排查手册](references/freshine-email-playbook.md)：16 步小样流核查要点、弃结账定制还原测试表、优惠叠加实测矩阵与 Gmail 核对清单。
- [通用 DTC 邮件与自动化流技能](../../../../skills/dtc-email-omnisend/SKILL.md) · [Freshine 品牌画像](../../BRAND.md) · [本地 MCP 取数手册](../freshine-dtc-operations/references/mcp-tools.md)
