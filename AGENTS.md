# AGENTS.md — MagicAGI-DailyInterview

本仓库由 Hermes 例行任务「每日面试题·面经速答」（default profile，每天 07:20 Asia/Shanghai）自动维护，每期一个文件并自动 git commit。

## 目录结构（按方向归档）

| `(N-1) mod 4` | 方向名 | 目录 |
| --- | --- | --- |
| 0 | AI Agent | `ai-agent/` |
| 1 | 具身智能 | `embodied-ai/` |
| 2 | 大模型 | `llm/` |
| 3 | 模型部署推理 | `ai-infra/` |

## 每个新一期必须遵守

1. 先跑 `TZ=Asia/Shanghai date +%Y-%m-%d` 取北京时间日期 `DATE`，不凭记忆。
2. 期号 `N` = 四个方向目录下 `.md` 文件总数 + 1。
3. 方向按 `(N-1) mod 4` 取上表 -> 落盘到对应目录。
4. 文件路径：`<dir>/<DATE>.md`（同名已存在则用 `<DATE>-2.md`，不覆盖旧期）。
5. 文件 = YAML frontmatter + 空行 + 展示正文。frontmatter 示例：

   ```yaml
   ---
   date: 2026-12-24
   issue: 1
   direction: "AI Agent"
   tags: [Agent 概念, 规划模式, 上下文工程, 企业架构]
   ---
   ```

   `tags` 写 3–4 个短主题标签（中文短语，逗号分隔），供 README 目录展示与主题检索。

6. 正文结构固定：
   - `🎯 **每日面试题 · 第 N 天**`
   - `🧭 **今日方向**｜<方向名> · 基础 → 机制 → 工程取舍 → 系统设计`
   - 3–5 题：`**序号.〔层次〕题目**` / `▸ 速答｜…` / `▸ 考点｜…`
   - 末行固定：`📖 出处：《三年面试五年模拟》|  AIGCmagic社区 | 魔方AI空间`（保留中间双空格）

7. 题目与答案须取自 `Interview-for-Algorithm-Engineer` 仓库中真实存在的内容，不编造；不重复历史期次。
8. 写完运行 `python3 scripts/build_index.py` 刷新 README 目录，然后
   `git add -A && git commit -m "每日面试题 第 N 天｜DATE"`；
   仅当 `git ls-remote origin` 成功时才 `git push origin main`，失败静默跳过。

## 手工修改

人工可以直接编辑历史期次、README、脚本，之后照常 `git commit`。不要删除 frontmatter 字段 `date`、`issue`、`direction`、`tags`。
