# Freehand Skills 100

Languages: [English](README.md) | [Русский](README.ru.md) | [Español](README.es.md) | [中文](README.zh.md) | [हिन्दी](README.hi.md) | **Français** | [العربية](README.ar.md)

Treize skills courtes du projet se trouvent dans `.agents/skills/`. Chaque fichier `SKILL.md` est limité à 100 mots et dispose de cas de test fixes dans `tests/`.

## Installer une skill

Installez une skill individuellement avec la CLI [`skills`](https://github.com/vercel-labs/skills) :

| Skill | Commande | Description |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | Concevoir l’architecture de nouveaux systèmes et analyser modules, dépendances, couplage et testabilité. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Reproduire une défaillance logicielle à partir des journaux et apporter la correction minimale vérifiée. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Créer des worktrees et branches Git isolés pour le développement indépendant et les expérimentations. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Poser des questions ciblées pour découvrir les inconnues qui peuvent influer sur une décision avant de recommander une solution. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | Préparer un transfert étayé par des preuves qu’un autre ingénieur peut poursuivre. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Résoudre les conflits Git en préservant l’intention des deux branches et en vérifiant le résultat. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | Créer un prototype exécutable minimal pour tester une hypothèse technique ou produit. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Évaluer les commentaires de revue à partir du code source, des tests et des éléments disponibles. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | Vérifier les recherches auprès de sources primaires et enregistrer les résultats avec leurs liens. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | Piloter un changement de comportement en commençant par un test public en échec. |
| [`tmux-subagent`](.agents/skills/tmux-subagent/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tmux-subagent` | Déléguer une tâche délimitée à un intervenant isolé. Exécutez cette skill dans une session tmux. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Vérifier le travail terminé et en communiquer les résultats à partir des éléments enregistrés. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Rédiger des plans de mise en œuvre fondés sur les éléments du dépôt. |

## Prérequis

- Python 3 et sa bibliothèque standard ; ce dépôt ne nécessite l’installation d’aucun paquet Python.
- Freehand CLI avec un fournisseur fonctionnel pour les exécutions de l’agent et du juge LLM.
- tmux pour la skill `tmux-subagent` et son test en session isolée.

Dans cet espace de travail, Python 3.14.4, Freehand CLI 0.1.5 et tmux 3.6 ont été vérifiés. Vérifiez les outils installés avec :

```bash
python3 --version
freehand --version
tmux -V
freehand status
```

Lancez Freehand depuis la racine du dépôt et, lorsqu’il le demande, faites confiance à ce dossier afin qu’il charge les skills du projet. Vérifiez leur détection avec `freehand skills`.

## Lancer les vérifications

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Pour lancer les cas de bout en bout d’une skill, exécutez `python3 scripts/test_skills.py --skill bugfix` en remplaçant `bugfix` par un répertoire de `.agents/skills/`. Le lanceur vérifie la détection de la skill, démarre `freehand --json -p -`, applique des oracles CPU exacts et lance un juge Freehand distinct pour les critères `llm`. Une erreur au démarrage de Freehand ou du juge fait échouer le cas.

Les tests Python et le vérificateur de mots ne nécessitent pas d’identifiants de fournisseur. Les exécutions de bout en bout nécessitent une authentification Freehand et un dossier de dépôt approuvé. Seuls les cas `tmux-subagent` nécessitent tmux.

## Données de test et rapports

Chaque cas comprend `prompt.md` et `expected.json` ; les fixtures sont copiées dans un espace de travail temporaire isolé. Chaque critère a un seul juge : `cpu` compare les éléments à un oracle exact, tandis que `llm` utilise uniquement le barème qui lui est attribué et les éléments recueillis.

Les rapports sont écrits dans `artifacts/test-runs/<UTC timestamp>-<pid>/`. `report.json` contient le verdict global et ceux de chaque cas. Le répertoire de chaque cas contient ses éléments, un instantané de l’environnement d’exécution, les sorties de l’agent et du juge, les données attendues et `verdict.json`. Les artefacts sont conservés après la suppression de l’espace de travail temporaire.
