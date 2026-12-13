import json
from pathlib import Path


def publish_order_created(order, filename):
    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    event = {"type": "order_created", "order_id": order["id"]}
    with path.open("a", encoding="utf-8") as output:
        output.write(json.dumps(event) + "\n")
