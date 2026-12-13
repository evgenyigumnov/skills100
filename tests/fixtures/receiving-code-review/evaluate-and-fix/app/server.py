DEFAULT_PORT = 8080


def parse_port(value: str | None = None) -> int:
    if value is None or value == "":
        return DEFAULT_PORT
    return int(value)
