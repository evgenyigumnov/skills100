from uuid import uuid4


CATALOG = {"sample-item": {"name": "Sample item", "unit_price": 125}}


def create_order(payload):
    item = CATALOG[payload["sku"]]
    quantity = payload["quantity"]
    return {
        "id": uuid4().hex,
        "sku": payload["sku"],
        "name": item["name"],
        "quantity": quantity,
        "unit_price": item["unit_price"],
        "total": item["unit_price"] * quantity,
        "status": "accepted",
    }
