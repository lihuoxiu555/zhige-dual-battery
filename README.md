# 一人双电

双电池套餐的产品文档和双电用户操作演示。单电池套餐不在这里改。

## 演示 / 快速开始

```bash
cd 一人双电
python3 serve.py
# 文档入口 http://127.0.0.1:8784/
# PRD     http://127.0.0.1:8784/view.html?f=docs/PRD.md
# 骑手演示另开：cd prototype && python3 -m http.server 8781
```

| | 地址 |
|---|---|
| **本地** | 文档 http://127.0.0.1:8784/view.html?f=docs/PRD.md · 骑手 http://127.0.0.1:8781/index.html · 管理后台 http://127.0.0.1:8781/admin.html |
| **在线** | 骑手 https://lihuoxiu555.github.io/zhige-dual-battery/prototype/index.html · 管理后台 https://lihuoxiu555.github.io/zhige-dual-battery/prototype/admin.html |
| **项目** | https://github.com/lihuoxiu555/zhige-dual-battery |

## 交付物

开发从 **`docs/README.md`** 进入。口径 PRD V1.7。

| 路径 | 说明 |
|---|---|
| `docs/README.md` | 文档包入口：怎么读、决策索引 |
| `docs/PRD.md` | 产品需求 V1.7 |
| `docs/开发交付.md` | 模块影响、处理方案、缺口顺序、代码入口 |
| `docs/页面字段.md` | 每页字段、枚举、空态、错误态、权限 |
| `docs/开发设定.md` | 表字段、本趟、退电、异常、用户动作覆盖（已接/未接） |
| `acceptance-criteria.md` | 验收 1–73，可当测试用例 |
| `prototype/index.html` | 骑手对照演示。4 条路径，见决策 016 |
| `prototype/admin.html` | 管理后台相关页面演示 |
| `prototype/guide.html` | 讲解顺序 |
| `骑手端/` | 本地小程序草稿，正式改 `Quhuandian-Mini-Wx` |
| `管理后台/` | 后台差异草稿。`python3 -m http.server 8782` |
| `decisions/decision-005.md`–`016.md` | 已拍板，不要重开 |

流程图在本机 `.archify/workflow-dual-battery-20261217-114500/`。购买与升级：http://127.0.0.1:8783/dual-buy.html 。换电与退还：http://127.0.0.1:8783/dual-swap-return.html 。目录里执行 `python3 -m http.server 8783`。
