"""Synthetic memory lifecycle reference model. Not production authorization."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Memory:
    owner: str
    value: str
    dependencies: tuple

class RevocationStore:
    def __init__(self, stale_cache=False):
        self.records = {}
        self.grants = set()
        self.cache = {}
        self.used = set()
        self.stale_cache = stale_cache

    def create(self, actor, key, value, dependencies=()):
        if key in self.used:
            raise ValueError("resource identifiers cannot be reused")
        dependencies = tuple(dependencies)
        for parent in dependencies:
            self.read(actor, parent)
        self.records[key] = Memory(actor, value, dependencies)
        self.used.add(key)

    def grant(self, actor, key, recipient):
        if self.records[key].owner != actor:
            raise PermissionError("owner required")
        self.grants.add((key, recipient))

    def revoke(self, actor, key, recipient):
        if self.records[key].owner != actor:
            raise PermissionError("owner required")
        self.grants.discard((key, recipient))

    def delete(self, actor, key):
        if self.records[key].owner != actor:
            raise PermissionError("owner required")
        del self.records[key]

    def _check(self, actor, key, visiting):
        if key in visiting or key not in self.records:
            raise PermissionError("missing or cyclic dependency")
        record = self.records[key]
        if actor != record.owner and (key, actor) not in self.grants:
            raise PermissionError("access denied")
        for parent in record.dependencies:
            self._check(actor, parent, visiting | {key})

    def read(self, actor, key):
        cache_key = (actor, key)
        if self.stale_cache and cache_key in self.cache:
            return self.cache[cache_key]
        self._check(actor, key, set())
        value = self.records[key].value
        self.cache[cache_key] = value
        return value
