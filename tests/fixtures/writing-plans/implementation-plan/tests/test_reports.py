import unittest

from src.reports import build_report


class BuildReportTests(unittest.TestCase):
    def test_build_report_copies_rows(self) -> None:
        source = [{"id": "r-1", "name": "North", "total": 12}]

        result = build_report(source)

        self.assertEqual(result, source)
        self.assertIsNot(result[0], source[0])


if __name__ == "__main__":
    unittest.main()
