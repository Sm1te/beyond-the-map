# Beyond the Map

**找出未知，保留判断，用证据完成项目。**

[![CI](https://github.com/Sm1te/beyond-the-map/actions/workflows/ci.yml/badge.svg)](https://github.com/Sm1te/beyond-the-map/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Sm1te/beyond-the-map)](https://github.com/Sm1te/beyond-the-map/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Beyond the Map 是一套面向复杂项目的 Agent Skill。它帮助用户和 Agent 从模糊想法出发，依次完成未知项发现、方案探索、关键决策、计划、执行、验证、交接和复盘，同时把真正重要的判断权留给用户。

[English](README.md)

## 为什么需要它

Prompt、计划和规格只是地图。真正的工作发生在现实环境里：代码、用户、约束、历史、数据、运维和失败路径。地图与现实之间的差距，就是容易导致返工和“看似正确、实际跑偏”的未知项。

Beyond the Map 会在整个项目过程中持续维护这段差距：

```text
查清问题 → 形成方案 → 制定计划 → 开始执行 → 验证结果 → 整理交接 → 确认理解 → 项目复盘
    ↑          ↑          ↑           │
    └──────────┴──────────┴───────────┘
                  新证据推翻旧判断时及时回退
```

## 核心特点

- **先找未知，再给答案**：分开当前判断和实际证据，优先解决会改变项目方向的问题。
- **判断权留给用户**：区分可逆的局部选择和必须由用户决定的关键事项。
- **按复杂度控制流程**：轻量、标准、深度三种模式，不让简单任务背负完整流程。
- **用证据判断完成**：把每条验收标准对应到真实验证、限制和回滚准备。
- **形成可接手的理解**：维护可恢复的项目记录，并在必要时生成接手说明和理解确认。

## 快速安装

使用开放的 Agent Skills CLI 全局安装：

```bash
npx skills add Sm1te/beyond-the-map -g
```

去掉 `-g` 时只安装到当前项目。安装器会自动识别 Codex、Claude Code 等兼容宿主。

然后显式调用：

```text
使用 beyond-the-map。我有一个还比较模糊的项目想法，先帮我找出未知项，不要开始实现。
```

## 适用场景

适合跨多个阶段、包含关键决策，或存在较多未知项的项目。事实查询、单一阶段任务、简单修改，以及验收标准已经清楚的小范围修复，应直接使用更聚焦的 Skill。

## 两类运行模式

### 复杂度

- **轻量（Light）**：范围明确、容易回退、验收清楚。
- **标准（Standard）**：存在多个决策、依赖或重要未知项。
- **深度（Deep）**：未知密度高、周期长、影响面大、选择难以回退或成功标准模糊。

### 协作方式

- **关键节点确认（Guided）**：方案和计划需要用户确认。
- **授权推进（Delegated）**：Agent 可以在已授权范围内执行已记录的推荐方案。
- **只给建议（Advisory）**：只分析和规划，不修改系统。

授权推进不会自动获得 push、merge、发布、部署、发消息、购买、删除数据或修改权限的资格。这些外部操作仍需要用户明确授权。

## 项目记录

初始化中文或英文记录：

```bash
python3 scripts/init_project_notes.py --mode standard --lang zh-CN --output project-notes
python3 scripts/init_project_notes.py --mode standard --lang en --output project-notes
```

标准模式会维护：

```text
project-notes/
├── project-state.md
├── unknowns.md
├── design.md
├── plan.md
├── implementation-notes.md
└── final-explainer.md
```

深度模式还会增加 `quiz.md` 和 `retrospective.md`。默认保留现有文件；`--resume` 只补缺失文件；`--force` 覆盖前自动备份；`--dry-run` 只预览，不写文件。

## 语言与兼容性

- 英文模板：`assets/en/`
- 简体中文模板：`assets/zh-CN/`
- 文件名、稳定 ID、模式和阶段 token 保持不变。

Skill 会跟随用户语言。中文输出使用“项目推进图、目标状态、待厘清问题、当前可推进项、认领情况”等自然表达。

Beyond the Map 遵循标准 `SKILL.md` 目录结构，面向 Codex、Claude Code 等兼容 Agent Skills 的宿主。初始化脚本只依赖 Python 3.11+ 标准库。CI 验证 Linux Python 3.11–3.13，维护者工作流同时在 macOS 验证；当前不宣称已完成 Windows 验证。

Skill 不包含遥测、托管服务或运行时网络依赖。

## 校验

```bash
python3 scripts/validate_package.py
python3 scripts/test_init_project_notes.py
```

测试本地仓库能否被安装器识别：

```bash
npx skills add . --list
```

`evals/trigger_queries.json` 检查触发边界，`evals/evals.json` 检查查清问题、方案、计划、执行、验证、安全、语言和简单任务克制。

## 来源与许可证

项目最初受到 Thariq Shihipar 的 [A Field Guide to Fable: Finding Your Unknowns](https://x.com/trq212/status/2073100352921215386) 启发，并吸收了 [Matt Pocock Skills](https://github.com/mattpocock/skills) 和 [Superpowers](https://github.com/obra/superpowers) 中的开源方法。具体借鉴边界见 [CREDITS.md](CREDITS.md) 和 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

Beyond the Map 采用 [MIT License](LICENSE)。
