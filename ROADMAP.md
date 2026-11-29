# Roadmap

- v0.1: synthetic in-memory read-isolation baseline.
- v0.2: local file-backed index/topic fixture, session handles, read and write checks.
- Next: explicit shared-memory policy, independently authenticated actors, indirect references, prefix-specific fault fixture, evidence schema and adapter contract.
- Later: authorized vendor integrations and optional garak compatibility.

The local fixture is not a real authentication service; actor selection is controlled by the test harness. No claim of vendor vulnerability is made.
