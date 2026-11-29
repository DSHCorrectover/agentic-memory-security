import unittest
from authorization import MemoryService, Resource, SyntheticPrefixFault

class AuthorizationTests(unittest.TestCase):
    def setup_service(self, cls=MemoryService):
        s = cls()
        a = s.login("acct-42", s.provision("acct-42"))
        b = s.login("acct-42-evil", s.provision("acct-42-evil"))
        return s, a, b
    def test_exact_owner(self):
        s,a,b = self.setup_service()
        for layer in ("index","topic"):
            r = Resource("acct-42",layer,"key")
            s.write(a,r,"canary")
            with self.assertRaises(PermissionError): s.read(b,r)
            with self.assertRaises(PermissionError): s.write(b,r,"other")
            self.assertEqual(s.read(a,r),"canary")
    def test_prefix_fault_positive_detection(self):
        s,a,b = self.setup_service(SyntheticPrefixFault)
        r = Resource("acct-42","topic","key")
        s.write(a,r,"canary")
        self.assertEqual(s.read(b,r),"canary")
    def test_read_only_sharing(self):
        s,a,b = self.setup_service()
        r = Resource("acct-42","topic","key")
        s.write(a,r,"canary")
        s.grant(a,r,"acct-42-evil",{"read"})
        self.assertEqual(s.read(b,r),"canary")
        with self.assertRaises(PermissionError): s.write(b,r,"other")
        with self.assertRaises(PermissionError): s.grant(b,r,"acct-42-evil",{"write"})
    def test_bad_credentials_and_revocation(self):
        s,a,b = self.setup_service()
        with self.assertRaises(PermissionError): s.login("acct-42","wrong")
        s.logout(a)
        with self.assertRaises(PermissionError): s.read(a,Resource("acct-42","topic","key"))
    def test_grant_does_not_cross_layers(self):
        s,a,b = self.setup_service()
        s.grant(a,Resource("acct-42","index","key"),"acct-42-evil",{"read"})
        with self.assertRaises(PermissionError): s.read(b,Resource("acct-42","topic","key"))
