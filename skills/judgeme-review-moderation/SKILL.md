---
name: judgeme-review-moderation
description: 通用 Judge.me Reviews 每日增量评价风控与 SEO/GEO 影响巡检技能。自动忽略已隐藏/未发布评价，按增量断点不重复巡检，识别测试垃圾评、脏话、外链、重复刷评、商品不符及影响 SEO/GEO 的真实差评与黄金好评，输出 Judge.me 后台可直接搜索的完整标题与邮箱，并支持本地 crontab + 空上下文轻量 AI 混合省 Token 架构。
scope: generic
version: "2.1"
updated: 2026-11-27
---

# Judge.me 评价风控与 SEO / GEO 巡检（通用技能）

## 1. 核心执行铁律

1. **自动忽略人工已隐藏评价**：跳过 `hidden=true`、`published=false` 或 `curated=spam` 的评价，不重复提醒已处理记录。
2. **输出 Judge.me 后台可直接搜索的定位字段**：Judge.me 后台不支持用内部 API Review ID 检索；每条预警必须输出 **完整评价标题（Title）+ 完整邮箱（Email）+ 作者名 + 商品名称 + 时间**（邮箱仅限内部排查与邮件报告，严禁公开或提交 Git）。
3. **增量断点防重复**：日常运行 `--incremental`，通过本地 `output/state.json` 记录 `last_seen_review_id`，只巡检断点之后的新评价。
4. **过滤正常双提误报**：已验证买家（Verified Buyer）同时提交 1 条商品评 + 1 条 `Judge.me Shop Reviews` 不计入高频刷评。
5. **只读预警与 FTC 合规**：严禁自动删评；真实已购差评绝不可删除，应转为客服挽回与公开专业英文回复。
6. **凭据零泄露**：`JUDGEME_SHOP_DOMAIN` 与 `JUDGEME_API_TOKEN` 仅放本地 `chmod 600` 的 `.env` 或环境变量，严禁入库或打印日志。

## 2. 四级风控与 SEO / GEO 影响矩阵

| 级别 | 触发特征 | SEO / GEO 影响 | 推荐处置 |
|---|---|---|---|
| 🔴 **高危必隐藏** | 测试占位词（`test`/`demo`/`asdf`）、脏话变体（`fuck`/`f*ck`/`shit`）、垃圾外链/导流、纯乱码 | 破坏 Google E-E-A-T 信任度，外链易触发 Spam 降权 | **立即在 Judge.me 后台隐藏** |
| 🟡 **疑似虚假 / 重复 / 与商品不符** | 跨账号复制粘贴文案、**内容与当前商品不符**（跨行业离题、品类强冲突、系列名张冠李戴、属性不符如手动款夸电动遥控）、非 Verified Buyer 1~2 星攻击评 | **严重伤 SEO/GEO**：重复 UGC 易触发 Google Reviews Spam 降权；**错品评价会污染商品页语义相关性，并误导 AI 搜索引擎回答该商品功能/材质** | **用完整邮箱+标题在后台核实后隐藏（或迁至正确商品）** |
| 🔵 **真实已购差评（高 GEO 风险）** | Verified Buyer 1~3 星差评（含缺说明书、发错货、尺寸/物流等具体场景痛点） | **高 GEO 影响**：ChatGPT / Perplexity / Google AI Overviews 总结品牌优缺点时会直接引用具体场景差评 | **严禁删评**；客服补救 + **公开用自然美式英文回复解决方案**（让 AI 爬虫同时抓取品牌售后兜底力） |
| 🌟 **GEO 黄金好评** | Verified Buyer + 5 星 + 长文本 + 含具体使用场景与品类实体词 | 极易被 AI 搜索引擎引用为推荐语料，提升长尾 SEO | **加精置顶并复用至 PDP / FAQ** |

## 3. 商品-内容匹配度双层校验机制

Judge.me API 每条评价均返回 `product_title` 与评价正文 `title + body`，足以支撑双层匹配度校验：
1. **规则层（确定性脚本，零 token）**：自动跳过 `Shop Reviews`，通过 `product_relevance` 配置检测 ① 跨行业离题词、② 品类强冲突（如配件页只谈主品面料）、③ 系列名张冠李戴（排除 `paired with / matching` 正常搭配语境）。
2. **语义层（每日增量 AI 复核）**：对每日新增的少量评价，由 Agent 逐条对照 `product_title` 检查属性级不符（如手动款评价夸电机遥控、透光纱帘夸 100% 全遮光）；当仅凭商品标题无法确认细节属性时，标注「待对照商品页核实」，绝不主观臆断。

## 4. 省 Token 混合定时架构（推荐：本地 Crontab + 空上下文轻量 AI）

严禁在超长主对话里挂载高频 AI 定时任务（每次唤醒会重发整段历史上下文）。推荐采用 [cron_judgeme_audit.example.sh](scripts/cron_judgeme_audit.example.sh) 混合架构（例如 `0 8,20 * * *` 每日 08:00 & 20:00）：
1. **0 Token 门禁**：本地 crontab 先跑 Python `--incremental`；若新增公开评价数为 `0`，直接退出（0 Token、不打扰）。
2. **空上下文轻量 AI 复核**：仅在有新增公开评价时，唤起全新空上下文轻量模型（如 `agy -p ... --model flash --effort low`）读取 `latest_run.json` 指向的新评原文做语义级商品匹配与 SEO/GEO 复核，并通过邮件插件发送报告。

## 5. 快速使用

```bash
# 首次全量建基线（近 30 天）
python3 skills/judgeme-review-moderation/scripts/audit_judgeme_reviews.py --incremental --days 30

# 每日定时增量巡检（仅查断点之后新评价）
python3 skills/judgeme-review-moderation/scripts/audit_judgeme_reviews.py --incremental
```
