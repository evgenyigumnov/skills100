---
name: performance
description: Optimize code using profiling and before/after measurements.
---
# Performance

Measure the reported workload first. Record command, conditions, baseline, and variance.

Profile representative inputs to find the bottleneck. Change one cause at a time; preserve behavior and pass correctness checks.

Repeat the same benchmark under comparable conditions. Compare repeated results with run-to-run noise.

Keep only measurable gains beyond noise; revert neutral or slower changes.

Report bottleneck, focused change, before/after metrics, tests, and limits. Add regression budgets or monitoring for important workloads.
