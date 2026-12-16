import unittest,json
from demo import evaluate,fixture_rows,judge_score,summarize
class Tests(unittest.TestCase):
    def test_correct(self): self.assertTrue(evaluate('{"label":"bug","explanation":"Error 500"}',{'expected':'bug'})['accepted'])
    def test_wrong(self): self.assertFalse(evaluate('{"label":"question","explanation":"x"}',{'expected':'bug'})['accepted'])
    def test_schema(self):
        for raw in ['oops','[]','{"label":"admin","explanation":"x"}','{"label":[],"explanation":"x"}','{"label":"bug","explanation":""}']:
            self.assertFalse(evaluate(raw,{'expected':'bug'})['schema'])
    def test_judge(self): self.assertAlmostEqual(judge_score('{"exactitud":4,"claridad":5,"completitud":3,"feedback":"x"}')['score'],.8)
    def test_bad_judge(self):
        with self.assertRaises(ValueError): judge_score('{"exactitud":true,"claridad":5,"completitud":3,"feedback":"x"}')
    def test_fixture(self):
        cases = [
            {'id': 'T1', 'expected': 'bug'},
            {'id': 'T2', 'expected': 'enhancement'},
            {'id': 'T3', 'expected': 'question'},
            {'id': 'T4', 'expected': 'needs-info'},
        ]
        rows = fixture_rows(cases)
        metrics = summarize(rows)
        self.assertEqual(metrics['n'], 4)
        self.assertEqual(metrics['schema_rate'], 1.0)
        self.assertEqual(metrics['success_rate'], 0.75)
        self.assertFalse(rows[0]['outcome'])
        self.assertTrue(rows[0]['schema'])
if __name__=='__main__': unittest.main()
