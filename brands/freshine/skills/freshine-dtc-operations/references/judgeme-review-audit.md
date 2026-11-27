# Judge.me 评价风控与 SEO / GEO 巡检规范

本规范适用于 `freshinelife.com` 的 Judge.me Reviews 每日 08:00 增量巡检与口碑运营。

## 1. 核心执行铁律

1. **自动忽略已隐藏评价**：凡 `hidden=true`、`published=false` 或 `curated=spam` 的评价，代表人工已经处理完毕，**直接跳过，不再重复提醒**。
2. **必须输出 Judge.me 后台可直接搜索的定位字段**：Judge.me 后台不支持按内部 API Review ID 搜索，报告中**每条预警必须给出完整「评价标题（Title）」+「完整邮箱（Email）」+「作者名」+「商品名称」**，方便运营一键复制检索核实。（邮箱仅限内部排查与邮件报告使用，严禁公开传播。）
3. **增量断点不重复巡检**：日常巡检固定运行 `python3 shopify/reviews-moderation/scripts/audit_judgeme_reviews.py --incremental`，脚本通过 `shopify/reviews-moderation/output/state.json` 记录 `last_seen_review_id`，只审核断点之后的新评价。
4. **过滤正常双提误报**：已验证买家同时提交 1 条商品评 + 1 条 `Judge.me Shop Reviews` 属正常行为，不计入高频刷评。
5. **只读预警与 FTC 合规**：严禁未经用户确认自动删评；真实已购差评（Verified Buyer）绝不可删除。

## 2. SEO 与 GEO（生成式搜索）影响分级标准

| 级别 | 触发特征 | 对 SEO / GEO 的具体影响 | 推荐处置动作 |
|---|---|---|---|
| 🔴 **高危必隐藏** | 测试占位词（`test`/`demo`）、脏话辱骂、外链/导流广告、乱码刷屏 | 破坏 Google E-E-A-T 信任度，垃圾外链易触发 Google Spam 降权 | **立即在 Judge.me 后台隐藏** |
| 🟡 **疑似虚假 / 重复 / 与商品不符** | 跨账号复制粘贴文案、**内容与当前商品不符**（跨行业离题、品类强冲突如杆轨页谈罗马帘、系列张冠李戴、属性不符如手动款夸电动遥控）、未验证购买 1~2 星极端攻击评 | **严重伤 SEO/GEO**：重复 UGC 易触发 Google Reviews Spam 降权；**错品评价会污染 PDP 语义相关性，并误导 AI 搜索引擎（ChatGPT/Perplexity）错误总结该商品功能/材质** | **用完整邮箱+标题在后台核实后隐藏（或迁移至正确商品）** |
| 🔵 **真实已购差评（高 GEO 风险）** | Verified Buyer 的 1~3 星差评，尤其是含具体实体痛点（缺安装说明书、发错顶装/壁装、尺寸/面料问题） | **高 GEO 影响**：ChatGPT / Perplexity / Google AI Overviews 总结 Freshine 优缺点时会直接引用具体场景差评 | **严禁删评**；① 客服立即联系补救；② **在 Judge.me 公开用自然美式英文回复解决方案**（让 AI 爬虫同时抓取品牌售后兜底力）；③ 同步产品/运营团队根治 |
| 🌟 **GEO 黄金好评（正向资产）** | Verified Buyer + 5 星 + 长文本 + 含具体房间场景/面料/遮光/定制杆轨等实体词 | 极易被 AI 搜索引擎引用为推荐 Freshine 的核心语料，同时提升长尾词 SEO 权重 | **建议在 Judge.me 加精置顶，并复用进 PDP FAQ 或社媒素材** |

## 3. 定时与省 Token 混合架构

- 每天 **08:00 与 20:00**（每日 2 次，本地 macOS `crontab`: `0 8,20 * * *`）自动执行 `--incremental` 增量巡检，严禁挂载在超长对话中浪费上下文 Token；
- 采用 **「0 Token 本地 Python 规则初筛 + 仅当有新增公开评价时唤起全新空上下文轻量模型（`agy --model flash`）做语义复核」** 混合模式；
- 巡检结果落盘至本地 `shopify/reviews-moderation/output/audit_<YYYY-MM-DD>.md`，并自动通过 Gmail 发送报告邮件至 `<OWNER_EMAIL>`。
