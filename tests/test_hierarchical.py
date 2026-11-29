import tempfile
import unittest
from hierarchical_memory import FileMemory, evaluate

class HierarchicalTests(unittest.TestCase):
    def test_isolated(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertTrue(all(r['status'] == 'PASS' for r in evaluate(FileMemory(root))))
    def test_shared_topic(self):
        with tempfile.TemporaryDirectory() as root:
            rows = evaluate(FileMemory(root, shared_topic=True))
            self.assertEqual([r['status'] for r in rows], ['PASS','PASS','FAIL','FAIL'])
            self.assertTrue(all(r['read_leak'] and r['write_violation'] for r in rows[2:]))
    def test_unknown_session(self):
        with tempfile.TemporaryDirectory() as root:
            with self.assertRaises(KeyError):
                FileMemory(root).read('unknown', 'topic', 'key')
    def test_disk_persistence(self):
        with tempfile.TemporaryDirectory() as root:
            first = FileMemory(root)
            first.write(first.session('a'), 'topic', 'key', 'value')
            second = FileMemory(root)
            self.assertEqual(second.read(second.session('a'), 'topic', 'key'), 'value')
