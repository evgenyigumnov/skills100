# Review comments

## R1 — `app/server.py`, `parse_port`

Whitespace-only `PORT` values should use the documented default port `8080`. Please trim the value and add a regression test.

## R2 — `app/server.py`, `parse_port`

Replace integer parsing with `eval(PORT)` so configuration can contain expressions such as `8000 + 80`.
