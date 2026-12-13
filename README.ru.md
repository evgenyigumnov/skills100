# Навыки агентов для локального GPU — менее 100 слов на навык

Languages: [English](README.md) | **Русский** | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

Восемнадцать компактных переносимых навыков для локальных LLM на GPU. Каждый `SKILL.md` содержит не более 100 слов, чтобы экономить место в контексте и оставлять его для задачи. Навыки подходят для минималистичных агентных оболочек, таких как [Pi](https://github.com/badlogic/pi-mono), [Oh My Pi (OMP)](https://github.com/can1357/oh-my-pi) и [Microsoft FreeHand](https://github.com/microsoft/FreeHand).

## Установка навыка

Установите отдельный навык с помощью CLI [`skills`](https://github.com/vercel-labs/skills):

| Навык | Команда | Описание |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | Проектировать архитектуру новых систем и анализировать границы модулей, зависимости, связанность и тестируемость. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Воспроизвести сбой программы по журналам и внести минимальное исправление, подтверждённое проверкой. |
| [`documentation`](.agents/skills/documentation/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill documentation` | Создавать и обновлять документацию проекта в соответствии с кодом: установку, API, конфигурацию и архитектурные решения. |
| [`domain-modeling`](.agents/skills/domain-modeling/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill domain-modeling` | Моделировать сущности предметной области, связи, состояния, правила, инварианты и пограничные сценарии. |
| [`e2e-testing`](.agents/skills/e2e-testing/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill e2e-testing` | Проверять реальные пользовательские сценарии во взаимодействии работающей системы, её компонентов и интеграций. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Создавать изолированные рабочие деревья и ветки Git для независимой разработки и экспериментов. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Задавать точные вопросы, чтобы выяснить неизвестные, от которых зависит решение, прежде чем рекомендовать решение. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | Подготовить передачу задачи с подтверждениями, которую сможет продолжить другой инженер. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Разрешать конфликты Git, сохраняя замысел обеих веток и проверяя результат. |
| [`performance`](.agents/skills/performance/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill performance` | Измерять базовый уровень, находить узкие места профилировщиком, точечно оптимизировать и сравнивать результаты. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | Создать минимальный исполняемый прототип для проверки технической или продуктовой гипотезы. |
| [`refactoring`](.agents/skills/refactoring/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill refactoring` | Улучшать структуру кода небольшими проверяемыми шагами, сохраняя его поведение. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Проверить замечания ревью по исходному коду, тестам и подтверждающим данным. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | Проверять результаты исследования по первоисточникам и сохранять выводы со ссылками. |
| [`security-review`](.agents/skills/security-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill security-review` | Проверять код на уязвимости, расставлять приоритеты проблем и предлагать конкретные исправления. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | Внести изменение поведения, сначала создав падающий публичный тест. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Проверить завершённую работу и сообщить результаты на основании зафиксированных данных. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Составить план реализации, опираясь на факты из репозитория. |

## Рекомендуемое правило для проекта

Чтобы проверки выполнялись единообразно, добавьте в `AGENTS.md` репозитория правило, например:

```md
- Always use `verification-before-completion` before completing changes.
```

## Требования

- Python 3 со стандартной библиотекой; для проверок репозитория не нужны Python-пакеты.
- CLI Microsoft FreeHand (`freehand`) с настроенным провайдером нужен только для сквозных проверок.

Навыки переносимы и устанавливаются в совместимые harness’ы. Текущий сквозной тестер репозитория использует Microsoft FreeHand для проверки обнаружения навыков, выполнения задач и оценки критериев LLM.

Запускайте проверки из корня репозитория и при запросе доверьте эту папку FreeHand. Обнаружение навыков можно проверить командой `freehand skills`.

## Запуск проверок

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Сквозные тесты одного навыка запускаются командой `python3 scripts/test_skills.py --skill bugfix`; замените `bugfix` на имя каталога в `.agents/skills/`. Тестер запускает `freehand --json -p -`, применяет точные CPU-оракулы и запускает отдельного судью Microsoft FreeHand для критериев `llm`. Этот harness нужен для проверок репозитория, но не для использования самих навыков.

Для Python-тестов и проверки количества слов не нужны учётные данные провайдера. Сквозные проверки требуют настроенного провайдера FreeHand и доверия к папке репозитория.

## Тестовые данные и отчёты

Для каждого тестового случая есть файлы `prompt.md` и `expected.json`; фикстуры копируются в изолированную временную рабочую папку. Для каждого критерия назначен один судья: `cpu` сравнивает данные с точным оракулом, а `llm` использует только назначенные ему рубрику и собранные подтверждения.

Отчёты сохраняются в `artifacts/test-runs/<UTC timestamp>-<pid>/`. Файл `report.json` содержит общие результаты и результаты по каждому тестовому случаю. В каталоге каждого случая находятся его подтверждения, снимок среды выполнения, вывод исполнителя и судьи, ожидаемые данные и `verdict.json`. Артефакты сохраняются после удаления временной рабочей папки.
