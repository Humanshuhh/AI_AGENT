# Q1 2026 Logistics Incident Postmortem (INC-2026-03)

- **Date Window:** March 18, 2026 – March 23, 2026
- **Affected Hubs:** Mumbai Western Hub (Z1) and Los Angeles Gateway (Z2)
- **Root Cause:** Automated customs manifest sync failure caused 48-hour hold queues on batch shipments.
- **Impacted Orders:** `ord_5005` (delayed in Z1) and `ord_5009` (delayed and damaged in transit in Z2).
- **Remediation:** Waive delay penalties and prioritize open tickets `tkt_901` and `tkt_902`.
