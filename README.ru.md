# Freehand Skills 100

Languages: [English](README.md) | **Русский** | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

В `.agents/skills/` находятся тринадцать коротких навыков проекта. Каждый файл `SKILL.md` содержит не более 100 слов; для навыков подготовлены фиксированные тестовые случаи в каталоге `tests/`.

## Установка навыка

Установите отдельный навык с помощью CLI [`skills`](https://github.com/vercel-labs/skills):

| Навык | Команда | Описание |
| --- | --- | --- |
| `architecture` | `npx skills add evgenyigumnov/skills100 --skill architecture` | Проектировать архитектуру новых систем и анализировать границы модулей, зависимости, связанность и тестируемость. |
| `bugfix` | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Воспроизвести сбой программы по журналам и внести минимальное исправление, подтверждённое проверкой. |
| `git-worktrees` | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Создавать изолированные рабочие деревья и ветки Git для независимой разработки и экспериментов. |
| `grill-me` | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Задавать точные вопросы, чтобы выяснить неизвестные, от которых зависит решение, прежде чем рекомендовать решение. |
| `handoff` | `npx skills add evgenyigumnov/skills100 --skill handoff` | Подготовить передачу задачи с подтверждениями, которую сможет продолжить другой инженер. |
| `merge-conflicts` | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Разрешать конфликты Git, сохраняя замысел обеих веток и проверяя результат. |
| `prototype` | `npx skills add evgenyigumnov/skills100 --skill prototype` | Создать минимальный исполняемый прототип для проверки технической или продуктовой гипотезы. |
| `receiving-code-review` | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Проверить замечания ревью по исходному коду, тестам и подтверждающим данным. |
| `research` | `npx skills add evgenyigumnov/skills100 --skill research` | Проверять результаты исследования по первоисточникам и сохранять выводы со ссылками. |
| `tdd` | `npx skills add evgenyigumnov/skills100 --skill tdd` | Внести изменение поведения, сначала создав падающий публичный тест. |
| `tmux-subagent` | `npx skills add evgenyigumnov/skills100 --skill tmux-subagent` | Запустить интерактивного исполнителя и получить сообщение о завершении в основной сессии tmux. |
| `verification-before-completion` | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Проверить завершённую работу и сообщить результаты на основании зафиксированных данных. |
| `writing-plans` | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Составить план реализации, опираясь на факты из репозитория. |

## Требования

- Python 3 со стандартной библиотекой; устанавливать пакеты Python для этого репозитория не нужно.
- Freehand CLI с работающим провайдером для запусков исполнителя и LLM-судьи.
- tmux для навыка `tmux-subagent` и его теста с изолированной сессией.

В этой рабочей среде проверены Python 3.14.4, Freehand CLI 0.1.5 и tmux 3.6. Версии установленных инструментов можно проверить командами:

```bash
python3 --version
freehand --version
tmux -V
freehand status
```

Запускайте основной Freehand внутри tmux и из корневого каталога репозитория. При запросе доверьте ему эту папку, чтобы он загрузил навыки проекта. Проверьте обнаружение навыков командой `freehand skills`.

## Запуск проверок

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Чтобы запустить сквозные тестовые случаи одного навыка, выполните `python3 scripts/test_skills.py --skill bugfix`, заменив `bugfix` на имя каталога в `.agents/skills/`. Запускатель проверяет обнаружение навыка, запускает `freehand --json -p -`, применяет точные CPU-оракулы и запускает отдельного Freehand-судью для критериев с типом `llm`. Ошибка запуска Freehand или судьи приводит к провалу тестового случая.

Для тестов Python и проверки количества слов не нужны учётные данные провайдера. Сквозные запуски требуют аутентификации Freehand и доверия к папке репозитория. tmux нужен только для тестовых случаев `tmux-subagent`.

## Тестовые данные и отчёты

Для каждого тестового случая есть файлы `prompt.md` и `expected.json`; фикстуры копируются в изолированную временную рабочую папку. Для каждого критерия назначен один судья: `cpu` сравнивает данные с точным оракулом, а `llm` использует только назначенные ему рубрику и собранные подтверждения.

Отчёты сохраняются в `artifacts/test-runs/<UTC timestamp>-<pid>/`. Файл `report.json` содержит общие результаты и результаты по каждому тестовому случаю. В каталоге каждого случая находятся его подтверждения, снимок среды выполнения, вывод исполнителя и судьи, ожидаемые данные и `verdict.json`. Артефакты сохраняются после удаления временной рабочей папки.
