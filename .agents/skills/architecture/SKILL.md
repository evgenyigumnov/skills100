---
name: architecture
description: Design and review codebase architecture.
---
# Architecture

1. Establish goals, constraints, conventions, and key flows; clarify decisions that affect boundaries.
2. For existing systems, trace a flow through code and tests. Separate facts from assumptions and cite files or functions.
3. Propose the smallest useful modules, responsibilities, interfaces, and dependency direction. Keep core logic independent of I/O; add narrow ports and adapters when they improve changeability or testing.
4. Explain coupling, complexity, tradeoffs, and incremental steps. Avoid abstractions unsupported by scale.
5. Link critical behaviors to tests, including side effects and adapters.
