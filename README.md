# 一人双电

双电池套餐的产品文档和双电用户操作演示。单电池套餐不在这里改。

## 演示 / 快速开始

```bash
cd 一人双电/prototype
python3 -m http.server 8781
```

| | 地址 |
|---|---|
| **本地** | 骑手 http://127.0.0.1:8781/index.html · 管理后台 http://127.0.0.1:8781/admin.html |
| **在线** | 骑手 https://lihuoxiu555.github.io/zhige-dual-battery/prototype/index.html · 管理后台 https://lihuoxiu555.github.io/zhige-dual-battery/prototype/admin.html |
| **项目** | https://github.com/lihuoxiu555/zhige-dual-battery |

## 交付物

| 路径 | 说明 |
|---|---|
| `docs/PRD.md` | 产品需求 |
| `acceptance-criteria.md` | 验收标准 |
| `prototype/index.html` | 双电用户操作演示 |
| `prototype/admin.html` | 换电管理后台相关页面演示 |
| `docs/开发设定.md` | 字段、本趟结束、退电记录、异常范围 |
| `decisions/decision-005.md` | 决策卡片 |
| `decisions/decision-006.md` | 连着换两块记两张换电订单 |
| `decisions/decision-007.md` | 协议升级、本趟结束、退电记录、异常范围 |
