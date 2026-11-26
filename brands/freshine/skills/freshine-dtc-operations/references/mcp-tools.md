# Freshine 本地 MCP 取数手册（16 个只读工具 · 2026-11-25 更新）

- **服务地址**：`POST http://127.0.0.1:8090/mcp`（JSON-RPC 2.0 over HTTP）
- **健康检查**：`GET http://127.0.0.1:8090/health`（完整动态文档：`GET http://127.0.0.1:8080/api/mcp-doc`）
- **核心铁律**：只读、零 AI 依赖（纯本地 MySQL `freshine-data` + SQL/Python 计算，毫秒级响应），绝不写入任何广告或店铺平台。
- **本地客户端封装**：优先使用 `daily-report/scripts/mcp_client.py` 或 `daily-report/scripts/fetch_daily_data.py` 批量取数。

---

## 一、Shopify 销售漏斗、订单明细与 Omnisend（6 个 · 美西日）

| 工具名 | 用途 | 关键参数 | 必守红线 |
|---|---|---|---|
| `get_shopify_funnel` ⭐ | 全店销售+四步会话漏斗+三因子对数增长分解 | `date_from, date_to, compare_from, compare_to, by, top` | 全店权威会话口径（自带官方 bot 过滤）；直接输出 `Δln(GMV)` 分解与 `primary_driver` |
| `get_order_details` ⭐ | 订单明细+折后行小计+折扣码/自动满减分摊 | `date_from, date_to, date_field="la", limit` | **默认传 `date_field="la"`** 按美西日筛选；`subtotal` 已含折扣，勿再减 `total_discounts` |
| `get_customer_history` | 匿名客户历史（累计单数/消费/首复购间隔） | `customer_id, email_hash, date_from, date_to, limit` | **严禁用 `orders_in_local_db` 判断客户价值**，只认官方全量 `orders_count / total_spent` |
| `get_order_attribution` | 订单级首/末触点归因（覆盖 95.6%） | `date_from, date_to, model(first\|last), group_by` | 仅含首/末触点，无中途多触点序列 |
| `get_omnisend_performance` 🆕 | Omnisend 邮件表现（送达/开率/点率/归因收入/自动化） | `date_from, date_to, group_by(activity\|day\|kind\|channel), kind` | 自动化（小样跟进/弃结账）效率为群发 8~25 倍；收入为 Omnisend 自身归因口径 |
| `get_channel_spend_summary` 🆕 | 全渠道花费（Google + Meta）与全店 MER | `date_from, date_to, include_gmv=True` | **严禁直接比 Meta ROAS vs Google ROAS**（Meta 含 1 天浏览归因）；跨渠道只看 **7天+滚动 MER** |

## 二、GA4 流量、落地页与商品漏斗（4 个 · 美西日）

| 工具名 | 用途 | 关键参数 | 必守红线 |
|---|---|---|---|
| `get_traffic_performance` ⭐ | 渠道流量/转化/收入（支持排除机器人） | `date_from, date_to, channel, by(channel\|day), exclude_bots` | **强制传 `exclude_bots: true`**（排除 24 个机器人国，偏差从 +79% 降至 -10%），标注 `human_only` |
| `get_landing_page_performance` | 落地页流量、参与会话与购买转化 | `date_from, date_to, group_by(landing_page\|device\|channel\|day\|landing_page_device), device, channel, landing_page` | 排查具体活动页/品类页（如 Elara / Roman shade）入口变化 |
| `get_product_funnel` | 商品级购买漏斗（浏览→加购→结账→购买） | `date_from, date_to, item_name, device, top` | 诊断具体商品（如 Celina / Darian / 罗马帘）在手机端卡在哪一步 |
| `get_sample_vs_formal` | 样品 vs 成品事件对比 | `date_from, date_to, by(day\|event), top` | **无 item 维度**（仅按日期×事件名汇总），无法拆到具体商品的样品加购 |

## 三、Google Ads 投放与转化回补（6 个 · 香港互动日）

| 工具名 | 用途 | 关键参数 | 必守红线 |
|---|---|---|---|
| `get_ad_performance` | 账户/系列/广告组 日表现 | `date_from, date_to, level(account\|campaign\|ad_group)` | 香港互动日；只认 `conversions_value`，禁用 `all_conversions_value` |
| `get_conversion_snapshots` ⭐ | 转化回补快照矩阵（D7/D14/D28 ROAS） | `campaign_id, interaction_date_from/to, snapshot_date_from/to, include_maturity, page` | 只认 `data_status=complete` 且 `exact=true`；`is_settled` 需满 28 天 |
| `get_conversion_lag` | 转化延迟分桶与成熟度曲线 | `campaign_name, snapshot_date` | 评估高客单窗帘长决策周期的归因回补节奏 |
| `get_campaign_structure` | 系列预算、出价策略与 tROAS 配置 | `status` | 调整预算前必查当前配置 |
| `get_product_performance` | 商品×系列×日表现 | `date_from, date_to, min_cost` | **仅覆盖 SHOPPING**，拿不到 PMax 商品表现 |
| `get_traffic_breakdown` | 搜索词/关键词/网络/设备结构 | `dimension(search_term\|keyword\|network\|device)` | 排查品牌词 vs 非品牌词及搜索词浪费 |

---

## 四、已知数据盲区（分析时必须主动规避与声明）

1. **PMax 黑盒**：PMax 约占 43% 广告花费，目前无 `ad_group / asset_group` 明细与商品级数据，也无展示/搜索网络拆分。
2. **GMC 状态缺失**：无商品拒登原因、主图与品类审核状态（需后续接 Merchant API）。
3. **转化回补积累期**：快照自 `2026-11-13` 起每日采集，满 14 天（11/27）才有首批 D14 真快照，满 28 天（12/11）才有首批 D28 真快照。
4. **GA4 跨 session 限制**：不提供 `clientId/userPseudoId`，无法还原单用户完整多日路径；自定义事件无 `item` 维度。
5. **未接入数据源**：Omnisend 邮件送达/点击、Meta Ads 花费明细、SKU 级可变成本（COGS/物流/支付）目前尚未进入 MCP，需人工补充或留白注明。
