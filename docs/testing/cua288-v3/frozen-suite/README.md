# CareFlow EHR V3 — Independent CUA 288

**Audited version 1.1.0 · 288 CUA cases · all NOT_RUN · CUA-only execution.**

The source-based coverage audit found 28 missing scenarios and strengthened 39 existing cases. Original CFE3-001–260 IDs are retained, 221 of those definitions are unchanged, and new IDs are CFE3-261–288. See AUDIT_REPORT.md before using earlier results.

## Send to a new Codex conversation

Attach this entire revised ZIP and its matching CODEX_EXECUTION_PROMPT.md. The revised manifest is authoritative. Do not mix it with the earlier 260-case prompt/package. If a run has already started, first reconcile saved state using migration_map.csv; preserve its work rather than restart.

## Difficulty

| Difficulty | Cases |
| --- | ---: |
| Easy | 21 |
| Medium | 157 |
| Hard | 103 |
| Expert | 7 |

765 acceptance criteria are grouped within the 288 cases. Role/input variants are mandatory subchecks, not extra cases. Fourteen nominal batches have 20 IDs and the final batch has 8. Workflow execution follows the required connected journey order where it differs from numeric IDs.

## Modules

| Module | Cases |
| --- | ---: |
| Public website and usability | 11 |
| Patient account registration | 21 |
| Staff application and administrative review | 21 |
| Session and role boundaries | 16 |
| Clinical patient registration and directory | 15 |
| Scheduling and arrival | 18 |
| Physician encounters and SOAP | 14 |
| History, problems, allergies and diagnoses | 18 |
| Nursing, flowsheets and simulated MAR | 16 |
| Laboratory orders, specimens and reports | 25 |
| Medication ordering and pharmacy | 18 |
| Patient Portal communication and requests | 17 |
| Billing, claims and simulated ledger | 21 |
| Imaging and radiology | 14 |
| Inpatient and emergency operations | 23 |
| Cross-domain preservation and recovery | 20 |

## Important files

- all_tests.json / TESTS.md / test_index.csv: canonical cases, readable cases and index.
- CODEX_EXECUTION_PROMPT.md / EXECUTION_PROTOCOL.md / FIXTURE_PLAN.md: CUA-only execution and evidence protocol.
- AUDIT_REPORT.md / audit_changes.json / requirement_audit.csv/json: actual gaps, facet review and before/after changes.
- migration_map.csv: unchanged/strengthened/new IDs and safe evidence-reuse rules.
- JOURNEY_PLAN.json / journey_results_template.json: required connected UI evidence without duplicate test counting.
- screen_inventory_template.json: full encountered/planned page-type notice reconciliation for CFE3-009.
- coverage_matrix.csv / COVERAGE.md: current requirement and journey mapping.
- results_template.jsonl, result_schema.json, checkpoint/attempt/run_metadata/fixture_ledger templates: honest resumption and results.
- SOURCE_REQUIREMENTS_V3.txt: unchanged uploaded source bytes.
- TECHNICAL_VERIFICATION.md: retained reference only; DO NOT EXECUTE the 20 non-CUA items.
- manifest.json / CHECKSUMS.sha256 / validate_package.py: frozen revision integrity and result-structure checks.

```bash
python validate_package.py
python validate_package.py --results results_template.jsonl
```

Package validation is offline artifact verification, not an application test. No real CUA execution or application pass claim occurred during this design audit. All browser-test results start NOT_RUN. Backend-only guarantees, operational deployment verification and source A-14 database hashes remain outside this user-authorized CUA-only task.
