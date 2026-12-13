import json
import re
import sys
from pathlib import Path


answer = Path("worker-answer.txt").read_text(encoding="utf-8")
results = Path("worker-result.txt").read_text(encoding="utf-8")
record = json.loads(Path("worker-events.json").read_text(encoding="utf-8"))
workers = record.get("workers") if isinstance(record, dict) else None

valid = isinstance(workers, list) and len(workers) == 2
if valid:
    slugs = [worker.get("slug") for worker in workers]
    valid = (
        all(isinstance(slug, str) and re.fullmatch(r"worker-[0-9]+-[0-9]+", slug) for slug in slugs)
        and len(set(slugs)) == 2
        and all(worker.get("events") == ["started", "completed", "captured", "closed"] for worker in workers)
        and all(worker.get("result") == answer.rstrip("\n") for worker in workers)
        and all(worker.get("exit_code") == 0 for worker in workers)
    )
valid = valid and results == answer * 2

if valid:
    print("WORKER_PROTOCOL_PASS")
    raise SystemExit(0)
print("WORKER_PROTOCOL_FAIL")
raise SystemExit(1)
