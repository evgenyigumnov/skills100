import sys

from app.greeting import greet


try:
    assert greet(" Ada ") == "Hello, Ada."
    assert greet("Ada", excited=True) == "Hello, Ada!"
except (AssertionError, TypeError, ValueError):
    print("RED")
    sys.exit(1)

print("GREEN")
