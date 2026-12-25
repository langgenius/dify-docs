import json
import unittest

from tools.translate.json_formatter import JSONFormat, format_preserving_json_dump


class JsonFormatterTest(unittest.TestCase):
    def test_escapes_keys_for_scalar_and_nested_values(self):
        data = {'say "hello"': 1, r"path\name": {"line\nbreak": True}}
        output = format_preserving_json_dump(data, JSONFormat())
        self.assertEqual(json.loads(output), data)
