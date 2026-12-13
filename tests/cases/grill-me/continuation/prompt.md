Continue the interview about our product-catalog caching decision. Known facts: the upstream API is limited to 60 requests per second and has 1.8-second p95 latency; traffic is 900 requests per second; the catalog refreshes nightly; three replicas run across two EU regions; uptime target is 99.95%.

Previous exchange:

- [Q1] What is the maximum acceptable age for cached catalog data?
- User: The catalog may be at most 15 minutes old. Do not serve data older than that.

Ask the next single high-impact question that would distinguish important solution branches. Prefix it with `[Q2]`. Do not re-ask the answered freshness question or known facts, recommend a design, or start a plan. Stop after the question and wait for my answer.
