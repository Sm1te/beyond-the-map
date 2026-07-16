# 简体中文表达

面向中文用户时使用自然中文作为主表达。英文只在第一次定义或需要兼容机器值时出现，后续标题和进度更新不重复堆叠英文术语。

## 核心概念

| Internal term | 中文表达 | 含义 |
|---|---|---|
| User map | 当前判断 | 用户目前掌握的事实、假设、偏好、经验和判断框架 |
| Territory evidence | 实际证据 | 代码、数据、工具、实验、用户反馈和真实运行结果所证明的情况 |
| Unknowns and decisions | 待查问题和待定事项 | 当前判断与实际证据之间的缺口、查明方式和决策归属 |
| Destination | 目标状态 | 项目完成后应当能观察到的状态 |
| Decision item | 待明确事项 | 会改变推进路径的明确问题或前置条件 |
| Fog | 待厘清问题 | 已知与项目有关，但暂时还无法准确提问的不确定性 |
| Frontier | 当前可推进项 | 原始含义、必要输入、完成证据和依赖已经足够明确，前置依赖已解除，且尚未被认领的事项；只有名称明确不算可推进 |
| Claim | 认领情况 | 事项当前由谁或哪个会话负责 |
| Project map | 项目推进图 | 跨会话维护的低分辨率状态索引，不存放详细证据 |

## 模式和阶段

- Light → 轻量
- Standard → 标准
- Deep → 深度
- Guided → 关键节点确认
- Delegated → 授权推进
- Advisory → 只给建议
- DISCOVER → 查清问题
- DESIGN → 形成方案
- PLAN → 制定计划
- EXECUTE → 开始执行
- VERIFY → 验证结果
- PRESENT → 整理交接
- INTERNALIZE → 确认理解
- RETRO → 项目复盘

保留 `light|standard|deep`、`guided|delegated|advisory`、阶段 token、文件名和稳定 ID 的英文机器值。中文产物使用 `assets/zh-CN/` 模板。
