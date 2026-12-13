We need to add an invoice preview to this small Python web app. Review the current structure and propose a focused architecture that allows previewing an invoice without database writes or email. Keep the existing create-invoice behavior. Identify module responsibilities, the interfaces between them, dependency direction, the current coupling that makes preview hard, and a small testing strategy. Do not write code.

Current code:

`app.py`
```python
def create_invoice(request):
    customer = db.get_customer(request.json["customer_id"])
    lines = request.json["lines"]
    total = sum(line["quantity"] * line["unit_price"] for line in lines)
    invoice = db.insert_invoice(customer.id, lines, total)
    mailer.send(customer.email, f"Invoice {invoice.id}: {total}")
    return {"id": invoice.id, "total": total}
```

`db.py` exposes global database functions. `mailer.py` sends email through a configured SMTP client. The only existing test calls the web route against a test database and replaces SMTP with a fake. The preview response should contain the customer name, normalized line items, and total, but must have no persistence or email side effects.
