# CUA checkpoint — 214 closed

189 PASS, 11 FAIL, 14 BLOCKED, 2 IN_PROGRESS, 72 NOT_RUN = 288. Partial, nonsequential coverage. Closed means PASS/FAIL/BLOCKED, not all successfully verified. Overall pass coverage 65.63%; conclusive pass rate 94.50%. Previous verified archive: 63c6b7d47bd0e480409794934cede84570b153d1.

This increment closes exactly ten cases:110,116,117,118,119,120,121,122,123,124 — all PASS. Frozen suite unchanged. Application interaction exclusively CUA.

## CFE3-110 — PASS

Patient 2 medical histories 5 Past medical,6 Past surgical,7 Family,8 Social all v3 Reviewed. Existing patient31 histories 1-4 untouched.

- CFE3-110-AC01: PASS — Patient 2 history IDs 5/6/7/8 each reopened after changing distinct synthetic comments and end dates. Each persisted v3 following one edit and one review.
- CFE3-110-AC02: PASS — All authored by Synthetic Physician: 5 at 02:51:40, 6 at 02:52:40, 7 at 02:53:33, 8 at 02:54:31 CST. Review times respectively 02:52:05,02:53:00,02:53:56,02:54:51. Original Documented/Documented/Family reported/Patient reported sources and details retained.
- CFE3-110-AC03: PASS — Each detail contains separate recorded, updated and review-recorded events; expanded update audit preserves previous comment and timestamp/version values.
- CFE3-110-AC04: PASS — Past medical, Past surgical, Family and Social all independently created, edited, reviewed and reopened. Date pairs 2025-01-01/02-02,03-01/03-03,04-01/04-03,05-01/05-03; all four reviewed entries present in final list.

## CFE3-116 — PASS

Patient2 encounter6 diagnosis5 Secondary v1 linked problem3. Problem3 later resolved by CFE3-124; foreign problem2 untouched.

- CFE3-116-AC01: PASS — Patient 2 encounter 6 diagnosis form offers only blank and its own problem 3. Known other-patient problem 2 CFE3-111 synthetic uncoded problem is absent from the entire native selector; no foreign link offered. Actual other-patient URL /patients/31/history/problems/2/ displays Synthetic Visitor, PORTAL-B9E0754E074A46199970; this observed identity is recorded without assuming prior alias.
- CFE3-116-AC02: PASS — Own problem 3 selected through supported dropdown and saved once as diagnosis 5 Secondary v1 at 02:56:58 CST. Same URL reopened with correct own-patient problem link.
- CFE3-116-AC03: PASS — Used rendered native dropdown and read its entire option text. No option, DOM, request or database mutation performed; no unsupported foreign selection manufactured.

## CFE3-117 — PASS

Patient1 Unknown; patient10 NKA; patient11 Not reviewed; patient2 Documented allergies. Appointment11/12 Arrivedv2; no new encounters, SOAP or orders. Allergy2 Active/Unconfirmedv1 created03:04:15, allergy1 unchangedv4.

- CFE3-117-AC01: PASS — Four distinct patient assessments explicitly submitted and reopened: Patient1 Unknown at03:03:43 CST; Patient11 Not reviewed (no current review certification); Patient10 No known allergies reviewed03:02:54; Patient2 Documented allergies reviewed03:04:28 with separate active allergy2. Required clinical context established via tagged appointments11/12; original patient2 allergy1 remains Inactive/Confirmedv4.
- CFE3-117-AC02: PASS — Patient10 baseline empty list explicitly Not reviewed and states missing records do not mean no known allergies. NKA appeared only after explicit authorized assessment. Patient11 empty list remains Not reviewed after that state was explicitly saved.

## CFE3-118 — PASS

Patient 2 allergy 1 Inactive/Confirmed v4 Not reviewed after correction. Reviews 02:48:47 and 02:49:42 CST retained.

- CFE3-118-AC01: PASS — Patient 2 allergy 1 persisted fictional allergen, comment, patient source/detail, reaction, Mild severity, Active/Unconfirmed and onset 2026-11-01.
- CFE3-118-AC02: PASS — Original review by Synthetic Physician at 02:48:47 CST v2 persisted. Concurrent test later independently recorded review 02:49:42 v3; both events retain their own timestamps.
- CFE3-118-AC03: PASS — All actions remained in actual patient 2 chart DEMO-0002; baseline absent allergy list recorded before creating allergy 1.
- CFE3-118-AC04: PASS — Fresh supported edit changed Active to Inactive and Unconfirmed to Confirmed at 02:50:36 CST v4. Reopening preserves reaction, Mild severity, source, original author and onset. Prior reviews remain separately dated; edit clears current certification instead of rewriting history.

## CFE3-119 — PASS

Patient 2 assessment remains Documented allergies reviewed 02:49:01 CST; allergy 1 Active unchanged by rejected command.

- CFE3-119-AC01: PASS — Patient 2 Active allergy 1 with Documented allergies assessment at 02:49:01 CST. A single No known allergies submission rejected; fresh return retains original assessment and review timestamp.
- CFE3-119-AC02: PASS — Rejected form retains selected No known allergies and checked provenance confirmation.
- CFE3-119-AC03: PASS — One readable error: The allergy assessment conflicts with the patient's active allergy records. No internal field key or duplicate error.

## CFE3-120 — PASS

Allergy 1 Active/Unconfirmed v3 reviewed 02:49:42 CST. Original review 02:48:47 remains; stale comment not saved.

- CFE3-120-AC01: PASS — Actual old edit page opened at allergy 1 v2. Separate browser tab recorded a new review 02:49:42 CST v3. After one old-form submission, fresh detail retains v3 review, original comments, Active/Unconfirmed and both review events.
- CFE3-120-AC02: PASS — Old-form save rejected with This record changed. Reload before retrying. Stale comment remains only in rejected form and is absent from saved record.

## CFE3-121 — PASS

Patient 2 medication statement 2 Active v1, original author/time 2026-12-22 02:41:18 CST. Signed SOAP 3 baseline preserved for CFE3-124.

- CFE3-121-AC01: PASS — Patient 2 statement 2 reopened at its actual URL. Active v1 retains fictional name, comments, patient-reported source/detail, dose/route/frequency, start date 2026-12-01 and no end date. Original author Synthetic Physician at 2026-12-22 02:41:18 CST; exactly one recorded event.
- CFE3-121-AC02: PASS — Patient 2 medication-order history remains empty and patient MAR shows no tasks. A descriptive history statement did not create an order, dispensing receipt or MAR task.

## CFE3-122 — PASS

Patient 2 medication statement 4 Historical v1; statement 5 Stopped v2. Statement 3 subsequent review/edit is independently recorded under CFE3-123. Existing statements 1 and 2 preserved.

- CFE3-122-AC01: PASS — Separate patient 2 statements 3 Stopped (2026-11-01 to 2026-12-01) and 4 Historical (2025-01-01 to 2025-02-01) persist with comments and documented/family-reported sources. List retains distinct statuses.
- CFE3-122-AC02: PASS — Patient 2 medication orders remain empty after creating stopped/historical statements, stopping a separate current statement and subsequent history review/edit.
- CFE3-122-AC03: PASS — Separate statement 5 created Active v1 at 02:45:57, changed once to Stopped v2 at 02:46:22 CST on the same actual URL. Start date, dose, route, frequency and documented source unchanged; end date 2026-12-22 and synthetic stop comment saved. Exactly one list row, retained creation/update history, no orders or MAR tasks.

## CFE3-123 — PASS

Statement 3 Stopped v3, Not reviewed after correction; original review 02:46:53 remains in audit. Original author/source/date preserved.

- CFE3-123-AC01: PASS — Documented statement 3 baseline v1, author 02:45:07 CST. Review recorded once by Synthetic Physician 02:46:53 v2. Comment corrected once 02:47:06 v3; reopening retains edit and original review event. Expanded audit preserves reviewer 2 and original timestamp; current certification correctly clears after correction.
- CFE3-123-AC02: PASS — After review and edit, patient 2 medication-order history remains empty and MAR contains no tasks. No signing or dispensing workflow was invoked or implicitly created.

## CFE3-124 — PASS

SOAP3 Signedv2 unchanged 00:24:56 CST. Patient2 problem3 Resolvedv2; history5-8 Reviewedv3; allergy1 Inactive/Confirmedv4; medication statements retained. SOAP6 Draftv1 not edited.

- CFE3-124-AC01: PASS — Following baseline of signed SOAP3, patient2 medical histories5-8 each created/edited/reviewed and reopened; allergy1 reviewed at02:48:47 and02:49:42 then changed to Inactive/Confirmedv4; medication statement3 reviewed/editedv3 and5 stoppedv2; problem3 resolvedv2 at02:57:14 with resolution2026-12-22. All authorized changes persisted.
- CFE3-124-AC02: PASS — Reopened patient2 encounter3 signed SOAP3 still v2, authored/created00:24:44, updated/signed00:24:56 CST by Synthetic Physician. All four exact texts match baseline: CFE3-199 fictional billing ownership fixture; no real patient complaint. / Synthetic UI fixture only; no clinical examination performed. / Fictional encounter prepared solely for statement access testing. / Complete the synthetic workflow and prepare a fictional statement; no care instructions. Encounter3 remains Completedv2 at00:25:02.

## Resume and evidence integrity

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. App clock Dec22 about03:04; original run ID retained. No reset/reseed. Current physician.demo at Patient2 allergies. Next127: reconcile nursing fixtures before remaining nursing cases. CFE3-008/009 await inventory closure. No whole-suite or whole-journey PASS.

Current resume authority: fixture_ledger.json. Patient2 new histories5-8 all Reviewedv3; medication statements2-5 saved; allergy1 Inactive/Confirmedv4, allergy2 Active/Unconfirmedv1; problem3 Resolvedv2 and diagnosis5 Secondaryv1. SOAP3 Signedv2 signature00:24:56 and SOAP6 Draftv1 preserved. Patient10/11 new appointments11/12 Arrivedv2 are setup only; do not duplicate. Patient1 Unknown, Patient10 NKA, Patient11 Not reviewed, Patient2 Documented allergies. Exact per-case timestamps and provenance are in immutable attempts.

Prior clinical, financial and patient-request fixtures remain preserved: Patient2 cancellation request6 still Pending, original appointment2 unchanged; no payment, reversal, order, dispense, MAR, message or request submissions repeated in this increment. Prior247 screenshot-loss limitation remains in its immutable attempt. Old remote evidence preserved. All new screenshots saved and inspected. Credentials, databases and setup archives excluded. Evidence-only branch; no merge/deploy. Technical verification remains outside this CUA-only task.
