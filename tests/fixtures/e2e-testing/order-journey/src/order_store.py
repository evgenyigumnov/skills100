import json
from pathlib import Path


def append_order(order, filename):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    orders = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    orders.append(order)
    path.write_text(json.dumps(orders), encoding="utf-8")
