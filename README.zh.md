# Freehand Skills 100

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | **中文** | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

项目的十三个简短 skill 位于 `.agents/skills/`。每个 `SKILL.md` 不超过 100 个单词，并在 `tests/` 中配有固定测试用例。

## 安装 skill

使用 [`skills` CLI](https://github.com/vercel-labs/skills) 安装单个 skill：

| Skill | 命令 | 说明 |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | 设计新系统架构，并分析模块边界、依赖、耦合和可测试性。 |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | 根据日志重现软件故障，并完成经过验证的最小修复。 |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | 创建隔离的 Git worktree 和分支，用于独立开发与实验。 |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | 在给出建议之前，通过有针对性的问题找出可能影响决策的未知信息。 |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | 准备一份有证据支持、便于其他工程师接手的交接材料。 |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | 解决 Git 冲突，保留两个分支的意图并验证结果。 |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | 创建最小可运行原型，以验证技术或产品假设。 |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | 根据源代码、测试和证据评估代码审查意见。 |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | 根据一手来源验证研究结论，并保存带链接的发现。 |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | 先编写一个失败的公开测试，再推动行为变更。 |
| [`tmux-subagent`](.agents/skills/tmux-subagent/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tmux-subagent` | 将范围明确的任务委派给隔离的工作进程。请在 tmux 会话中运行此 skill。 |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | 验证已完成的工作，并依据记录的证据报告结果。 |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | 根据仓库中的证据编写实现计划。 |

## 环境要求

- Python 3 及其标准库；本仓库无需安装 Python 包。
- Freehand CLI，并配置可用于运行执行器和 LLM 评审器的有效提供方。
- 运行 `tmux-subagent` skill 及其独立会话测试需要 tmux。

此工作区已验证 Python 3.14.4、Freehand CLI 0.1.5 和 tmux 3.6。使用以下命令检查已安装的工具：

```bash
python3 --version
freehand --version
tmux -V
freehand status
```

请在仓库根目录运行 Freehand；出现提示时信任此文件夹，以便加载项目 skills。运行 `freehand skills` 确认 skill 已被发现。

## 运行检查

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

要运行某个 skill 的端到端用例，请执行 `python3 scripts/test_skills.py --skill bugfix`，并将 `bugfix` 替换为 `.agents/skills/` 下的目录名。运行器会检查 skill 是否被发现，启动 `freehand --json -p -`，应用精确的 CPU 判定规则，并为 `llm` 类标准启动一个独立的 Freehand 评审器。Freehand 或评审器启动失败都会导致该用例失败。

Python 测试和单词数检查不需要提供方凭据。端到端运行需要 Freehand 身份验证，并且仓库文件夹必须受信任。只有 `tmux-subagent` 用例需要 tmux。

## 测试数据与报告

每个用例都包含 `prompt.md` 和 `expected.json`；测试夹具会复制到隔离的临时工作区。每项标准只分配一个评审器：`cpu` 将证据与精确判定规则进行比较，`llm` 只使用分配给它的评分标准和已收集的证据。

报告保存在 `artifacts/test-runs/<UTC timestamp>-<pid>/`。`report.json` 包含总体判定和各用例的判定。每个用例目录都包含其证据、运行环境快照、执行器和评审器的输出、预期数据以及 `verdict.json`。删除临时工作区后，生成的产物仍会保留。
