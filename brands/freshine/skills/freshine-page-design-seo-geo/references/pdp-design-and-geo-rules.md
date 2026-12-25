# FreShine 高客单定制 PDP 设计规则、底层逻辑与跨品类衍生指南

> **沉淀来源**：基于 `Celina` 实时 PDP 审计与对标 `TWOPAGES Liz® Ripple Fold + Lora Track` 拆解总结（2026-12-24）。  
> **适用范围**：`freshinelife.com` 全站高客单定制商品详情页（蛇形帘套装 → 电动窗帘/轨道 → 捏褶帘 → 罗马帘），以及配套集合/结合页。

---

## 一、6 大核心 PDP 规则与「为什么要这么做」

| 编号 | 页面规则（怎么做） | 底层逻辑（为什么要这么做） |
|---:|---|---|
| **1** | **计价单位与套装边界首屏明示**：套装页主价旁直接写 `/ Set (Curtains + Track)`，单幅页写 `/ panel`；步进器同步标 `Set` 或 `Panel` | 消除高客单买家最常见的“以为是一对价”或“怕买错轨道”恐惧；降低客诉与 Meta 买家反馈分风险 |
| **2** | **分步选配器 + `?` 解释弹窗 + 真工具内链**：每步配简短 `?` 说明，尺寸区直连真实 `/pages/measurement-tool`（严禁 `href="#"` 死链）；清晰提示 `Width` 口径（`Per-Panel` 或 `Total Coverage`） | 降低选配决策瘫痪、提高加购率；避免 Google Ads 因死链或移动体验差扣分 |
| **3** | **纯 HTML 量化参数表 + 系列对比表（禁只放图片）**：关键尺寸（`Key Dimensions`）、遮光率（`Shading Rate`）及同系列对比（如 `Celina vs. Elara`）**必须用 HTML 表格**呈现，图片仅作辅助 | **Google Gemini 商品比较（Shopping Graph）** 与 AI 引擎无法稳定提取图片里的小字数字；HTML 表格能被直接解析并引用 |
| **4** | **完整机器可读 Schema + 零自相矛盾**：用 `ProductGroup` + `hasVariant` 归组颜色变体，**显式输出 `material`、`category`、`additionalProperty`**、`priceValidUntil`、`shippingDetails`、`hasMerchantReturnPolicy` 与 `FAQPage`；确保规格表上限与下拉框可选项 **100% 一致** | 补齐竞品（如 TWOPAGES 缺 `material`/`additionalProperty`）的短板；防止 GMC Feed 与页面矛盾引发拒审或 AI 降权 |
| **5** | **轻量化参数化 `How to Style`（3 场景卡）**：每卡 35–45 词，只写 **`房间场景 + 色号 + 倍数/衬布 + 安装/杆轨 + 内链`**，禁写空洞形容词；移动端用横向滑动节约首屏后长度 | 空洞情绪软文零 GEO 权重；带具体 SKU 参数的搭配方案会被 AI 直接抽取为推荐答案，并拉高杆轨配件连带率 |
| **6** | **保速度不减信息（CWV 红线）**：文字/表格几乎不拖慢速度，真正拖慢的是**首屏视频、未压缩大图与臃肿 JS**。首屏主图用 WebP（`<150–200KB`、`fetchpriority="high"`、禁 `loading="lazy"`）；视频一律用**静态封面点击加载（Facade）**；非首屏评价/推荐/弹窗懒加载（`content-visibility: auto`）；守住 `LCP ≤ 2.5s`、`INP ≤ 200ms`、`CLS ≤ 0.1` | 兼顾 PageSpeed 分数、广告着陆页质量分与 SEO/GEO 排名，避免“内容做全了但页面变慢掉权重” |

---

## 二、向其他品类衍生时的「可复用骨架 + 品类专属替换项」

所有定制品类复用同一套 **Buy Box → 5 Tab → 关键尺寸/参数 HTML 表 → 遮光/功能对比 → 系列横向对比 → 3 卡 `How to Style` → 4 卡支持 → 6–8 问 FAQ → 评价/Q&A** 骨架，仅按品类替换下表核心字段：

| 品类 | 计价单位建议 | 选配器核心新增/替换步 | `Key Dimensions` 专属参数（HTML 表） | 政策/质保必区分项 |
|---|---|---|---|---|
| **Ripple Fold 蛇形帘 + 轨道套装** | `/ Set` | `Track Color`、`Track Size`、`Ceiling/Wall Mount`、`Fullness`、`Body Memory Shaped` | 滑轮间距、轨顶至帘顶间隙、扣距、离墙距、堆叠宽度 | 布帘享 `Lifetime Limited Warranty`，轨道适用单独质保 |
| **Motorized 电动窗帘 / 电动轨道** | `/ Set` 或 `/ Track` | `Power Type`（锂电充电/插电/硬接线）、`Smart Ecosystem`（Remote/App/Matter/语音，**以实测 SKU 为准**）、`Opening Style`（单开/双开） | 轨道长度、最大承重、电机噪音（dB）、续航周期、供电线长、离墙距、兼容协议表 | 明确电机/电动轨适用单独质保与定制不可退条款 |
| **Pinch Pleat / Euro Pleat 捏褶帘** | `/ panel` | `Pleat Style`（Double `2x` / Triple `2.5x`）、`Rod/Ring/Pin Hook` 配套提醒 | 帘头高度、褶皱深度、挂钩可调范围、拼幅阈值（`>102" L` & `>51"`/`41"` `W`） | 明确 `Width = Per-Panel Finished Width` |
| **Roman Shades 定制罗马帘** | `/ shade` | `Mount Type`（Inside / Outside）、`Lift System`（Cordless / Motorized）、`No-Drill`（如支持） | 最小窗框深度、内嵌扣减规则、堆叠高度、续航（电动款） | **不纳入布帘 `Lifetime Limited Warranty`**（按独立罗马帘质保执行） |

---

## 三、上线前 6 项强制终检红线

1. **品牌与交期**：统一 **`FreShine`**；**正式定制单 `7–14 day shipping`**，**样品/小样 `2–5 day shipping`**（小样费可抵扣定制单）。
2. **禁词清零**：全页 HTML、图片角标、Alt、FAQ、Schema **严禁出现 `OEKO-TEX® Standard 100`**。
3. **参数真源**：所有 GSM、混纺比例、遮光率、轨道/电机机械参数须来自 `freshinelife.com` 实时 PDP 或工厂实测，**严禁照抄竞品数值**。
4. **URL 卫生**：全部商品卡片链接与 Canonical 统一为 `/products/<handle>`（禁 `/collections/.../products/...`）；`BreadcrumbList` 与页面可见面包屑一致。
5. **结构化校验**：上线测试环境用 Google Rich Results Test 校验 `ProductGroup` + `FAQPage` + `BreadcrumbList` 零报错。
6. **速度与人工确认**：手机端 PageSpeed 核验 `LCP/INP/CLS`；提交预览链接获用户明确确认后再发布。
