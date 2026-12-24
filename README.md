# MagicAGI-DailyInterview

每日一组 AI 岗位面经题：每天聚焦一个热门方向（**AI Agent → 具身智能 → 大模型 → 模型部署推理** 四天一轮），3–5 题按难度递进，每题附「面试速答」和「考点」，适合通勤 5 分钟复习或面试前速刷。

素材来自《三年面试五年模拟》（[AI-mzq/Interview-for-Algorithm-Engineer](https://github.com/AI-mzq/Interview-for-Algorithm-Engineer)）；每天北京时间 **07:20** 由例行任务自动生成一期，按方向归档并自动提交。

## 📚 目录

<!-- INDEX:START -->
共收录 1 期 · 四个方向循环更新：AI Agent → 具身智能 → 大模型 → 模型部署推理。

### 🤖 AI Agent（`ai-agent/`）

- **第 1 天 · 2026-12-24** · Agent 概念、规划模式、上下文工程、企业架构 · [`ai-agent/2026-12-24.md`](ai-agent/2026-12-24.md)
  - Agent、Chatbot、Workflow、Copilot 有什么区别？
  - ReAct、Plan-and-Execute、Reflection、Tree-of-Thought 分别适合什么任务，代价是什么？
  - 上下文窗口快溢出时怎么处理？
  - 如何设计一个企业级 AI Agent 系统？

### 🦾 具身智能（`embodied-ai/`）

_这个方向还没有收录，按轮换很快会到。_

### 🧠 大模型（`llm/`）

_这个方向还没有收录，按轮换很快会到。_

### 🔧 模型部署推理（`ai-infra/`）

_这个方向还没有收录，按轮换很快会到。_
<!-- INDEX:END -->

## 每期长什么样

```markdown
🎯 **每日面试题 · 第 1 天**
🧭 **今日方向**｜AI Agent · 基础 → 机制 → 工程取舍 → 系统设计

**1.〔基础〕<题目>**
▸ 速答｜2–3 句、口语化、可直接背诵的答案
▸ 考点｜1 行，点出面试官在意的关键词

📖 出处：《三年面试五年模拟》|  AIGCmagic社区 | 魔方AI空间
```

## 目录结构

| 路径 | 方向 | 说明 |
| --- | --- | --- |
| `ai-agent/` | AI Agent | 规划、记忆、工具调用、上下文工程、企业级架构… |
| `embodied-ai/` | 具身智能 | 感知、VLA、动作生成、Sim2Real、数据工程… |
| `llm/` | 大模型 | 架构、训练与对齐、MoE、评测、推理机制… |
| `ai-infra/` | 模型部署推理 | KV Cache、批处理、投机解码、量化与调优… |
| `scripts/build_index.py` | — | 自动重建上方目录（每日任务落盘后调用） |

每期一个文件 `YYYY-MM-DD.md`，YAML frontmatter 记录 `date`、`issue`、`direction`、`tags`，正文即当期推送内容。

## 维护

- 新增一期：写入对应方向目录 → 运行 `python3 scripts/build_index.py` → `git commit`。
- 期号 = 四个方向目录下 `.md` 总数 + 1；方向按 `(期号-1) mod 4` 轮换。
- 详细约定见 [`AGENTS.md`](AGENTS.md)。

## 许可

本仓库内容改编自 [Interview-for-Algorithm-Engineer](https://github.com/AI-mzq/Interview-for-Algorithm-Engineer)（GPL-3.0），沿用 [GNU General Public License v3.0](LICENSE) 发布。
