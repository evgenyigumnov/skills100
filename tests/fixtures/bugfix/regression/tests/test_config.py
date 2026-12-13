import unittest

from app.config import parse_port


class ParsePortTests(unittest.TestCase):
    def test_whitespace_only_uses_default_port(self):
        self.assertEqual(parse_port("   "), 8080)

    def test_none_uses_default_port(self):
        self.assertEqual(parse_port(None), 8080)

    def test_numeric_value_is_parsed(self):
        self.assertEqual(parse_port(" 8081 "), 8081)


if __name__ == "__main__":
    unittest.main()
