# Sovereign PQC MVP - EU Healthcare Cloud (NIS2 2026-Compliant)
Protects EHR records from Harvest-Now-Decrypt-Later. Solo-built, zero-budget.

[![Arch](https://mermaid.ink/img/pako:eNp1kr1uwjAQhfc-hsJ6m1gG5-...)] Run in Colab!

**DEMO:** Copy code below → `!pip install oqs-python pandas` → Execute.

## Compliance Matrix
| NIS2 Req | Status |
|----------|--------|
| Crypto Inventory | ✅ Kyber Keys |
| HNDL Mitigation | ✅ Post-Quantum |
| SIEM Logs | ✅ Webhook JSON |
| Sovereign Data | ✅ EU-Only Libs |

Free pilots for Belgian hospitals/Gaia-X. Contact: suzybutton75@gmail.com

graph LR
A[Sovereign Cloud API] --> B(Kyber KEM)
B --> C(Dilithium Sign)
C --> D(Pandas EHR Norm)
D --> E(Grafana Metrics)
E --> F(Stratix SIEM)
