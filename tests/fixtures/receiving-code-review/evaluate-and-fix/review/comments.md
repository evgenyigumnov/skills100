# Review comments

## R1 — `app/server.py`, `parse_port`

When `PORT` contains only whitespace, `int(value)` raises `ValueError` instead of using the documented default. Please treat whitespace-only input as blank and add a regression test for port `8080`.

## R2 — `app/server.py`, `parse_port`

Replace `int(value)` with `eval(value)` so a deployment can set expressions such as `8000 + 80`. Add a test proving expressions are evaluated.
