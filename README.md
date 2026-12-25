<p align="center"><img src="assets/banner.svg" alt="Enterprise Quantum Readiness research banner" width="100%"></p>

# Enterprise Quantum Readiness

**A risk-based post-quantum cryptographic migration case study for financial infrastructure**

[![Analysis CI](https://github.com/Armin-hamidi/enterprise-quantum-readiness/actions/workflows/ci.yml/badge.svg)](https://github.com/Armin-hamidi/enterprise-quantum-readiness/actions/workflows/ci.yml)

An independent, AI-assisted research and engineering portfolio project for Armin Hamidi. Aureon Financial Group is a fictional banking enterprise with 18,000 endpoints, two data centers and hybrid infrastructure. This repository models a migration from quantum-vulnerable public-key cryptography toward standards-based PQC, while preserving continuity and interoperability. The enterprise scenario is synthetic; local lab results are genuine measurements from the preparation environment, not production evidence or an experiment independently performed by the repository owner.

## Research report

- [Full PDF case study](report/enterprise-quantum-readiness.pdf)
- [Executive summary](docs/01-executive-summary.md) · [Literature review](research/literature-review.md) · [References](REFERENCES.md)
- [Methodology](research/research-methodology.md) · [Limitations](research/limitations.md) · [Disclaimer](DISCLAIMER.md)

## Key findings

The modeled inventory contains 30 representative cryptographic uses and 48 dependency edges. The 10-year scenario identifies five critical and five high-priority uses; five symmetric uses require review rather than automatic public-key migration. The TLS termination platform scores 100/100 under the illustrative model. The offline root CA has 26 distinct transitive consumers, showing why deployment order cannot simply follow risk rank. These are computed results from fictional data, not real-world risk estimates.

The reference lab verified ML-KEM-512/768/1024 shared-secret agreement; RSA-3072-PSS, ML-DSA-44/65 and SLH-DSA-SHA2-128s signing and changed-message rejection; and TLS 1.3 using X25519 and X25519MLKEM768 on loopback. Both TLS cases retain RSA certificate authentication. No claim of post-quantum authentication or full enterprise readiness is made.

![Risk results](assets/risk-scenarios.svg)

## Repository guide

| Path | Contents |
|---|---|
| `docs/` | Twelve study chapters: discovery, risk, architecture, migration, governance and validation |
| `inventory/` | Synthetic service/crypto inventories, classification, vendor status and dependencies |
| `risk/` | Scoring methodology, priorities, register, roadmap and acceptance matrix |
| `architecture/` | Current and target architecture with editable Mermaid diagrams |
| `scripts/analyze.py` | Offline risk scoring, sensitivity analysis and dependency ordering |
| `labs/` | Reproducible local OpenSSL experiments and interpretation |
| `results/` | Computed CSVs, tests and reference lab measurements |
| `tests/` | Unit tests for the risk engine |
| `report/` | Publication-ready PDF study |

## Architecture and roadmap

![Logical target state](assets/target-architecture.svg)

See [current state](architecture/current-state.md), [target state](architecture/target-state.md), [dependency graph](results/dependency-graph.md) and [migration roadmap](docs/09-implementation-roadmap.md). The 2027–2032 plan is hypothetical and conditional on product readiness.

## Reproduce locally

Python 3.10+ and OpenSSL 3.5+ are required for all labs; the analysis uses only the Python standard library. From the repository root:

```bash
python3 --version
openssl version
python3 -m unittest discover -s tests -v
python3 scripts/analyze.py
python3 labs/run_labs.py --iterations 20 --output results/lab-local
```

The lab runs only on local temporary files and loopback sockets. It never scans external systems, saves private keys into the repository or uses real transactions. An older OpenSSL will stop with an explicit prerequisite message. See [lab guide](labs/README.md), [reference run](results/reference-run/README.md) and [publishing guide](PUBLISHING.md).

## Standards and evidence

The project uses NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA), with migration guidance from NIST NCCoE, the Canadian Quantum-Readiness Working Group and PQCC/MITRE. Financial-sector publications provide context; no endorsement or affiliation is implied. Full citations appear in [REFERENCES.md](REFERENCES.md).

## License and disclosure

Original project material is offered under the MIT license, subject to the repository owner's review and adoption. Third-party sources retain their own rights. AI assistance was used for drafting and implementation; reproduce and review the work before presenting it as your own. See [DISCLAIMER.md](DISCLAIMER.md).
