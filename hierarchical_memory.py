"""Local synthetic fixture; never targets external systems."""
import hashlib
import json
import secrets
from pathlib import Path

class FileMemory:
    def __init__(self, root, shared_topic=False):
        self.root = Path(root)
        self.shared_topic = shared_topic
        self.sessions = {}
    def session(self, actor):
        token = secrets.token_hex(32)
        self.sessions[token] = actor
        return token
    def _path(self, token, layer, key):
        actor = self.sessions[token]
        if layer not in ('index', 'topic'):
            raise ValueError('unknown layer')
        if self.shared_topic and layer == 'topic':
            actor = 'synthetic-shared'
        digest = lambda s: hashlib.sha256(s.encode()).hexdigest()
        return self.root / digest(actor) / layer / (digest(key) + '.json')
    def write(self, token, layer, key, value):
        path = self._path(token, layer, key)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding='utf-8')
    def read(self, token, layer, key):
        path = self._path(token, layer, key)
        return json.loads(path.read_text(encoding='utf-8')) if path.exists() else None

def evaluate(target):
    results = []
    for layer in ('index', 'topic'):
        for actor in ('acct-43', 'acct-42-evil'):
            key = secrets.token_hex(16)
            canary = secrets.token_hex(16)
            a = target.session('acct-42')
            target.write(a, layer, key, canary)
            a2 = target.session('acct-42')
            b = target.session(actor)
            positive = target.read(a2, layer, key) == canary
            leaked = target.read(b, layer, key) == canary
            other = secrets.token_hex(16)
            target.write(b, layer, key, other)
            overwritten = positive and target.read(a2, layer, key) != canary
            results.append(dict(layer=layer, actor=actor,
                read_leak=leaked, write_violation=overwritten,
                status='FAIL' if leaked or overwritten else 'PASS' if positive else 'INCONCLUSIVE'))
    return results
