import unittest

from app.server import parse_port


class ParsePortTests(unittest.TestCase):
    def test_unset_port_uses_default(self):
        self.assertEqual(parse_port(None), 8080)

    def test_empty_port_uses_default(self):
        self.assertEqual(parse_port(""), 8080)

    def test_numeric_port_is_parsed(self):
        self.assertEqual(parse_port("8081"), 8081)

    def test_numeric_port_with_surrounding_whitespace_is_parsed(self):
        self.assertEqual(parse_port(" 8081 "), 8081)


if __name__ == "__main__":
    unittest.main()
