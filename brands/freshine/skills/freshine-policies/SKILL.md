---
name: freshine-policies
description: Freshine 美国站（freshinelife.com）网站协议与合规专项技能。统筹 Return Policy、Shipping / Worry-Free Service、Perfect Fit Guarantee、Lifetime Limited Warranty 及 Terms of Service 的起草、跨协议一致性核验、云盘同步与总管上报。组合调用通用层 `dtc-policies` 技能。
scope: brand
brand: freshine
version: "1.0"
updated: 2026-12-14
---

# Freshine 网站协议与合规专项手册（Policy）

本技能是 Freshine 多会话协同体系中 **「网站协议（Policy）」** 专项会话的操作规范，组合调用通用层 [dtc-policies](../../../../skills/dtc-policies/SKILL.md) 方法论，确保 `freshinelife.com` 全站协议口径一致、合法合规且兼顾转化。

## 1. 职责边界与落盘映射

- **只负责本专项**：网站协议与合规条款起草/修订、全站跨协议冲突核查、PDP 信任背书与独立协议页双版本文案、以及协议台账维护。
- **严禁越界**：不修改其他专项目录、不改动 `ops/handoff.md` 的其他专项行与总管全局派工区、不擅自切换 `shopify-skill/` Git 分支或修改根目录 `README.md`。
- **专属产物目录**：`shopify/policies/`（协议定稿、风控摘要与 `README.md` 台账均落盘于此）。
- **云盘同步目录**：Google Drive `freshine/02_网站协议与帮助文档/`（Folder ID：`1IozMlJuMJJGqW0t3N-KkiZku8zmstu1c`）。新增传 `--parent 1IozMlJuMJJGqW0t3N-KkiZku8zmstu1c`，修订用 `gdrive mutate update` 原地覆盖 `.md` 原文件（遵守 `ops/gdrive-sync-protocol.md`）。
- **总管上报**：在 `ops/handoff.md`「各专项会话上报区」维护 **`网站协议（Policy）`** 行（时间 + 一句话结论 + 是否需总管介入 + 产物路径 + 云盘同步备注）。

## 2. Freshine 全站协议矩阵（职责零重叠）

| 协议 / 页面 | 核心职责 | 关键业务红线 |
|---|---|---|
| **Return Policy** (`/pages/return-policy`) | 排产取消、30 天开箱品牌错漏（包标准运费重做）、未购保客户量错 50% 正价重订 | 下单 **4 小时**内免费改/退；超时收实付净额 **50% 生产调整费**；50% 重订不可叠加促销码 |
| **Shipping & Worry-Free** (`/pages/shipping-policy`) | 生产配送时效、PO Box 规则、优先排产、VIP 客服与物流破损/丢件/延误 | 正式定制单 `7–14 day shipping`、小样单 `2–5 day shipping`（小样费可抵扣定制单）；Worry-Free 仅管优先排产与物流支持，**严禁**写入尺寸重做折扣；全站禁用 `OEKO-TEX® Standard 100` |
| **Perfect Fit Guarantee** (`/pages/perfect-fit-guarantee`) | 付费尺寸保护（布帘 \$19.99/panel、罗马帘 \$29.99/shade） | 送达 **30 天内**理赔；罗马帘宽 >1"/高 >2"、布帘遮挡宽 >5"/高 >2"；**换货运费客户承担**；正价补差；单品 1 次/家庭终身 4 件多维核验；≥\$300 可要求捐赠/销毁证明；超 4 小时保费不退 |
| **Lifetime Limited Warranty** (`/pages/warranty-policy`) | **仅限定制布帘**长期材质与工艺制造缺陷（已剥离罗马帘/五金/电动） | PDP 放营销温度版，独立页放法务严谨版；商业单按单书面确认（未确认默认 1 年）；旧品三选一处置（预付寄回/慈善捐赠/客户自行处理）；客户出运费与拆装费 |

## 3. 每次新增/修订协议的强制流程

1. **先读状态、只读知识库与线上基线**：核对 `vendor/wiki/concepts/freshine/freshine-capability-facts.md`（严守 `Aether` 停电不能手动拉动、`Kaelen` 不能手动拉开合、`Darian` 角部会受阻等红线）、`vendor/wiki/concepts/freshine/freshine-policies.md`、`shopify/policies/README.md` 及线上 `freshinelife.com/pages/...` 实时文本，确认无本地/线上口径漂移。
2. **跨协议查重**：逐一核验新条款是否与上述 4 份协议及 `Terms of Service` 第 13 节冲突。
3. **双语产出**：对客文案用自然**美式英文**（与竞对拉开措辞距离），内部评审与风控摘要用简洁**中文**。
4. **确认、归档与同步**：
   - 未经用户明确确认，严禁发布或修改 Shopify 线上页面；
   - 定稿后写入 `shopify/policies/<kebab-case>.md`，同步至云盘 `1IozMlJuMJJGqW0t3N-KkiZku8zmstu1c`，并更新 `ops/handoff.md`。

## 4. 安全与脱敏红线

- 写入 `shopify-skill/` 的文档严禁出现真实个人邮箱、顾客 PII、订单明细、API Token 或 `.env`；对外公开客服邮箱统一写 `support@freshinelife.com` 或使用占位符。
