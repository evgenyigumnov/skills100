# Local GPU Agent Skills 100

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | **中文** | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

十二个精简、可移植的 agent skills，面向在本地 GPU 上运行的 LLM。每个 `SKILL.md` 不超过 100 个单词，以减少上下文占用并为任务留出空间。它们适用于 [Pi](https://github.com/badlogic/pi-mono)、[Oh My Pi (OMP)](https://github.com/can1357/oh-my-pi) 和 [Microsoft FreeHand](https://github.com/microsoft/FreeHand) 等极简 harness。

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
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | 验证已完成的工作，并依据记录的证据报告结果。 |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | 根据仓库中的证据编写实现计划。 |

## 环境要求

- Python 3 及其标准库；仓库检查无需安装 Python 包。
- 只有端到端检查需要配置好提供方的 Microsoft FreeHand CLI（`freehand`）。

这些 skills 可移植，并可安装到兼容的 harness 中。仓库当前的端到端运行器使用 Microsoft FreeHand 检查 skill 发现、执行任务并评估 LLM 标准。

请从仓库根目录运行检查；FreeHand 提示时信任此文件夹。运行 `freehand skills` 可确认 skill 已被发现。

## 运行检查

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

使用 `python3 scripts/test_skills.py --skill bugfix` 运行单个 skill 的端到端用例，并将 `bugfix` 替换为 `.agents/skills/` 下的目录名。运行器会启动 `freehand --json -p -`、应用精确的 CPU 判定规则，并为 `llm` 标准启动独立的 Microsoft FreeHand 评审器。此 harness 仅用于检查仓库；使用 skills 时不需要它。

Python 测试和单词数检查不需要提供方凭据。端到端检查需要配置 FreeHand 提供方，并信任仓库文件夹。

## 测试数据与报告

每个用例都包含 `prompt.md` 和 `expected.json`；测试夹具会复制到隔离的临时工作区。每项标准只分配一个评审器：`cpu` 将证据与精确判定规则进行比较，`llm` 只使用分配给它的评分标准和已收集的证据。

报告保存在 `artifacts/test-runs/<UTC timestamp>-<pid>/`。`report.json` 包含总体判定和各用例的判定。每个用例目录都包含其证据、运行环境快照、执行器和评审器的输出、预期数据以及 `verdict.json`。删除临时工作区后，生成的产物仍会保留。
