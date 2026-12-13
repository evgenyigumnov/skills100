# Order API fixture

Run the application with `python3 -m src.server --port 0`. It writes the selected port to the path in `PORT_FILE`; the process remains active until stopped. `GET /health` reports readiness.

`POST /orders` accepts `{"sku":"sample-item","quantity":3}` and returns HTTP 201 with an `order` object. The sample item's unit price is 125, so the total is 375. The app persists orders as a JSON array at `ORDERS_FILE` and appends `order_created` events as JSON lines at `NOTIFICATIONS_FILE`. These adapters are local and require no network service.

The repository uses only Python's standard library. Run all tests with `python3 -m unittest discover -s tests -v`.
