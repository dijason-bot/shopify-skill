---
name: dtc-video-scripting
description: 通用 DTC 独立站视频导演、资产表与多宫格分镜、Blender 程序化 3D 白模预演（Code-as-Previz）及跨模型提示词编译（Seedance 2.0/2.5、Kling、Veo）技能。融合导演思维、电影戏剧调度与剪辑动机、4 栏结构化时间轴语法、离线预检诊断、双轨交付与 CWV 性能红线。
scope: generic
version: "1.2"
updated: 2026-12-25
---

# DTC 独立站视频导演、程序化白模与多模型成片技能（通用层 v1.2）

本技能将 **电影戏剧调度**、**制片级资产表与分镜板**、**Blender 程序化 3D 白模预演（Code-as-Previz）** 与 **跨模型结构化提示词工程（Seedance 2.0/2.5 / Kling / Veo）** 整合为端到端流水线，彻底消除纯文本抽卡导致的几何变形、焦段乱跳、角色漂移与叙事断裂。

---

## 一、全链路 5 步制片工作流（禁止跳过前置资产锁定）

1. **Step 1 · Script & Dramaturgy（脚本与动机调度）**：
   - 先定 1 句话 `Scene Logline`（核心动作 + 空间 + 情绪）；
   - 所有运镜必须**有动机（Motivated Camera）**，剪辑切点遵循动作连贯与视线轴线优先；单镜只保留 **1 个核心物理动作 + 1 个主导四维运镜**，并强制写死等效焦距（`24mm / 35mm / 50mm / 65mm / 70mm`）防模型焦段乱跳。
2. **Step 2 · Asset List Lock（先锁 3 类资产清单再出视频）**：
   - **人物表（Persona Sheet）**：外观、服装、发色与多视角设定；
   - **空间表（Scene Keys）**：固定房间结构、主光源方向与色温；
   - **道具与产品表（Prop & Product Assets）**：核心产品硬件截面/纹理与交互道具实拍图，显式分配 `@Image1..N` 角色，不让模型猜用途。
3. **Step 3 · Previz（双轨选一：多宫格静态分镜板 OR Blender 白模）**：
   - **情绪/人物叙事片**：先用图片模型出关键帧或 **4/9 宫格分镜板（Storyboard Grid）** 锁定连贯构图；
   - **精密结构/固定轨道/前后同机位对比片**：走 **Blender Python（`bpy`）5 模块白模预演** + 5 级灰度分层 + 5 帧与 `320×240` 缩略图验收（详见 `references/blender-previz-and-greybox-to-video.md`）。
4. **Step 4 · 4-Block Multi-Model Prompt Compilation（结构化编译）**：
   - 告别散文长段落，强制拆为 **`Global Style & @Mapping` / `Subjects & Environment Anchors` / `Timed Action Beats` / `Constraints`** 四栏；按目标引擎（Seedance 2.0/2.5、Kling、Veo）输出适配语法（详见 `references/cinematic-grammar-and-multi-model-prompts.md`）。
5. **Step 5 · Offline Diagnostics（生成前 0 成本离线预检）**：
   - 生片前必查 5 项：指令冲突、时间线过载（单节拍 `≤ 1` 事件）、焦段/轴线跳变、`@` 角色未声明、以及固定防崩尾缀是否齐全：
     `avoid jitter, avoid temporal flicker, avoid identity drift, preserve exact fabric texture and product geometry`

---

## 二、电商卡片节奏、双轨交付与 CWV 验收红线

1. **前 2 秒必见产品与运动**：电商集合页卡片用户停留极短，**前 `1.0–1.5s` 须先亮产品主体，前 `2.0s` 内进入可见运动或核心触发**；严禁前 3 秒静态空镜。
2. **空间与光学先算后摆**：凡需前景道具（时钟、遥控器、包装字）在 `35mm` 中远景清晰可读，必须提前校核物距与像素字高。
3. **双轨交付与安全区**：
   - 画面零 UI 弹窗/箭头/图标/片尾标版；
   - **Track A（极简微字幕主交付）**：每条仅留 1–2 句短字幕（单句停留 `≥ 2.25–2.50s`），置于兼容 `1:1` 居中裁切与底部控件的安全区（`960×720` 下建议 `x ≥ 140–156 px`、`y ≤ 584–605 px`）；
   - **Track B（纯无字 Clean Plate 母版）**：同剪辑点输出 0 文字母版，供多模态实景迁移与多语言复用。
4. **CWV 与合规底线**：
   - 官网嵌入视频强制 **静态 WebP 封面（`≤ 60 KB`，禁取 `F000` 全暗静态帧，须选黄金运动中段帧）+ Facade 懒加载**，保护移动端 `LCP ≤ 2.5s`；
   - 网页循环优先 **末帧硬切直接重播**（防叠化重影），**严禁倒放**；
   - 严禁夸大或编造未经产品页实测核验的物理指标或认证。

---

## 三、深度参考规范（按需查阅）

- **Blender 程序化白模与 Greybox-to-Photoreal 流水线**：`references/blender-previz-and-greybox-to-video.md`
- **电影戏剧调度、资产表/宫格法、4 栏时间轴语法、跨模型适配与离线诊断**：`references/cinematic-grammar-and-multi-model-prompts.md`
