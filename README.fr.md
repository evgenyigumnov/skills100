# Skills d’agent pour GPU local — moins de 100 mots par skill

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | **Français** | [العربية](README.ar.md)

Dix-huit skills d’agent compactes et portables pour des LLM exécutés sur votre GPU local. Chaque `SKILL.md` reste sous 100 mots afin de limiter le contexte utilisé et de le réserver à la tâche. Elles sont conçues pour des harness minimalistes comme [Pi](https://github.com/badlogic/pi-mono), [Oh My Pi (OMP)](https://github.com/can1357/oh-my-pi) et [Microsoft FreeHand](https://github.com/microsoft/FreeHand).

## Installer une skill

Installez une skill individuellement avec la CLI [`skills`](https://github.com/vercel-labs/skills) :

| Skill | Commande | Description |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | Concevoir l’architecture de nouveaux systèmes et analyser modules, dépendances, couplage et testabilité. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Reproduire une défaillance logicielle à partir des journaux et apporter la correction minimale vérifiée. |
| [`documentation`](.agents/skills/documentation/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill documentation` | Créer et tenir à jour une documentation conforme au code : installation, API, configuration et décisions d’architecture. |
| [`domain-modeling`](.agents/skills/domain-modeling/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill domain-modeling` | Modéliser les entités, relations, états, règles, invariants et cas limites du domaine. |
| [`e2e-testing`](.agents/skills/e2e-testing/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill e2e-testing` | Vérifier les parcours réels dans un système actif, ses composants et ses intégrations. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Créer des worktrees et branches Git isolés pour le développement indépendant et les expérimentations. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Poser des questions ciblées pour découvrir les inconnues qui peuvent influer sur une décision avant de recommander une solution. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | Préparer un transfert étayé par des preuves qu’un autre ingénieur peut poursuivre. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Résoudre les conflits Git en préservant l’intention des deux branches et en vérifiant le résultat. |
| [`performance`](.agents/skills/performance/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill performance` | Mesurer une référence, profiler les goulets d’étranglement, optimiser de façon ciblée et comparer les résultats. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | Créer un prototype exécutable minimal pour tester une hypothèse technique ou produit. |
| [`refactoring`](.agents/skills/refactoring/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill refactoring` | Améliorer la structure du code par petites étapes vérifiées, sans modifier son comportement. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Évaluer les commentaires de revue à partir du code source, des tests et des éléments disponibles. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | Vérifier les recherches auprès de sources primaires et enregistrer les résultats avec leurs liens. |
| [`security-review`](.agents/skills/security-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill security-review` | Repérer les failles de sécurité, hiérarchiser les constats et proposer des corrections concrètes. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | Piloter un changement de comportement en commençant par un test public en échec. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Vérifier le travail terminé et en communiquer les résultats à partir des éléments enregistrés. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Rédiger des plans de mise en œuvre fondés sur les éléments du dépôt. |

## Règle de projet recommandée

Pour uniformiser les vérifications, ajoutez une règle de ce type au fichier `AGENTS.md` du dépôt :

```md
- Always use `verification-before-completion` before completing changes.
```

## Prérequis

- Python 3 et sa bibliothèque standard ; les vérifications du dépôt ne nécessitent aucun paquet Python.
- La CLI Microsoft FreeHand (`freehand`) avec un fournisseur configuré est requise uniquement pour les tests de bout en bout.

Les skills sont portables et peuvent être installées dans des harness compatibles. Le lanceur de tests actuel utilise Microsoft FreeHand pour vérifier la détection des skills, exécuter chaque tâche et évaluer les critères LLM.

Lancez les vérifications depuis la racine du dépôt et faites confiance à ce dossier dans FreeHand lorsqu’il le demande. Confirmez la détection avec `freehand skills`.

## Lancer les vérifications

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Lancez les cas de bout en bout d’une skill avec `python3 scripts/test_skills.py --skill bugfix`, en remplaçant `bugfix` par un répertoire de `.agents/skills/`. Le lanceur démarre `freehand --json -p -`, applique des oracles CPU exacts et lance un juge Microsoft FreeHand distinct pour les critères `llm`. Ce harness sert aux vérifications du dépôt ; il n’est pas requis pour utiliser les skills.

Les tests Python et le vérificateur de mots ne nécessitent aucun identifiant de fournisseur. Les tests de bout en bout nécessitent un fournisseur FreeHand configuré et un dossier de dépôt approuvé.

## Données de test et rapports

Chaque cas comprend `prompt.md` et `expected.json` ; les fixtures sont copiées dans un espace de travail temporaire isolé. Chaque critère a un seul juge : `cpu` compare les éléments à un oracle exact, tandis que `llm` utilise uniquement le barème qui lui est attribué et les éléments recueillis.

Les rapports sont écrits dans `artifacts/test-runs/<UTC timestamp>-<pid>/`. `report.json` contient le verdict global et ceux de chaque cas. Le répertoire de chaque cas contient ses éléments, un instantané de l’environnement d’exécution, les sorties de l’agent et du juge, les données attendues et `verdict.json`. Les artefacts sont conservés après la suppression de l’espace de travail temporaire.
