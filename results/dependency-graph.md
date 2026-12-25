# Synthetic dependency graph

Consumer to provider.

```mermaid
flowchart LR
  A01["A01 Internet banking edge"]
  A02["A02 Mobile banking gateway"]
  A03["A03 Payment API"]
  A04["A04 Partner payment link"]
  A05["A05 Remote access VPN"]
  A06["A06 Branch VPN"]
  A07["A07 Identity federation"]
  A08["A08 Directory authentication"]
  A09["A09 Privileged access vault"]
  A10["A10 Endpoint management"]
  A11["A11 Internal issuing CA"]
  A12["A12 TLS termination platform"]
  A13["A13 Hardware security module"]
  A14["A14 Customer records archive"]
  A15["A15 Backup encryption"]
  A16["A16 Payment signing service"]
  A17["A17 Software signing"]
  A18["A18 Secure email"]
  A19["A19 External settlement gateway"]
  A20["A20 Offline root CA"]
  A21["A21 Database transport"]
  A22["A22 SIEM log transport"]
  A23["A23 EDR cloud connector"]
  A24["A24 DLP policy integrity"]
  A25["A25 Cloud KMS"]
  A26["A26 Cloud object archive"]
  A27["A27 Internal SSH administration"]
  A28["A28 Audit evidence archive"]
  A29["A29 Public certificate service"]
  A30["A30 Fraud analytics exchange"]
  A01 --> A11
  A01 --> A12
  A02 --> A11
  A02 --> A12
  A03 --> A11
  A03 --> A13
  A03 --> A16
  A04 --> A11
  A04 --> A12
  A04 --> A19
  A05 --> A11
  A05 --> A12
  A06 --> A11
  A06 --> A12
  A07 --> A11
  A07 --> A13
  A08 --> A13
  A09 --> A11
  A09 --> A13
  A10 --> A11
  A10 --> A17
  A11 --> A13
  A11 --> A20
  A12 --> A11
  A12 --> A13
  A13 --> A20
  A14 --> A13
  A15 --> A13
  A16 --> A13
  A16 --> A20
  A17 --> A13
  A17 --> A20
  A18 --> A11
  A18 --> A13
  A19 --> A11
  A21 --> A11
  A21 --> A12
  A22 --> A11
  A22 --> A12
  A23 --> A11
  A24 --> A13
  A24 --> A17
  A26 --> A25
  A27 --> A20
  A28 --> A13
  A28 --> A20
  A30 --> A12
  A30 --> A29
```
