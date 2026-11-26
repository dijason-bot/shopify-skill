# Shopify 活动日志

- 2026-11-18　采用项目本地 LLM Wiki 布局，摄取 8 份既有项目知识、技能与验证底稿，编译 8 篇主题文章，保留旧文档与历史链接。

## [2026-11-18] compile | 8 份知识底稿均有主题文章和来源脚注

## [2026-11-18] output | 安装官方可移植协议并保存迁移报告

## [2026-11-18] lint | 检查 Wiki 来源、链接和索引

记录功能分支、校验结果及 GitHub 访问状态。[草稿 PR 提交检查](output/report-github-pr-preflight-2026-11-18.md)

## [2026-11-26] structure | 建立通用层与品牌专属层行业规范，沉淀 DTC 日报、广告周期校准与 Judge.me SEO/GEO 审核技能

- 新增 `CONVENTIONS.md`（目录分层、YAML Frontmatter 规范、零凭据/零 PII 红线与任意 AI 上手协议）与 `.gitignore`。
- 新增通用技能：`skills/dtc-daily-report/`（含 Google Ads `lag_bucket` 枚举校准与滚动池化 ROAS 方法论）与 `skills/judgeme-review-moderation/`（含增量断点审核脚本、跳过已隐藏评与 SEO/GEO 分级）。
- 新增品牌专属目录：`brands/freshine/`（`BRAND.md`、`freshine-dtc-operations` Skill、16 接口 MCP 契约与动态状态模板），与通用层严格解耦。
- 升级 `judgeme-review-moderation`：新增「商品-内容匹配度双层校验」（跨行业离题 / 品类冲突 / 系列串品规则引擎 + 每日 AI 属性级语义复核）。
