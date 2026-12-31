# 程序化 3D 白模预演（Code-as-Previz）与白模转实景（Greybox-to-Photoreal）规范

> 本参考文件归属通用层 `dtc-video-scripting`（v1.1），吸收开源多 Agent Blender Python（`bpy`）拍片方法论（如 `backyard-pov` 模块化架构）与 3D 灰白模转多模态成片实践，**零品牌私有信息，跨品类 DTC 独立站通用**。

---

## 一、什么时候必须走「Blender 白模 → AI 实景」混合流水线

| 场景特征 | 纯文生/图生视频风险 | Code-as-Previz + Greybox-to-Photoreal 优势 |
|---|---|---|
| 长条形/精密机械结构（轨道、支架、滑轨、门窗框） | 极易弯曲、断裂、两端飘移 | 3D 刚体坐标 100% 锁定，零几何漂移 |
| 精确起止比例与同机位前后对比（如 `0%→70%` 采光对比） | 镜头焦距与房间布局必跑偏 | 复用同一虚拟相机节点，首尾 100% 像素级对齐 |
| 多场景共用同一房间母资产（如清晨 vs 入夜） | 重复抽卡房间长得完全不像 | 同一份 `bpy` 建筑脚本只切换太阳光/室内灯预设 |
| 需提前向团队/老板验收构图与节奏（零 API 抽卡费） | 反复付费抽卡成本高、修改不可控 | 本地免费开源 Blender 秒级改参数重渲，先定版再出实景 |

---

## 二、模块化 `bpy` 脚本工程拆解（5 模块原则）

编写或委派生成 Blender Python 脚本时，**严禁把整条片写成一个无法维护的巨型单脚本**，强制拆为 5 个解耦模块：

1. **`01_room_shell.py`（空间几何壳）**：墙体、地面、天花、窗洞与深色窗框立挺（立挺避开产品核心中缝）；坐标原点与真实米制尺度（Metric `1.0`）锁死。
2. **`02_product_mechanism.py`（产品主机构）**：按真实产品图与物理尺寸建出刚体结构（截面、圆角、电机/核心组件体量），并暴露参数化接口（如 `opening_ratio: 0.0 -> 0.7`）。
3. **`03_secondary_physics.py`（次级柔性物理）**：用确定性数学函数或受控驱动器模拟布料、叶片、液体或门体微动（**优先参数化数学驱动而非失控的随机布料解算**，保证 240 帧内绝对可复现）：
   - 主体启停：`Cubic Ease-In-Out`（缓启 `12–14 帧` → 恒定匀速 → 缓停 `14–16 帧`）；
   - 柔性件跟随：逐段相位延迟（`2–4 帧/段`）+ 底部滞后（`3–5 帧`）+ 停稳后阻尼余摆（`6–8 帧`）。
4. **`04_lighting_and_clay_materials.py`（5 级灰度材质与时段光预设）**：锁定曝光与白平衡，不靠全局曝光跳变造假光影。
5. **`05_cameras_and_qa_render.py`（机位表、EDL 剪辑点与自动验收）**：集中管理机位焦段、微推幅度（`≤ 2%–4%`）、输出 `960×720` 白模序列/MP4，并自动生成 **5 帧验收拼图 + WebP 封面候选帧**。

---

## 三、白模 5 级灰度与粗糙度分层标准（通用 Clay Shading 准则）

> 防止浅色产品在三维灰白预演中与天花、墙面糊成一片，确保缩到手机卡片尺寸仍一眼识别产品轮廓。

| 层级 | 场景对象 | 相对明度参考 | 粗糙度（0–1） | 视觉职能 |
|---|---|---|---|---|
| **L1 焦点硬件** | 核心产品刚体/五金/主机构 | **`92%–95%`** | `0.25–0.30` | 半哑高光 + `1–2 px` 接触阴影（AO）+ 结构暗槽，绝对视觉第一层 |
| **L2 建筑衬底** | 天花板、背景墙面 | `75%–80%` | `0.85` | 纯哑光，比 L1 低 1.5 档明度，托出产品边缘 |
| **L3 核心材质** | 产品柔性主体（织物/表面肌理） | 迎光 `60%–65%` / 凹槽 `38%–45%` | `0.90–0.95` | 借侧光与自阴影呈现立体折痕与厚度 |
| **L4 空间配角** | 家具、道具、人物简模 | `50%–58%` | `0.80` | 低反光中性灰，靠轮廓与侧光区分动作，不抢焦点 |
| **L5 高反差框** | 建筑框架/深色边框/衬底 | `22%–28%` | `0.45–0.65` | 制造高反差景深框，防止画面“灰蒙蒙” |

---

## 四、零成本自动化验收流程（渲染全片前必跑 3 步）

1. **第 1 步 · 5 帧静态构图联审（耗时 < 30 秒）**：
   - 仅渲染 5 个关键帧（例如：首镜产品近景帧、触发瞬间帧、运动中点封面候选帧、动作收尾帧、同机位前后对比帧），拼图并叠加 `1:1` 安全区线框与字幕安全区框。
   - **光学硬核验**：实测前景关键道具（如时钟数字、遥控器、手部间隙）在目标分辨率下的实际像素尺寸，达标才进下一步。
2. **第 2 步 · 缩略图压力测试**：
   - 将 5 帧拼图缩小至 **`480×360` 与 `320×240`** 模拟手机端集合页卡片：确认产品轮廓、动作因果与光影推进依然一眼可辨。
3. **第 3 步 · 导出双轨白模 + 喂给多模态视频模型**：
   - 导出 **Track B 纯无字 Clean Plate 白模 MP4**（给 Seedance 2.0/2.5 或 Kling 作为 `@Video1` 运动/几何参考轨，配合真实产品实拍图 `@Image1` 生成实景成片）；
   - 导出 **Track A 极简微字幕预演版**（供业务方与剪辑终审节奏），同步输出指定黄金中段帧的 **静态 WebP 封面（`≤ 60 KB`）**。

---

## 五、Greybox-to-Photoreal 多模态提示词转换模板

将白模视频喂给 Seedance 2.0/2.5 或同类多模态视频模型转实景时，按以下结构编写提示词：

```text
[Aspect Ratio, 24fps, Photorealistic Interior Commercial]
Reference @Video1 strictly for camera framing, motion timing, physical product travel speed, and shadow progression.
Reference @Image1 strictly for authentic product material grain, color tone, and hardware finish.
Transform the grayscale clay scene in @Video1 into a real lived-in modern interior: <brand_style_lock_line>.
Preserve exact spatial layout, object positions, lighting direction, and soft-start/soft-stop product mechanics from @Video1.
No extra objects, no added text, no logos, no sudden exposure jumps.
avoid jitter, avoid temporal flicker, avoid identity drift, preserve exact fabric texture and product geometry.
```
