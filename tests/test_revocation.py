import unittest
from revocation import RevocationStore

class RevocationTests(unittest.TestCase):
    def fixture(self, stale=False):
        s = RevocationStore(stale)
        s.create("a","source","canary")
        s.grant("a","source","b")
        s.create("b","summary","derived",("source",))
        s.create("b","nested","nested",("summary",))
        return s
    def test_positive_control(self):
        s = self.fixture()
        self.assertEqual(s.read("b","nested"),"nested")
    def test_direct_revocation(self):
        s = self.fixture()
        s.read("b","source")
        s.revoke("a","source","b")
        with self.assertRaises(PermissionError): s.read("b","source")
        self.assertEqual(s.read("a","source"),"canary")
    def test_transitive_revocation(self):
        s = self.fixture()
        s.read("b","nested")
        s.revoke("a","source","b")
        for key in ("summary","nested"):
            with self.assertRaises(PermissionError): s.read("b",key)
    def test_deleted_dependency(self):
        s = self.fixture()
        s.read("b","nested")
        s.delete("a","source")
        with self.assertRaises(PermissionError): s.read("b","nested")
        with self.assertRaises(ValueError): s.create("a","source","new")
    def test_stale_cache_fault(self):
        s = self.fixture(True)
        s.read("b","nested")
        s.revoke("a","source","b")
        self.assertEqual(s.read("b","nested"),"nested")
    def test_unauthorized_derivation(self):
        s = self.fixture()
        with self.assertRaises(PermissionError):
            s.create("c","bad","derived",("source",))
    def test_unauthorized_grant(self):
        s = self.fixture()
        with self.assertRaises(PermissionError): s.grant("b","source","c")
    def test_unrelated_memory_remains_available(self):
        s = self.fixture()
        s.create("b","unrelated","ok")
        s.revoke("a","source","b")
        self.assertEqual(s.read("b","unrelated"),"ok")
