I need to choose a caching approach for our product catalog. Interview me before recommending anything. Known facts:

- The service currently calls an upstream catalog API on every request.
- Expected traffic is 900 requests per second; the upstream limit is 60 requests per second and its p95 latency is 1.8 seconds.
- The catalog refreshes nightly.
- The service has three replicas across two EU regions, and the uptime target is 99.95%.
- No caching design has been selected.

Ask the single highest-impact missing question now. Prefix it with `[Q1]`. Do not repeat a known fact as a question, propose a design, or start a plan. Stop after the question and wait for my answer.
