# CUA checkpoint — 184 closed

164 PASS, 10 FAIL, 10 BLOCKED, 2 IN_PROGRESS, 102 NOT_RUN = 288. Partial, nonsequential coverage; this does not mean every case through251 is complete. Previous verified commit: 7db8da4f0aaa11dbcc3ddaae19cb1c79a10d512c.

This increment closes exactly ten cases: 240–247,249,251 (8 PASS,2 BLOCKED). Frozen suite unchanged; application interaction exclusively CUA.

## CFE3-240 — PASS

Visit 2 Roomed v3 in Room B; Visit 3 Triage v2 unassigned; Visit 1 Provider v4 Room A. No partial losing allocation.

- CFE3-240-AC01: PASS — Two real v2 triage forms selected free ED Room B. Visit 2 won and persisted Roomed v3 with physician.demo at 01:13 CST.
- CFE3-240-AC02: PASS — Held Visit 3 form rejected with 'The selected record is unavailable.' Fresh GET retained Triage v2, Demo C, no room and Unassigned clinician.
- CFE3-240-AC03: PASS — ED board showed Visit 2 alone in Room B, Visit 1 alone in Room A, and Visit 3 unassigned. Reopened Visit 3 history retained only arrival/triage and its room chooser had no available rooms.

## CFE3-241 — BLOCKED

Visit 1 Observation v5 Room A; Visit 2 remains Roomed v3 Room B. Invalid out-of-order submission remains unverified.

- CFE3-241-AC01: PASS — Visit 1 Provider v4 advanced once to Observation v5. Reopened history retained physician.demo at 01:17 CST and Provider -> Observation.
- CFE3-241-AC02: UNVERIFIED — Separate Visit 2 Roomed v3 exposed only Begin provider review, so an out-of-order observation/disposition could not be selected through its actual controls. A missing-confirmation attempt was stopped by browser validation and is not counted as an invalid-transition test. No DOM/request manipulation was used.
- CFE3-241-AC03: PASS — Observed graph: Roomed offers Begin provider review; Provider offers observation/discharge; Observation offers discharge. Visit 2 remained Roomed v3.

## CFE3-242 — PASS

Visit 1 Discharged v6 at 01:18; Room A available; no new stay. Visit 3 Triage v2 remains unmodified, with Room A selected only locally.

- CFE3-242-AC01: PASS — Visit 1 persisted Discharged v6 with fictional disposition, physician.demo and 01:18 CST event after reopening.
- CFE3-242-AC02: PASS — ED board showed released room. Nurse's independent Visit 3 room picker offered Room A again (selected for inspection only, no submit).
- CFE3-242-AC03: PASS — All-stays list before and after contained only Stay 1 Demo03 discharged, Stay 2 Demo04 and Stay 3 Demo06 admitted. No Demo07 inpatient stay was created.

## CFE3-243 — PASS

Visit 2 Admitted v5, Room B released. Stay 4 Demo08 Admitted v1 Bed A attending physician.demo at 01:19. Beds D/E remain available.

- CFE3-243-AC01: PASS — Visit 2 provider-reviewed v4 admitted exactly once to Bed A; all-stays list showed one new Stay 4 for Demo08, Admitted v1 with attending physician.demo. Capacity now 2/5 available, A/B/C occupied.
- CFE3-243-AC02: PASS — Reopened ED Visit 2 Admitted v5 at 01:19 CST; history records hospital.demo Provider -> Admitted; ED board room is Unassigned or released.
- CFE3-243-AC03: PASS — ED visit links directly to Inpatient Stay 4; both identify Demo08 Synthetic / DEMO-0008. Stay attending retained the assigned ED physician; no separate attending selector was exposed on admission form.

## CFE3-244 — BLOCKED

Visit 3 Provider v4 Room A unchanged by denied admission. Request 3 Admitted, Stay 5 Demo05 Admitted v1 Bed D. Only Bed E remains available. Independent-session variant still unverified.

- CFE3-244-AC01: PASS — Actual held Visit 3 admission form lost Bed D after Request 3 won in another tab. Safe unavailable error; fresh Visit 3 retained Provider v4, Room A, physician.demo and prior history.
- CFE3-244-AC02: UNVERIFIED — No partial stay or false ED admission was visible in the performed sequential two-form check: list contained Stay 5 Demo05 and prior 1-4, not Demo09. However the frozen step specifies a second authorized session; both actual tabs shared hospital.demo authentication, so independent-session variant was not established. This partial check is not promoted to complete PASS.
- CFE3-244-AC03: PASS — Winning Stay 5 persisted Admitted v1 at 01:21 CST, Demo05, physician.demo, Bed D after losing ED submission.

## CFE3-245 — PASS

Patient1 encounter4 Completedv2; SOAP4Signedv2 01:24:03. Lab f94e6412...Fulfilledv8 Finalr1unreviewed/unreleased; medication2d015226...Signedv2 Approvedreviewv3 dispensed6. Appointment7Arrivedv2 unchanged.

- CFE3-245-AC01: PASS — Encounter 4 completed v2 at 01:24:10. Afterwards nurse collection 01:25:13, lab receipt 01:25:44 and Final r1 publication 24.50 demo-U at 01:26:33 succeeded. Pharmacy claim 01:27:04, approval 01:27:17 and single 6-unit dispense 01:27:30 succeeded while context remained Completed.
- CFE3-245-AC02: PASS — SOAP4 remained Signed v2, created01:23:51/updated-and-signed01:24:03, all four exact CFE3-245 S/O/A/P texts unchanged. Encounter remained Completed v2 at01:24:10. Appointment7 remained Arrived v2, Dec22 11:00-11:30, history only booking Dec21 23:55:23 and check-in Dec22 00:27:06.

## CFE3-246 — PASS

Encounter 5 In progress v1; SOAP 5 Signed v2 unchanged. Medication 752b5506 Signed v2, pharmacy Approved review v3, six units dispensed once. MAR task 4 Administered v2 with v1 preserved.

- CFE3-246-AC01: PASS — Prepared eligible active encounter 5, signed order 752b5506-d6db-4c38-a18f-0072c30a5c96, one six-unit receipt at 01:35:42 CST and MAR task 4. Original Administered v1 (event 01:36:04, recorded 01:36:13) remains as Superseded record after one documentation correction v2 at 01:36:31, with reason and corrected notes visible after reopening. Quantity/event time unchanged; no duplicate administration.
- CFE3-246-AC02: PASS — SOAP 5 remains Signed read-only v2; created 2026-12-22 01:34:28 CST, updated/signed 01:34:40 by physician.demo. All four exact CFE3-246 sections unchanged after MAR correction. Encounter 5 still In progress v1 started 01:31:13.

## CFE3-247 — PASS

Stay 6 Discharged v4; beds E/F free. Encounter 5 In progress v1 and SOAP 5 Signed v2 unchanged.

- CFE3-247-AC01: PASS — Tagged admission request 6 created stay 6 on bed E at 01:37 CST. Hospital transferred E to new bed F once at 01:38 (v2), physician documented discharge plan (v3), Hospital discharged once (v4), bed Released. Reopened history preserves admission, transfer, plan and discharge actors/reasons. Current-state screenshots were recovered read-only following evidence-store reset; no action repeated.
- CFE3-247-AC02: PASS — Admitted baseline was observed before transfer: encounter 5 In progress v1 started 01:31:13, SOAP 5 Signed read-only v2 created 01:34:28 and signed/updated 01:34:40 CST. After discharge all IDs, timestamps and four CFE3-246 sections remain identical. Original admitted-baseline screenshot bytes were lost on evidence-store reset; surviving pre-admission SOAP baseline and recovered post-discharge screenshots corroborate live DOM comparison.

## CFE3-249 — PASS

Order f94e6412-0359-46fc-8d6b-3caf446cb5b0 Fulfilled; current Corrected r2 24.60 published 2026-12-22 01:42:35 CST, explicitly patient-released. Physician review remains required; only r1 acknowledged. Specimen attempt1 unchanged.

- CFE3-249-AC01: PASS — Physician acknowledged r1 at 01:40:45 CST and explicitly released it; patient saw Final 24.50 demo-U. Lab created correction r2 at 01:42:07 and published Corrected 24.60 at 01:42:35. Before a separate patient release, portal showed No reports have been released, with no r2 data. After explicit r2 release, patient list shows Corrected 24.60 only.
- CFE3-249-AC02: PASS — Original r1 moved to Historical revision in staff history; patient results did not present obsolete 24.50 as current after r2 publication. Before release no report displayed; after release only current Corrected 24.60 displayed at /portal/results/4/.
- CFE3-249-AC03: PASS — Only r1 acknowledgement remains at 01:40:45 under assignment 1. r2 publication required a fresh review, and explicit patient release of r2 did not acknowledge it: physician page still says Current report review required and offers Acknowledge current publication. No r2 acknowledgement was submitted.

## CFE3-251 — PASS

Request 5 Approved; appointment 9 Arrived v2; encounter 5 In progress v1, started 2026-12-22 01:31:13 CST. Threads 1/2 unchanged.

- CFE3-251-AC01: PASS — Request 5 for Demo01/DEMO-0001 and physician.demo was approved at 01:30:36 CST on 2026-12-22 into appointment 9 (16:00-16:30). Front desk checked it in at 01:30:52. Assigned physician worklist showed the arrived appointment and started encounter 5 at 01:31:13, In progress v1; reopened encounter preserves patient, physician and check-in provenance.
- CFE3-251-AC02: PASS — One approval produced appointment 9; schedule increased from three entries to four with one matching slot. One encounter-start confirmation produced encounter 5. Reopening appointment 9 and its Open encounter link returned that same encounter, without another submission.
- CFE3-251-AC03: PASS — Original threads 1 and 2 still each contain their original patient/physician pair, exact text and Dec 21 23:41-23:43 CST timestamps, under Demo01 and physician.demo. No replies were submitted.

## Resume and evidence integrity

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. App clock Dec22 about01:44; original Dec21 run ID retained. No reset/reseed. Current browser patient1.demo laboratory results, Corrected24.60. Next CFE3-248: record current specimen/order baseline before a new correction. Do not repeat already-saved request approval, check-in, encounter start, drug signing/dispensing, MAR administration/correction, inpatient admission/transfer/discharge or lab publication/release.

Current resume authority: fixture_ledger.json. Encounter5 In progressv1 and SOAP5 Signedv2 preserved. Stay6 Dischargedv4; E/F free. EDVisit1 Dischargedv6, Visit2 Admittedv5 with Stay4BedA, Visit3 Providerv4RoomA without stay. B/C/D occupied by Stays2/3/5. Lab f94e6412 r2 patient-released, physician review still required; r1 acknowledgement preserved. Prior imaging, billing and medication fixtures remain unless an explicit newer ledger entry states otherwise. CFE3-008/009 await inventory closure; earlier gaps remain NOT_RUN. No whole-suite or whole-journey PASS.

One evidence-store reset during CFE3-247 lost five unsaved screenshots. Application writes had already persisted. No write was replayed: current history/encounter/note screenshots were recovered by read-only navigation and are explicitly named recovered. Surviving pre-admission SOAP baseline from246 supplements the observed admitted baseline; this limitation is recorded in the attempt. All other new screenshots were saved and inspected. Old remote blobs are retained even if unavailable locally. Credential files, passwords, databases and setup archives excluded. Evidence-only branch; no merge/deploy.
