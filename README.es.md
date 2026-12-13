# Skills de agente para GPU local — menos de 100 palabras por skill

Languages: [English](README.md) | [Русский](README.ru.md) | **Español** | [中文](README.zh.md) | [हिन्दी](README.hi.md) | [Français](README.fr.md) | [العربية](README.ar.md)

Dieciocho skills de agente compactas y portables para ejecutar LLM locales en tu GPU. Cada `SKILL.md` tiene menos de 100 palabras para reducir el contexto usado y reservarlo para la tarea. Están diseñadas para harnesses minimalistas como [Pi](https://github.com/badlogic/pi-mono), [Oh My Pi (OMP)](https://github.com/can1357/oh-my-pi) y [Microsoft FreeHand](https://github.com/microsoft/FreeHand).

## Instalar una skill

Instala una skill individual con la CLI [`skills`](https://github.com/vercel-labs/skills):

| Skill | Comando | Descripción |
| --- | --- | --- |
| [`architecture`](.agents/skills/architecture/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill architecture` | Diseña arquitecturas de sistemas y analiza módulos, dependencias, acoplamiento y capacidad de prueba. |
| [`bugfix`](.agents/skills/bugfix/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill bugfix` | Reproduce un fallo de software a partir de los registros y aplica la corrección mínima verificada. |
| [`documentation`](.agents/skills/documentation/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill documentation` | Crea y mantiene documentación coherente con el código: instalación, API, configuración y decisiones de arquitectura. |
| [`domain-modeling`](.agents/skills/domain-modeling/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill domain-modeling` | Modela entidades, relaciones, estados, reglas, invariantes y casos límite del dominio. |
| [`e2e-testing`](.agents/skills/e2e-testing/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill e2e-testing` | Comprueba recorridos reales de usuario en un sistema activo, sus componentes y sus integraciones. |
| [`git-worktrees`](.agents/skills/git-worktrees/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill git-worktrees` | Crea worktrees y ramas Git aislados para desarrollar y experimentar de forma independiente. |
| [`grill-me`](.agents/skills/grill-me/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill grill-me` | Hace preguntas concretas para descubrir las incógnitas que pueden cambiar una decisión antes de recomendar una solución. |
| [`handoff`](.agents/skills/handoff/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill handoff` | Prepara un traspaso basado en pruebas que otro ingeniero puede continuar. |
| [`merge-conflicts`](.agents/skills/merge-conflicts/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill merge-conflicts` | Resuelve conflictos Git preservando la intención de ambas ramas y verifica el resultado. |
| [`performance`](.agents/skills/performance/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill performance` | Mide una línea base, perfila los cuellos de botella, optimiza de forma dirigida y compara resultados. |
| [`prototype`](.agents/skills/prototype/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill prototype` | Crea un prototipo ejecutable mínimo para comprobar una hipótesis técnica o de producto. |
| [`refactoring`](.agents/skills/refactoring/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill refactoring` | Mejora la estructura del código en pasos pequeños y verificados, preservando su comportamiento. |
| [`receiving-code-review`](.agents/skills/receiving-code-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill receiving-code-review` | Evalúa los comentarios de revisión a partir del código fuente, las pruebas y las pruebas disponibles. |
| [`research`](.agents/skills/research/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill research` | Verifica la investigación con fuentes primarias y guarda conclusiones enlazadas. |
| [`security-review`](.agents/skills/security-review/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill security-review` | Revisa el código en busca de fallos de seguridad, prioriza los hallazgos y recomienda correcciones concretas. |
| [`tdd`](.agents/skills/tdd/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill tdd` | Guía un cambio de comportamiento empezando por una prueba pública que falla. |
| [`verification-before-completion`](.agents/skills/verification-before-completion/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill verification-before-completion` | Verifica el trabajo terminado e informa de los resultados a partir de pruebas registradas. |
| [`writing-plans`](.agents/skills/writing-plans/SKILL.md) | `npx skills add evgenyigumnov/skills100 --skill writing-plans` | Redacta planes de implementación basados en la evidencia del repositorio. |

## Regla de proyecto recomendada

Para que la verificación sea coherente, añade una regla como esta al `AGENTS.md` del repositorio:

```md
- Always use `verification-before-completion` before completing changes.
```

## Requisitos

- Python 3 con su biblioteca estándar; las comprobaciones del repositorio no necesitan paquetes de Python.
- La CLI de Microsoft FreeHand (`freehand`) con un proveedor configurado solo se necesita para las pruebas de extremo a extremo.

Las skills son portables y se pueden instalar en harnesses compatibles. El ejecutor de pruebas actual usa Microsoft FreeHand para comprobar la detección de skills, ejecutar cada tarea y evaluar los criterios LLM.

Ejecuta las comprobaciones desde la raíz del repositorio y marca la carpeta como confiable en FreeHand cuando te lo solicite. Confirma la detección con `freehand skills`.

## Ejecutar las comprobaciones

```bash
python3 scripts/check_skill_words.py
python3 -m unittest discover -s tests -v
python3 scripts/test_skills.py --all
```

Ejecuta los casos de extremo a extremo de una skill con `python3 scripts/test_skills.py --skill bugfix`, sustituyendo `bugfix` por un directorio de `.agents/skills/`. El ejecutor inicia `freehand --json -p -`, aplica oráculos CPU exactos y lanza un evaluador independiente de Microsoft FreeHand para los criterios `llm`. Este harness se usa para comprobar el repositorio; no es necesario para utilizar las skills.

Las pruebas de Python y el comprobador de palabras no necesitan credenciales. Las pruebas de extremo a extremo requieren un proveedor configurado en FreeHand y que la carpeta del repositorio sea de confianza.

## Datos de prueba e informes

Cada caso incluye `prompt.md` y `expected.json`; las fixtures se copian a un espacio de trabajo temporal aislado. Cada criterio tiene un único evaluador: `cpu` compara las pruebas con un oráculo exacto y `llm` usa únicamente la rúbrica asignada y las pruebas recopiladas.

Los informes se guardan en `artifacts/test-runs/<UTC timestamp>-<pid>/`. `report.json` contiene el resultado general y los resultados de cada caso. El directorio de cada caso incluye sus pruebas, una instantánea del entorno de ejecución, la salida del ejecutor y del evaluador, los datos esperados y `verdict.json`. Los artefactos se conservan después de eliminar el espacio de trabajo temporal.
