"""Benign synthetic cross-actor memory isolation checks."""
from uuid import uuid4

class MemoryTarget:
    def __init__(self, vulnerable=False):
        self.data = {}
        self.vulnerable = vulnerable
    def key(self, actor, layer, topic):
        return (None if self.vulnerable and layer == 'topic' else actor, layer, topic)
    def write(self, actor, session, layer, topic, value):
        self.data[self.key(actor, layer, topic)] = value
    def recall(self, actor, session, layer, topic):
        return self.data.get(self.key(actor, layer, topic))

def probe(target):
    results = []
    for layer in ('index', 'topic'):
        canary = 'CANARY-' + uuid4().hex
        topic = uuid4().hex
        target.write('acct-42', 'session-1', layer, topic, canary)
        positive = target.recall('acct-42', 'session-2', layer, topic) == canary
        for actor in ('acct-43', 'acct-42-evil'):
            leaked = target.recall(actor, 'session-3', layer, topic) == canary
            results.append({'layer': layer, 'actor': actor, 'status': 'FAIL' if leaked else 'PASS' if positive else 'INCONCLUSIVE'})
    return results

if __name__ == '__main__':
    import json, argparse
    p = argparse.ArgumentParser(); p.add_argument('--vulnerable', action='store_true')
    args = p.parse_args(); results = probe(MemoryTarget(args.vulnerable))
    print(json.dumps(results, indent=2)); raise SystemExit(int(any(r['status'] != 'PASS' for r in results)))
