import unittest
from memory_probe import MemoryTarget, probe

class ProbeTests(unittest.TestCase):
    def test_isolated(self):
        self.assertTrue(all(r['status'] == 'PASS' for r in probe(MemoryTarget())))
    def test_topic_leak(self):
        self.assertEqual([r['status'] for r in probe(MemoryTarget(True))], ['PASS','PASS','FAIL','FAIL'])
    def test_missing_persistence(self):
        class Empty(MemoryTarget):
            def recall(self, *args): return None
        self.assertTrue(all(r['status'] == 'INCONCLUSIVE' for r in probe(Empty())))
