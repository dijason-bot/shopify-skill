# 品牌专属知识库（brands/）

本目录按品牌 `slug` 隔离各独立站的专属业务上下文、产品矩阵、私有数据接口契约与品牌级运营技能。

## 新增一个品牌的标准结构

```text
brands/<brand-slug>/
├── BRAND.md                     # 品牌定位、品类特征、客单区间、定价/促销结构与核心关注点
├── skills/                      # 该品牌专属的组合技能（调用根目录通用 skills/）
│   └── <brand>-operations/
│       ├── SKILL.md
│       └── references/
└── ops-templates/               # 该品牌动态状态文件模板（大促排期、每日交接台账）
```

## 已接入品牌

| 品牌 | 目录 | 品类与市场 | 核心入口 |
|---|---|---|---|
| **Freshine** | `brands/freshine/` | 美国高客单定制窗帘与窗饰（Shopify DTC） | [BRAND.md](freshine/BRAND.md) · [freshine-dtc-operations](freshine/skills/freshine-dtc-operations/SKILL.md) |
