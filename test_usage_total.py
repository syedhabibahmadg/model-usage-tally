import unittest

from usage_total import aggregate


class UsageTests(unittest.TestCase):
    def test_groups_and_counts(self):
        report = aggregate([
            '{"model":"a","input_tokens":3,"output_tokens":1}',
            '{"model":"b","input_tokens":0,"output_tokens":2}',
            '{"model":"a","input_tokens":2,"output_tokens":4}',
        ])
        self.assertEqual(report["a"], {"input_tokens": 5, "output_tokens": 5, "requests": 2})
        self.assertEqual(report["b"]["output_tokens"], 2)

    def test_rejects_boolean_and_reports_line(self):
        with self.assertRaisesRegex(ValueError, "line 2"):
            aggregate(["", '{"model":"a","input_tokens":true,"output_tokens":1}'])

    def test_empty(self):
        self.assertEqual(aggregate([]), {})
