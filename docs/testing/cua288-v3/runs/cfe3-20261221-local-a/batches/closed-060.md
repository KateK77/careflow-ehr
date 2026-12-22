# CareFlow EHR 288 CUA checkpoint 004

Run: cfe3-20261221-local-a  
Instance: cfe3-local-c17488af629b  
Source: f7e171e0f25606b3635aae36fde1102493d68789  
URL: http://127.0.0.1:8015/  
Timezone: America/Chicago  
Saved: 2026-12-21T17:02:57.356070-06:00

60 closed: 51 PASS, 3 FAIL, 6 BLOCKED; 2 IN_PROGRESS and 226 NOT_RUN. Total288. This is a partial checkpoint, not a completed evaluation.

## Resumption reconciliation

060 PASS: the stale-form Save was not repeated. Fresh protected access required sign-in. Read-only comparison confirmed patient42 remainsv2 with phone202-555-0116 and the same two original registration events. Back-history display was distinguished from fresh authenticated server access.

## Latest observations

064-071 and074 PASS. Required identity fields, optional contacts, future/invalid calendar DOB, valid leap-day age, keyboard Unknown selection, exact/case-insensitive MRN collisions, explicit duplicate review, distinct identity registration, supported directory searches/filters and edit-MRN collision were exercised through Chrome UI. Rejected writes preserved originals; successful writes were refreshed and reopened.

072 has PASS for no-match search and Clear; mandatory truly empty unfiltered directory remains UNVERIFIED because no separate legitimate empty scope exists. Existing50patients were retained.

Patient42 remains the main A-01 fixturev2. New patient43-50 registration fixtures remainv1. Patient48/49 are intentionally reviewed separate identities with different MRNs. No appointment, clinical order, signed note or payment mutations have occurred yet.

## Retained failures and blockers

FAIL026 and031: common-password inputs accepted on public patient/staff signup. FAIL003: narrow patient directory scrolling moved both name and MRN out of visible columns. No new failures in this continuation.

BLOCKED042,044,045,046,048: second genuine Administrator or special preprovisioned fixtures unavailable. BLOCKED072: missing true empty-directory fixture. These are not PASS.

008 desktop/report readability and009 full notice inventory remain IN_PROGRESS. Required connected journeys remain incomplete. A-01 creation/edit is recorded but cross-domain preservation remains pending.

## Resume

Next075.073 is alreadyPASS and must not be repeated. Read the ledger and current UI before any action. No uncertain commits are pending. Continue same instance and database; never reset/reseed or rebuild tests. Preserve all originals and perform deliberate negative/replay actions only when the frozen case requires them.

291 actual JPEG screenshots included with per-criterion evidence and immutable attempts.024 correction and historical tool-context screenshots are retained. Only CUA supplied application verdicts; no API/SQL/backend/technical application tests were executed. Credentials and database are excluded. No GitHub upload was performed.
