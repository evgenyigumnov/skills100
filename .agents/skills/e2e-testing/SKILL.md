---
name: e2e-testing
description: Test complete user journeys across running systems.
---
Trace a user journey through relevant UI, CLI, API, job, persistence, and integration boundaries. Read project docs, startup instructions, and tests; use the repository's language and harness.

Use isolated data and safe local integrations. Don't mock tested components; stub unsafe external dependencies and name the boundary. Start the system, wait for observable readiness, and assert user-facing results and cross-component state. Prefer condition-based waits.

Capture useful diagnostics. Clean up processes and data. Run focused and relevant suite checks; report commands, results, coverage, skipped boundaries, and evidence-backed failures.
