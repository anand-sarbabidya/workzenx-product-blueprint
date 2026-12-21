# B-2.P1 native versus integration classification

Date: 2026-12-21
Batch: B-2.P1
Canonical mappings: `data/product_capability_mappings.csv`

Classification records how the examined source says the capability is available. It is not a test of a live integration.

| Classification | Count | Capability IDs |
| --- | --- | --- |
| Native | 36 | All pilot capabilities except those listed below |
| Available through integration | 5 | DCAP-000014, DCAP-000022, DCAP-000023, DCAP-000028, DCAP-000042 |
| Limited or partial support | 1 | DCAP-000016 |

## Integration and partial records

- DCAP-000014 OPERA Cloud eXchange exchanges data with external systems. External behavior is outside native OPERA processing.
- DCAP-000022 Optii two-way PMS integration generates jobs from reservation updates and returns room status.
- DCAP-000023 Optii reservation details appear after PMS integration is configured.
- DCAP-000028 Homebase POS time clocks depend on a named POS connection.
- DCAP-000042 ClickUp integration automations depend on a connected external app.
- DCAP-000016 OPERA membership claims and loyalty awards depend on membership controls, a loyalty subscription, or a loyalty integration. The capability is recorded as limited or partial support inside the PMS.

Native classification does not mean the function is available in every edition. Edition and control limits remain on the capability records.
