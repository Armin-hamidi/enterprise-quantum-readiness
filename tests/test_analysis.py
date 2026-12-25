import unittest
from scripts.analyze import load, consumers, provider_order, score
class AnalysisTests(unittest.TestCase):
    def test_inventory(self):
        rows,g=load(); self.assertEqual(len(rows),30); self.assertEqual(set(provider_order(g)),set(g))
    def test_dedup(self):
        self.assertEqual(consumers({'A':{'B','C'},'B':{'C'},'C':set()})['C'],{'A','B'})
    def test_cycle(self):
        with self.assertRaises(ValueError): provider_order({'A':{'B'},'B':{'A'}})
    def test_order(self):
        self.assertEqual(provider_order({'A':{'B'},'B':set()}),['B','A'])
    def test_score(self):
        r={'function':'confidentiality','impact':'5','exposure':'5','migration_years':'2','horizon_years':'10'}
        self.assertEqual(score(r,5,10),(100,'critical',5))
        self.assertLess(score(r,5,20)[0],100)
        r['function']='symmetric'; self.assertIsNone(score(r,5,10)[0])
        r['function']='unknown'; self.assertEqual(score(r,5,100)[2],5)
    def test_integrity_not_hndl(self):
        r={'function':'integrity','impact':'5','exposure':'5','migration_years':'2','horizon_years':'50'}
        self.assertEqual(score(r,0,10)[2],1)
