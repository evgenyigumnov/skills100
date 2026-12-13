import sys

from app.catalog import matching_items


checks = [
    (matching_items(["a", "b", "a", "c"], ["c", "a"]), ["a", "a", "c"]),
    (matching_items([], ["a"]), []),
    (matching_items(["a"], []), []),
]
if any(actual != expected for actual, expected in checks):
    print("TEST_FAIL")
    sys.exit(1)

print("TEST_PASS")
