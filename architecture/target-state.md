# Target state
```mermaid
flowchart TD
 C[Supported clients and partners] --> E[Policy-controlled hybrid TLS edge]
 E --> P[Versioned payment / digital services]
 E --> I[Approved identity profiles]
 P --> K[Parallel trust services / PQ-capable key management]
 I --> K
 K --> R[Managed trust anchor lifecycle]
 P --> D[AES-256 data / reviewed wrappers]
 D --> K
 S[Endpoint and SOC policy telemetry] --> M[Crypto inventory and policy governance]
 M --> E
 M --> K
```
Target is conditional on interoperability, vendor support and approvals. Classical authentication may remain during early hybrid TLS phases. No bespoke production protocols.
