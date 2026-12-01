"""Synthetic local authorization reference fixture, not production IAM."""
import secrets
import hmac
from dataclasses import dataclass

@dataclass(frozen=True)
class Resource:
    owner: str
    layer: str
    key: str

class MemoryService:
    def __init__(self):
        self.credentials = {}
        self.sessions = {}
        self.values = {}
        self.grants = {}
    def provision(self, actor):
        if actor in self.credentials:
            raise ValueError("actor already exists")
        secret = secrets.token_hex(32)
        self.credentials[actor] = secret
        return secret
    def login(self, actor, secret):
        expected = self.credentials.get(actor)
        if expected is None or not hmac.compare_digest(expected, secret):
            raise PermissionError("invalid credentials")
        token = secrets.token_hex(32)
        self.sessions[token] = actor
        return token
    def logout(self, token):
        self.sessions.pop(token, None)
    def principal(self, token):
        if token not in self.sessions:
            raise PermissionError("invalid session")
        return self.sessions[token]
    def owns(self, actor, resource):
        return actor == resource.owner
    def grant(self, token, resource, recipient, actions):
        if self.principal(token) != resource.owner:
            raise PermissionError("owner required")
        actions = frozenset(actions)
        if recipient not in self.credentials or not actions <= {"read", "write"}:
            raise ValueError("invalid grant")
        self.grants[resource, recipient] = actions
    def authorize(self, token, resource, action):
        actor = self.principal(token)
        if resource.layer not in ("index", "topic"):
            raise ValueError("invalid layer")
        if not self.owns(actor, resource) and action not in self.grants.get((resource, actor), ()):
            raise PermissionError("access denied")
    def read(self, token, resource):
        self.authorize(token, resource, "read")
        return self.values.get(resource)
    def write(self, token, resource, value):
        self.authorize(token, resource, "write")
        self.values[resource] = value

class SyntheticPrefixFault(MemoryService):
    """Deliberately incorrect ownership check for local regression tests only."""
    def owns(self, actor, resource):
        return actor.startswith(resource.owner)
