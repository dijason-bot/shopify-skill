---
name: freshine-video-director
description: Freshine 美国站（freshinelife.com）网站视频脚本设计与 Seedance 2.0 导演制作专属技能。组合调用通用层 `dtc-video-scripting`（v1.0），固化 `@freshine_style` 视觉锁定线、定制布帘/电动轨（Aether）与安装教程视频矩阵、CWV 封面懒加载及 Freshine 品牌合规红线。
scope: brand
brand: freshine
version: "1.0"
updated: 2026-12-25
---

# Freshine 网站视频脚本与导演制作技能（v1.0）

本技能组合调用通用层 `dtc-video-scripting`（v1.0），专用于 **Freshine（`freshinelife.com`）** 的官网 PDP、集合页、安装/测量教程及社媒广告视频脚本设计、分镜表产出与 Seedance 2.0 提示词工程。

---

## 一、Freshine 跨镜头 `Lock Line`（`@freshine_style` 视觉锁定线）

所有产品与场景视频脚本均须维持统一视觉调性（与 `Elara` 主图风格一致）：
- **光线与色温**：柔和自然北美午后侧逆光（warm diffused afternoon sunlight），严禁过曝死白或廉价冷荧光；
- **空间美学**：低饱和暖中性色（ivory / warm sand / natural oak / matte plaster wall），现代有机轻奢（Modern Organic Luxury）极简客厅/餐厅/主卧；
- **材质真实感**：突出高密度亚麻编织肌理、垂坠 S 型波浪（`Body Memory Shaped`）与哑光金属杆轨质感。

---

## 二、优先服务的 4 类官网视频矩阵

| 视频类型 | 投放位置 | 目标时长 | 核心卖点物理锚点（拒绝空话） |
|---|---|---|---|
| **1. 电动套装核心短片（当前最高优）** | `/collections/motorized-curtains` & `Aether` 套装 PDP | `12–15s`（拆 3–4 镜） | 轻拉 4 英寸自动启动（Light Trigger）、`~30 dB` 静音滑行、USB-C / 太阳能板充电特写、Apple Home / Alexa 语音开合 |
| **2. 蛇形帘 / 定制布帘质感片** | `Ripple Fold` / `Celina` / `Elara` PDP | `8–12s` | 手抚亚麻肌理、微风下 `Body Memory Shaped` 恒定 S 型褶皱、遮光衬布闭合前后光线对比 |
| **3. 安装与测量教学短视频** | `/pages/measurement-tool` & 视频教程页 & 新博客 | `15–45s`（分段续写） | 硬质金属卷尺贴墙测量读数、顶装/墙装支架卡入轨道、单开/双开叠宽预留 |
| **4. 社媒/广告 Hook 短视频** | Meta / IG Reels / YouTube Shorts | `15–30s`（9:16） | 前 3 秒痛点钩子（高挑窗难拉 / 晨光刺眼 / 杂乱电线）→ 电动一键闭合对比 → CTA 领小样 |

---

## 三、Freshine 专属合规与制作红线

1. **开工必读官网真实 PDP**：写任何产品视频脚本前，必须先核对 `freshinelife.com` 对应 PDP 实时参数（如 `Aether` `~30 dB`、`110.2 lb`、`Split/Left/Right Draw`、`Matter over Thread`），**严禁照抄竞品参数或凭空编造续航小时数**。
2. **品牌与交期口径**：官方品牌名 **`FreShine`**；字幕/旁白写交期时统一区分 **定制单 `7–14 day shipping`、小样 `2–5 day shipping`**（小样费可抵扣定制单）。
3. **绝对禁词**：视频画面角标、字幕、旁白、封面图与提示词中**严禁出现 `OEKO-TEX® Standard 100`**。
4. **官网性能（CWV）硬约束**：所有嵌入官网 PDP / 集合页的视频交付包须同步注明 **静态 WebP 封面图 + 点击加载（Facade）** 方案，严禁首屏自动拉流拖垮移动端 `LCP ≤ 2.5s`。
5. **语言规范**：内部导演方案、分镜说明与审核记录使用简洁中文；面向美国客户的旁白、字幕与屏幕花字使用自然美式英文。
6. **授权边界**：最终脚本与生成成片上架官网前，须经用户明确确认。

---

## 四、产物落盘与 GitHub / 云盘归档

- **本地专属落盘目录**：`marketing/video-scripts/`（建议分 `motorized/`、`pdp/`、`tutorials/`、`ads/` 与 `assets/`）。
- **协同上报**：每次完成脚本包或经验沉淀后，更新 `ops/handoff.md` 的「网站视频脚本与导演制作」上报行。
- **云盘归档**：按 `ops/gdrive-sync-protocol.md` 归档至 `freshine/09_品牌资产与店铺质量/`（Folder ID: `1fx9NhtRAMqJZsyzOFRUFQwuJ5IEymVp6`）。
- **经验沉淀 → GitHub**：可复用的新运镜公式与排坑技巧，经脱敏标注 `Skill 待总管验收` 后，由总管统一审校并推送至 `shopify-skill`。
