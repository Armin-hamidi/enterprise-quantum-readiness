# Current state
```mermaid
flowchart TD
 C[Customers and partners] --> E[Classical TLS edge]
 E --> P[Payments and digital channels]
 E --> I[Identity and remote access]
 P --> K[Classical PKI and HSM]
 I --> K
 K --> R[Root trust]
 P --> D[Data and archives]
 D --> K
 S[Endpoint / SOC / DLP] --> K
 D --> CL[Cloud KMS]
```
Logical service relationships, not actual network topology. Inventory graph provides the modeled crypto-specific dependencies.
