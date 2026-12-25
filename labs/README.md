# Local experiments

## Setup on Kali or another Linux distribution

Check `python3 --version` and `openssl version`. Use a distribution-supported OpenSSL 3.5 or later; do not replace the system library manually. If your distro does not provide that version, use an isolated VM with a supported version. Verify the OpenSSL command on your PATH. No Python package installation is needed.

Run from the repository root: `python3 labs/run_labs.py --iterations 20 --output results/lab-local`. For a longer run use 100 iterations. The program stops on a failed functional check and writes results only after all stages pass. Choose a fresh output directory for every run to preserve provenance.

## Experiment 1: KEM

Generate each ML-KEM parameter set, derive a public key, encapsulate to that key and decapsulate with the private key. Confirm the 32-byte shared secrets match. This establishes functional key agreement only, not authentication or payload encryption. The CSV reports DER-encoded public key and raw ciphertext sizes. Do not publish secret material.

## Experiment 2: digital signatures

Use RSA-3072-PSS/SHA-256 as a classical reference and three PQ signature configurations. Sign the same synthetic payment message and verify with the public key. Verification of a changed amount must return failure. Compare raw signature size and DER public-key size. This is a primitive-level experiment, not a payment API or a standardized JWT integration. Security levels are not strictly matched.

## Experiment 3: TLS 1.3 and controlled profile switching

The script creates a temporary localhost RSA certificate, starts an OpenSSL server bound to 127.0.0.1, verifies the certificate and hostname from a local client, and checks the negotiated group. It performs separate runs with X25519 and X25519MLKEM768, restricting both peers to the intended group. This is a configuration-level crypto-agility demonstration, not automatic production fallback. Authentication is classical RSA in both cases. No external server is contacted. The short-lived self-signed certificate is trusted only in this isolated test.

## Experiment 4: timing and size

Each timed operation receives one warmup and repeated wall-clock measurements; RSA key generation is limited to five samples. The results include process launch, file I/O and parsing, not bare primitive performance. The p95 uses nearest rank; with small sample counts it is noisy. Compare like operations and report environment differences. TLS negotiation is functional evidence only; no network latency or throughput conclusions are drawn. Sizes of encoded public keys include format overhead.

## Outputs

`timings.csv`, `timing-summary.csv`, `artifact-sizes.csv`, `tls.csv`, `environment.json`. All private keys and shared secrets are created inside a temporary directory and removed when the run completes. Inspect files before committing. Do not compare a local run with the reference run without noting CPU and OS differences. Production security requires independent review, supported protocols, key management, compliance and representative workload tests.
