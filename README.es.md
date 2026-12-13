# Freehand Skills 100

Languages: [English](README.md) | [Русский](README.ru.md) | **Español** | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

En `.agents/skills/` hay trece skills breves del proyecto. Cada archivo `SKILL.md` tiene un máximo de 100 palabras y cuenta con casos de prueba fijos en `tests/`.

## Instalar una skill

Instala una skill individual con la CLI [`skills`](https://github.com/vercel-labs/skills):

| Skill | Comando | Descripción |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | Diseña arquitecturas de sistemas y analiza módulos, dependencias, acoplamiento y capacidad de prueba. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Reproduce un fallo de software a partir de los registros y aplica la corrección mínima verificada. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Crea worktrees y ramas Git aislados para desarrollar y experimentar de forma independiente. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Hace preguntas concretas para descubrir las incógnitas que pueden cambiar una decisión antes de recomendar una solución. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | Prepara un traspaso basado en pruebas que otro ingeniero puede continuar. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Resuelve conflictos Git preservando la intención de ambas ramas y verifica el resultado. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | Crea un prototipo ejecutable mínimo para comprobar una hipótesis técnica o de producto. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Evalúa los comentarios de revisión a partir del código fuente, las pruebas y las pruebas disponibles. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | Verifica la investigación con fuentes primarias y guarda conclusiones enlazadas. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | Guía un cambio de comportamiento empezando por una prueba pública que falla. |
| [`tmux-subagent`](.agents/skills/tmux-subagent/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tmux-subagent` | Delega una tarea acotada a un trabajador aislado. Ejecuta esta skill dentro de una sesión de tmux. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Verifica el trabajo terminado e informa de los resultados a partir de pruebas registradas. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Redacta planes de implementación basados en la evidencia del repositorio. |

## Requisitos

- Python 3 con su biblioteca estándar; este repositorio no requiere instalar paquetes de Python.
- Freehand CLI con un proveedor operativo para ejecutar el agente y el evaluador LLM.
- tmux para la skill `tmux-subagent` y su prueba con una sesión aislada.

En este entorno se verificaron Python 3.14.4, Freehand CLI 0.1.5 y tmux 3.6. Comprueba las herramientas instaladas con:

```bash
python3 --version
freehand --version
tmux -V
freehand status
```

Ejecuta Freehand desde la raíz del repositorio y, cuando te lo solicite, marca la carpeta como confiable para que cargue las skills del proyecto. Confirma que las detecta con `freehand skills`.

## Ejecutar las comprobaciones

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Para ejecutar los casos de extremo a extremo de una skill, usa `python3 scripts/test_skills.py --skill bugfix` y sustituye `bugfix` por un directorio de `.agents/skills/`. El ejecutor comprueba que la skill se detecte, inicia `freehand --json -p -`, aplica oráculos CPU exactos y lanza un evaluador Freehand independiente para los criterios `llm`. Si falla el inicio de Freehand o del evaluador, el caso se considera fallido.

Las pruebas de Python y el comprobador de palabras no necesitan credenciales del proveedor. Las ejecuciones de extremo a extremo requieren autenticación de Freehand y que la carpeta del repositorio sea de confianza. Solo los casos de `tmux-subagent` requieren tmux.

## Datos de prueba e informes

Cada caso incluye `prompt.md` y `expected.json`; las fixtures se copian a un espacio de trabajo temporal aislado. Cada criterio tiene un único evaluador: `cpu` compara las pruebas con un oráculo exacto y `llm` usa únicamente la rúbrica asignada y las pruebas recopiladas.

Los informes se guardan en `artifacts/test-runs/<UTC timestamp>-<pid>/`. `report.json` contiene el resultado general y los resultados de cada caso. El directorio de cada caso incluye sus pruebas, una instantánea del entorno de ejecución, la salida del ejecutor y del evaluador, los datos esperados y `verdict.json`. Los artefactos se conservan después de eliminar el espacio de trabajo temporal.
