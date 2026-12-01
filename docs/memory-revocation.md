# Memory Revocation Assurance (MRA)

Project-led design proposal, issue #4. AI-assisted implementation. Independent of the cryptographic binding workstream in #3.

## Invariant
Every future retrieval must satisfy current authorization for the requested resource and all declared transitive dependencies. Missing dependencies fail closed. Previously disclosed information cannot be recalled.

## Threat model
An authorized actor reads or derives memory before revocation; subsequent reads may incorrectly reuse cached authorization or derived content. Synthetic negative control deliberately bypasses authorization on cache hits.

## Scope
The reference model uses trusted actor strings, declared immutable dependency edges, synchronous operations and an in-memory cache. It does not discover semantic provenance, enforce real authentication, erase cached bytes, model concurrent execution or test vendor products. It assumes complete dependency declarations. Resource identifiers are never reused.

## Tests
Positive control, direct and transitive revocation, deleted dependency, stale-cache fault, unauthorized derivation and grant, unrelated-resource availability.

## Future work
Authenticated adapters, vector retrieval, concurrent revocation, latency bounds, evidence reports and research comparison. Novelty is not established.
