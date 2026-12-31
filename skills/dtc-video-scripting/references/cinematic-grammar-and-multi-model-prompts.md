# 电影调度、资产表分镜、结构化时间轴与跨模型提示词规范

> 本参考文件归属通用层 `dtc-video-scripting`（v1.2），系统吸收行业开源导演框架（Seedance 2.5 时间轴导演、电影戏剧调度与剪辑法则、结构化 `@` 角色绑定、资产表与多宫格分镜流程），**零品牌私有信息，跨品类 DTC 独立站通用**。

---

## 一、电影戏剧调度与剪辑动机（拒绝无脑运镜）

1. **有动机的摄影机（Motivated Camera）**：
   - 禁止为了“动起来”而随意推拉环绕；每一次运镜必须服务于物理因果或视觉引导：
     - **微推（`slow steady push-in`, 2%–8%）**：配合空间展开、光线蔓延或情绪聚焦；
     - **横移（`subtle horizontal truck`, ≤4%）**：扫过长条形结构、材质肌理或平行对比；
     - **锁机（`static lock`）**：当画面重点是“前景静止无人触碰 vs 后景产品自行运转”的强烈因果对比，或需首尾同机位像素级复盘时，坚决锁机。
2. **剪辑切点优先级（借鉴 Walter Murch 剪辑法则）**：
   - **动作连贯与视线轴线 > 节奏 > 景别变化**：在物理动作自然进行中“热切”（如前镜拉开 10% 顺动作切入后镜继续滑行），保持人物朝向与主光源方向严格统一（零越轴）。
3. **强制焦段锁定（Focal Length Enforcement）**：
   - 每个镜头必须显式声明等效焦距（如 `24mm` 广角环境、`35mm` 自然纵深中远景、`50mm` 人物中景、`65–70mm` 产品/微表情近景），防止生成模型在单条镜头内随机拉焦畸变。

---

## 二、制片前置：3 类资产清单（Asset List）与多宫格分镜板

在写最终视频提示词前，必须先产出 **Asset List** 并用图片模型锁定关键参考图，防止跨镜头漂移：

| 资产类别 | 必须锁定的内容 | `@` 绑定与用途声明 |
|---|---|---|
| **1. 人物资产（Persona Sheet）** | 年龄感、发型、稳定服装色系、无夸饰自然体态（多镜头主角建议备正/侧视角） | `@Image1`: `Reference @Image1 for character identity and wardrobe only` |
| **2. 空间资产（Scene Keys）** | 固定房间墙面/地板/窗框拓扑、家具相对位置、锁定主光源方向与色温 | `@Image2`: `Reference @Image2 for room architecture and lighting direction` |
| **3. 产品与道具资产（Prop & Product）** | 核心产品真实轮廓/材质微距、交互道具（遥控器、开关、容器等）实物造型 | `@Image3`: `Reference @Image3 for exact product geometry and material grain` |
| **4. 预演控制轨（Storyboard Grid / 白模）** | 4 宫格/9 宫格静态分镜板（叙事片）或 Blender 灰白模 MP4（精密结构片） | `@Video1`: `Reference @Video1 strictly for camera framing, motion timing, and shadow progression` |

---

## 三、4 栏结构化提示词与整秒时间轴语法（替代散文长段）

所有视频提示词必须按以下 **4 栏模块化结构** 编写（杜绝把环境、服装、运镜、负向约束混成一团）：

```text
[1. Global Style & Reference Mapping]
Format: 4:3 (or 16:9 / 9:16), 24fps, <render_look_in_concrete_material_terms>.
Assets: @Image1 = <role>, @Image2 = <role>, @Video1 = <role>.
Global Exclusions: no text, no subtitles, no watermarks, no UI icons, no BGM/logos.

[2. Scene Logline]
One sentence stating who/what acts, where it happens, and the emotional shift.

[3. Persistent Anchors (Subjects / Product / Environment)]
- Product: <exact geometry, finish, mounting relation, rigid vs moving parts>
- Subject: <concise stable identity & wardrobe traits>
- Environment & Light: <fixed architecture, light angle, color temperature, locked exposure>

[4. Timed Action Beats — 1 Event per Beat]
Formula per beat: [Start–End s] SHOT [N]: [4D Camera Movement], [Focal Length] / [Single Physical Action] / [Continuity Anchor & Audio/Rhythm Cue]
- [0–2s] SHOT 1: ...
- [2–7s] SHOT 2: ...
- [7–10s] SHOT 3: ...

[Constraints]
avoid jitter, avoid temporal flicker, avoid identity drift, preserve exact fabric texture and product geometry.
```

- **节拍时长准则**：
  - `10–15s` 电商短片：拆 `3–4` 个整秒节拍，前 `2s` 必亮产品与触发动作，中段留 `4–6s` 连续物理演示，末 `1.5–2s` 留静态/呼吸收束；
  - `30–180s` 教程/品牌长片：按每 **`5–10s` 一个节拍**分段，跨段用 `Continue from @Video[N]` 接力并完整重复 Persistent Anchors。

---

## 四、跨模型提示词适配速查（一套分镜，多引擎输出）

同一套分镜脚本导出给不同生成模型时，仅需按此表做轻量语法转译：

| 目标引擎 | 提示词侧重点与特有语法 | 避坑红线 |
|---|---|---|
| **Seedance 2.0 / 2.5** | 强依赖显式 `@Image/@Video` 角色绑定（2.0 上限 12 文件：`≤9` 图/`≤3` 视/`≤3` 音；2.5 支持更多多模态资产与长时序）；偏好整秒时间戳 `[0–3s]` + 明确等效焦距 + 3D 白模运动引导 | 严禁写模糊艺术词（“电影感/4K”）或遗漏 `@` 标签用途声明；保持原文大小写不翻译 |
| **Kling（3.0 / 4.0 / Elements）** | 擅长物理接触力与主体一致性；把人物/产品封装为可复用 **Elements**；用清晰动作动词描写接触、阻尼与重力惯性 | 单段不宜塞入过多切镜，优先单镜头物理连贯后剪辑拼接 |
| **Google Veo（3.1）** | 偏好自然流畅的电影摄影段落描述，对**光学镜头语言、自然光衰减、景深与声音氛围**响应极佳 | 避免堆砌生硬标签词，把 4 栏中的材质与光影转译为连贯自然英文摄影指导句 |

---

## 五、零成本离线 Prompt 诊断清单（消耗积分前必查 5 项）

在把任何脚本/提示词丢进生成工具前，必须先跑完以下 5 项离线诊断（任一项不通过则先改再跑）：

1. **指令冲突检查**：是否同时要求 `static lock` 又写了 `push-in`？是否要求“暗房微光”又写了“bright sunlit room”？
2. **单拍过载检查**：任意 `2–4s` 节拍内是否塞进了超过 1 个主体动作或复合运镜？若是，立刻拆拍或减动作。
3. **焦段与轴线检查**：每个镜头是否标明等效焦距？主光源方向与人物朝向在跨镜时是否 100% 一致？
4. **资产绑定完整性**：每个上传的 `@Image/@Video` 是否都声明了明确职责（仅控构图 / 仅控材质 / 仅控人物）？
5. **负向与防崩检查**：是否用具体物理描述替代了空泛形容词？是否明确排除“生成乱码文字/UI 贴片/手布粘连/倒放”并附带标准防崩尾缀？
