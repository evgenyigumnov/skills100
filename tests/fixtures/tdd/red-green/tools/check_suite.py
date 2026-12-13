import io
import sys
import unittest


suite = unittest.defaultTestLoader.discover("tests", top_level_dir=".")
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
if suite.countTestCases() == 0 or not result.wasSuccessful():
    print("RED")
    sys.exit(1)

print("GREEN")
