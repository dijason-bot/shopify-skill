---
name: freshine-video-director
description: Freshine 美国站（freshinelife.com）网站视频脚本设计、资产表与多宫格分镜、Blender 程序化白模预演及 Seedance 2.0/2.5/Kling/Veo 导演制作专属技能。组合调用通用层 `dtc-video-scripting`（v1.2），固化 `@freshine_style` 视觉锁定线、定制布帘/电动轨（Aether × Ripple Fold）白模与实景双阶段制作规范、双轨微字幕安全区、CWV 封面懒加载及 Freshine 品牌合规红线。
scope: brand
brand: freshine
version: "1.2"
updated: 2026-12-25
---

# Freshine 网站视频脚本与导演制作技能（v1.2）

本技能组合调用通用层 `dtc-video-scripting`（v1.2，含两份核心参考：`references/blender-previz-and-greybox-to-video.md` 与 `references/cinematic-grammar-and-multi-model-prompts.md`），专用于 **Freshine（`freshinelife.com`）** 的官网 PDP、集合页场景卡片、安装/测量教程及社媒广告视频制作。

---

## 一、Freshine 资产表前置与双阶段 `Lock Line`

开工制作任何系列视频前，须先按通用层 v1.2 建立 **3 类资产清单（人物 / 空间 / 产品与道具）**，并结合本机 `Blender`（白模几何轨）或免费 Gemini Pro（Nano Banana 3 `@freshine_style` 关键帧/宫格图）锁定参考源：

- **白模预演期（Clay Previz）**：严格执行 **5 级灰度 + 粗糙度分层**（`Aether` 亮白顶轨 `95% / R 0.25` + 天花墙 `78%` + `Ripple Fold` 帘布 `62%` / 褶谷 `40%` + 深炭灰窗框 `25%` + 家具人物 `50–58%`），防止白轨融入白顶；**严禁出现顶/底漏光、外露电机柱或尴尬微缝等易被误判为工艺瑕疵的细节**；人物白模须带清晰五官、可动眼睑与手部/呼吸动作，供 Seedance `@Video1` 精准追踪。
- **实景转制期（`@freshine_style`，对齐 `Elara` 主图标杆）**：
  - **光线与色温**：自然北美日光/暖灯（按 4 时段错峰：清晨暖金、午后柔白、薄暮蓝暖对比、入夜暖灯），严禁过曝死白或廉价冷荧光；
  - **空间美学**：低饱和暖中性色（ivory / warm sand / natural oak / walnut / matte plaster wall），现代有机轻奢（Organic Modern × Warm Minimalism）；
  - **材质真实感**：突出暖米灰哑光亚麻编织肌理、`Body Memory Shaped` 均匀连续 S 型波浪（`Ripple Fold`）与精工铝轨/哑光五金质感。
- **离线预检必做**：向 Seedance 2.0/2.5、Kling 或 Veo 输出提示词前，必跑通用层 5 项离线诊断（指令冲突 / 单拍过载 / 焦段与轴线 / `@` 角色声明 / 防崩约束）。

---

## 二、优先服务的 4 类官网视频矩阵

| 视频类型 | 投放位置 | 目标规格 | 核心卖点物理锚点（拒绝空话） |
|---|---|---|---|
| **1. 电动套装 4 场景系列（当前最高优）** | `/collections/motorized-curtains` & `Aether` 套装 PDP | `4:3` (`960×720` 白模 / `1440×1080` 成片) · `24 fps` · `10s`（240 帧） | 统一 **`Aether` 白色明装顶轨（`White PG-01`）+ `Ripple Fold` 波浪褶**：`01` 薄暮餐厅语音闭帘（`Matter over Thread`）、`02` 清晨主卧定时开帘（`~30 dB` 静音 `0%→70%`）、`03` 午后客厅 15 通道双窗群控（`Channel 00`）、`04` 入夜主卧轻拽启动（`Light Trigger`，松手后独立滑行 `≥3.5s`） |
| **2. 蛇形帘 / 定制布帘质感片** | `Ripple Fold` / `Celina` / `Elara` PDP | `8–12s` | 手抚亚麻肌理、微风下 `Body Memory Shaped` 恒定 S 型褶皱、遮光衬布闭合前后光线对比 |
| **3. 安装与测量教学短视频** | `/pages/measurement-tool` & 视频教程页 & 新博客 | `15–45s`（每 `5–10s` 节拍分段续写） | 硬质金属卷尺贴墙测量读数、顶装/墙装支架卡入轨道、单开/双开叠宽预留 |
| **4. 社媒/广告 Hook 短视频** | Meta / IG Reels / YouTube Shorts | `15–30s`（`9:16`） | 前 2 秒痛点钩子（高挑窗难拉 / 晨光刺眼 / 杂乱电线）→ 电动一键闭合对比 → CTA 领 `2–5 day` 小样 |

---

## 三、Freshine 专属制作、交付与合规红线

1. **开工必读官网真实 PDP、上游事实红线表 & 五金防失真距离红线**：写任何产品视频脚本前，必须先核对 `vendor/wiki/concepts/freshine/freshine-capability-facts.md` 与 `freshinelife.com` 对应 PDP 实时参数（如 `Aether` `~30 dB`、`110.2 lb`、`1.2 N.m`、`2.0mm` 铝轨、`5 1/2"` 中央重叠臂、`Matter over Thread`、`3-Year Warranty`），**严禁照抄竞品参数、严禁编造充电小时数/续航月数、严禁硬写未在实时 PDP 核实的轻拉具体英寸数**；**永久停用 3 条已推翻宣称（2026-12-27）：① `Aether` 电动轨（含套装）禁写/禁拍“停电/无电可手动拉动”（含轻拉启动均需电池有电）；② `Kaelen` 有线电动轨禁写“可手动拉开合”；③ `Darian` 杆轨禁写“滑车/挂钩顺畅过弯”**；中央重叠臂保留闭合遮挡但不做“绝对零漏光”承诺。**若无 1:1 CAD 机械模型，严禁近距离特写展示轨道、滑轮或按扣结构（含轨镜头锁定 `35–45mm`、物距 `≥ 2.5m`），避免 AI 生成假五金导致实物不符**。
2. **品牌与交期口径**：官方品牌名统一 **`FreShine`**；交期严格区分 **定制单 `7–14 day shipping`、小样 `2–5 day shipping`**（小样费可抵扣定制单）。
3. **绝对禁词**：视频画面、字幕、旁白、文件名、Alt Text 与提示词中**严禁出现 `OEKO-TEX® Standard 100`**（取用官网参考图时避开历史残留禁词图）。
4. **双轨纯净画面 + 极简微字幕规范**：
   - 画面零 UI 弹窗/箭头/图标/片尾标版；
   - **Track A（主交付 · 极简微字幕版）**：每条仅留 1–2 句短字幕，在 `960×720` 下固定左对齐 **`x=156 px`、基线 `y=584 px`、`Montserrat SemiBold 28 px`**（兼容 `1:1` 居中裁切且距底留 `18.9%`），单句停留 `≥ 2.25–2.50s`；
   - **Track B（Clean Plate 纯无字母版）**：同步归档 0 文字母版（含无钟面数字底片），专供 **Greybox-to-Photoreal 实景迁移**。
5. **官网性能（CWV）硬约束**：所有嵌入官网 PDP / 集合页的视频须指定**黄金运动中段帧（禁取 `F000` 全暗静态帧）导出 `≤ 60 KB` 静态 WebP 封面 + Facade 点击/入屏懒加载**，保护移动端 `LCP ≤ 2.5s`；循环默认末帧硬切重播，严禁倒放。
6. **语言与授权边界**：内部方案、分镜与验收用简洁中文；面向美国客户的字幕、旁白、网页配套文案与生成提示词用自然美式英文；成片与脚本上架官网前须经用户明确确认。

---

## 四、产物落盘与 GitHub / 云盘归档

- **本地专属落盘目录**：`marketing/video-scripts/`（下分 `motorized/`、`pdp/`、`tutorials/`、`ads/`、`blender/` 与 `assets/`）。
- **协同上报**：每次完成脚本包、白模工程或 Skill 升级后，更新 `ops/handoff.md` 的「网站视频脚本与导演制作」上报行。
- **云盘归档**：按 `ops/gdrive-sync-protocol.md` 归档至 `freshine/09_品牌资产与店铺质量/`（Folder ID: `1fx9NhtRAMqJZsyzOFRUFQwuJ5IEymVp6`），仅传定稿且后续同文件原地 `update`。
- **经验沉淀 → GitHub**：可复用方法论拆入通用层 `shopify-skill/skills/dtc-video-scripting/` 与品牌层 `shopify-skill/brands/freshine/skills/freshine-video-director/`，在 `ops/handoff.md` 标注 **`Skill 待总管验收`**，由总管统一脱敏审计并推送至 GitHub。
