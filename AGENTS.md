# Shopify 项目

知识摄取、编译、查询、维护及产物归档须先读取 [nvk/llm-wiki 官方可移植协议](vendor/llm-wiki/AGENTS.md)，按项目本地模式执行。用户要求将知识库纳入项目版本管理，因此跟踪 .wiki 的内容。

## 目录分层与任意 AI 模型快速上手（必读）

本仓库严格执行 **「通用能力层 + 品牌专属层 + LLM Wiki」** 分层规范，详见 [CONVENTIONS.md](CONVENTIONS.md)：
- **通用层 (`skills/`)**：跨所有 Shopify DTC 品牌可复用的技能与脚本（`shopify-project`、`shopify-page-delivery`、`dtc-daily-report`、`judgeme-review-moderation`）。严禁混入特定品牌名、Token 或客户 PII。
- **品牌层 (`brands/<slug>/`)**：单一品牌专属画像（`BRAND.md`）、专属运营技能、私有 MCP/API 契约与状态模板（如 [brands/freshine/BRAND.md](brands/freshine/BRAND.md)）。
- **目录零随意铁律**：根目录仅允许 `README.md`、`AGENTS.md`、`CONVENTIONS.md`、`.gitignore` 与 6 个受控一级目录（`skills/`、`brands/`、`tools/`、`vendor/`、`wiki/`、`.wiki/`）；新增方法论或技能时须阶段性总结到 `README.md` 并追加 `.wiki/log.md`。
- **安全铁律**：严禁提交任何 `.env`、API Token 或未脱敏顾客邮箱/订单数据；评价风控只读预警、严禁自动删评（遵守 FTC 合规）。

项目以 [LLM Wiki](.wiki/_index.md) 为长期知识入口。执行前查适用技能及最近相关记录，结束时按 Wiki 约定将实际操作、验证证据、结论和未决事项写入执行目录，持续维护可复用结论。

本项目服务于面向美国消费者的定制窗饰 Shopify 店。任务涉及 Shopify 后台、主题、开发、集成或产品更新时，先读 [skills/shopify-project/SKILL.md](skills/shopify-project/SKILL.md)，按任务读取相应参考资料。按用户要求使用中文，涉及买家内容时用自然的美式英语。

- 涉及费率、支付、套餐资格、地区覆盖、API 版本、预览或遗留功能时，查当日 Shopify 官方文档与对应更新日志。用户提供的后台、订单、结算单和设置用于确认本店实际情况。
- 涉及定制窗饰、美国市场、样品邮件、香港主体美元结算、Google 商品和归因时，读取项目实操手册。
- 写入主题或集成前，先定位现有实现与测试入口。预览、测试店或只读查询可用于验证。对正式运营有影响的动作以该任务的授权范围为准。
- 新发现有复用价值时，记入相关参考文档。记录官方链接、核查日期、适用套餐或版本、以及该功能是否在本店验证。

项目采用 nvk/llm-wiki 项目本地模式。先读 [.wiki/_index.md](.wiki/_index.md) 和 [主题指南](.wiki/schema.md)。每项任务将结果写入 .wiki/output/，更新所在目录索引并追加 .wiki/log.md。需要长期引用的脱敏证据进入 .wiki/raw/，编译进 .wiki/wiki/ 后回链；技能更新同步检查对应文章。
