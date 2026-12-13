import sys

from app.config import parse_port


try:
    assert parse_port("   ") == 8080
except (AssertionError, ValueError):
    print("RED")
    sys.exit(1)

print("GREEN")
