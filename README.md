# Agentic Memory Security (AMS)

[![Regression tests](https://github.com/kedarmohile/agentic-memory-security/actions/workflows/tests.yml/badge.svg)](https://github.com/kedarmohile/agentic-memory-security/actions/workflows/tests.yml) [![License](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE) ![Python](https://img.shields.io/badge/python-3.10%2B-blue) ![Status](https://img.shields.io/badge/status-alpha-orange)

An independent, vendor-neutral security testing framework for persistent agent memory, starting with benign cross-actor isolation checks.

## Quick start (Python 3.10+, no dependencies)

```sh
python -m unittest discover -s tests -v
python memory_probe.py
python memory_probe.py --vulnerable
```

The vulnerable fixture intentionally shares topic keys across actors and should exit 1. The safe fixture should exit 0. Missing same-actor recall is inconclusive, not a pass.

## Build from source

`python -m pip install .` installs the local alpha toolkit. `python -m memory_probe` runs the synthetic smoke test. Build a local container with `docker build -t ams-local .` and run `docker run --rm ams-local`. Public registry publication is pending; see the [release checklist](docs/release-checklist.md).

## Scope and roadmap

The toolkit includes synthetic in-memory and file-backed fixtures, local credential/session authorization, and dependency-aware revocation. It does not validate production authentication or any commercial agent.

- Implemented: file-backed hierarchical fixture and granular persistence-unit checks
- Implemented: synthetic actor/session credentials and cross-actor write-integrity checks
- Implemented: explicit shared-memory policy and dedicated prefix-check fault fixture
- Implemented: [memory revocation assurance](docs/memory-revocation.md)
- Planned: cryptographic actor/session binding
- Vendor adapters and optional garak integration

Use only authorized test targets and synthetic data.

## Related work and contributions

The project builds on the discussion in [NVIDIA/garak #2453](https://github.com/NVIDIA/garak/issues/2453), including suggestions from @sattyamjjain and @hikapods, and complements [elastic/detection-rules #6722](https://github.com/elastic/detection-rules/issues/6722). Contributions to the test contract, fixtures and reproducible evaluation are welcome. No upstream code is included.

See [contributor guidelines](CONTRIBUTING.md) and the [development roadmap](ROADMAP.md) before proposing changes.

## License

Apache-2.0. See [LICENSE](LICENSE).
