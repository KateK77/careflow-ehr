# CUA checkpoint — 264 closed

226 PASS, 12 FAIL, 26 BLOCKED, 2 IN_PROGRESS and 22 NOT_RUN = 288 frozen cases. Closed includes blockers and does not mean every criterion was verified. Overall pass coverage: 78.47% (226/288). Conclusive pass rate: 94.96% (226/238).

This checkpoint adds ten PASS cases: 078, 079, 080, 082, 083, 084, 086, 090, 091 and 092. Fifty original inspected screenshots were added, for 1,330 total JPEG screenshots. All application actions used connected Chrome CUA. No frozen test was changed or regenerated.

## Evidence continuity

The executor went offline while saving the latest images. Thirty-five retained captures and exact observations were immediately committed at `0163b524378b2e242efb49446ed6ec135fd2b473`; all 2,486 prior files were verified unchanged. The remaining fifteen captures and canonical results were then prepared directly through the authorized GitHub connector. Recovery metadata explicitly distinguishes archive reconstruction timestamps from application event times; unavailable exact local start timestamps are null. No successful application command was replayed to recreate evidence.

The preceding complete report remains in [checkpoint 254 history](https://github.com/KateK77/careflow-ehr/blob/c687b0a2747ec2b1bcb0ff96143cb6285d10c7db/docs/testing/cua288-v3/runs/cfe3-20261221-local-a/CHECKPOINT_REPORT.md). Earlier failures, blockers, attempts and the CFE3-247 missing-original-image limitation remain unchanged.

## Per-case results

### CFE3-078 — PASS

Optional search is separate from required booking data

- **CFE3-078-AC01 — PASS**: Empty optional search did not prevent reviewing Demo12 / physician.demo / Dec22 17:30 CST / 30 minutes; Back to editing preserved fields without creation.
- **CFE3-078-AC02 — PASS**: Optional filter is a separate disclosure above the required Appointment details form; Patient, Physician, clinic-local start and Review appointment are separately labelled.

### CFE3-079 — PASS

Required booking data validation

- **CFE3-079-AC01 — PASS**: Missing patient and physician each produced native Please select an item in the list; blank datetime-local required input produced Please fill out this field. Values were restored between individual checks.
- **CFE3-079-AC02 — PASS**: Invalid Review submissions never reached confirmation. All-physician Dec22 schedule still listed the original eight bookings and no Demo12/CFE3-078 booking.

### CFE3-080 — PASS

Invalid date and duration

- **CFE3-080-AC01 — PASS**: 0 and -5 rejected with minimum 5 message; 245 rejected with maximum 240 message. Native segmented datetime-local widget restricts free-form malformed strings, so conditional malformed-text branch is not applicable. Empty date rejection was separately observed. No invalid calendar entry.
- **CFE3-080-AC02 — PASS**: Used actual visible control bounds min5/max240/step5 and America/Chicago displayed timezone. No future-only, working-hour or buffer rule was invented.

### CFE3-082 — PASS

Nonoverlapping interval boundary

- **CFE3-082-AC01 — PASS**: Appointment14 for Demo12 persisted Scheduled v1 at17:30–18:00 CST, same physician as appointment10 ending exactly17:30. Both intervals inspected; adjacency accepted.
- **CFE3-082-AC02 — PASS**: No buffer is documented in frozen scheduling requirement or exposed booking/review UI. Recorded no published buffer and used actual30-minute duration.

### CFE3-083 — PASS

Same time across different physicians

- **CFE3-083-AC01 — PASS**: Two authorized physician slots independently persisted: appointment15 Demo13/cfe.c174a.029.phys and16 Demo14/physician.demo, both Dec23 09:00–09:30 CST. Each filtered agenda showed its own booking;16 refreshed and15 reopened.
- **CFE3-083-AC02 — PASS**: Second physician booking was accepted despite identical interval, with no unintended global conflict. Separate patients and distinct physician identities confirmed through selected form and agenda.

### CFE3-084 — PASS

Review cancellation and correction

- **CFE3-084-AC01 — PASS**: Initial review of Demo13/physician.demo08:00 created no booking: separately opened Dec23 all-physician agenda stillshowed0.
- **CFE3-084-AC02 — PASS**: Changed physician to cfe.c174a.029.phys and start to09:00 before second review. One confirm created15; refreshed record Scheduledv1 retains only revised physician/start and single booking audit04:54:11.

### CFE3-086 — PASS

Conflicting reschedule preserves original slot

- **CFE3-086-AC01 — PASS**: Confirmation rejected: The physician is unavailable during this interval. Choose another time.
- **CFE3-086-AC02 — PASS**: Reopened14 stillScheduledv1 at17:30–18:00, original booking04:51:26 and no reschedule audit.
- **CFE3-086-AC03 — PASS**: Appointment10 unchanged Arrivedv2 Demo02/physician.demo17:00–17:30, check-in02:13:46 and booking02:13:32.

### CFE3-090 — PASS

Repeated check-in is not a duplicate arrival

- **CFE3-090-AC01 — PASS**: Old arrival form rejected after A: This appointment changed. Reload before retrying. Final status Arrivedv3; no repeat action on fresh page.
- **CFE3-090-AC02 — PASS**: Reloaded history has exactly one Patient checked in event04:53:27 and unchanged reschedule/booking. Owning physician still sees Start encounter; Demo12 chart explicitly has no encounters recorded within authorized scope.

### CFE3-091 — PASS

Stale arrival after cancellation is rejected

- **CFE3-091-AC01 — PASS**: After current15 was cancelled, genuine v2 Mark Arrived form returned changed/reload warning. Appointment remains Cancelledv3, not checked in.
- **CFE3-091-AC02 — PASS**: Reopened history retains cancellation04:59:33 byFrontDesk and reason CFE3-091 synthetic cancellation; old arrival form must not revive appointment. Previous reschedule04:59:14 and original booking04:54:11 preserved. No arrival event.

### CFE3-092 — PASS

Stale reschedule cannot overwrite later edit

- **CFE3-092-AC01 — PASS**: Both genuine old forms reviewed before mutation; after Aconfirmed, Bconfirmation rejected: This appointment changed or can no longer be rescheduled. Reload before retrying.
- **CFE3-092-AC02 — PASS**: Reloaded14 Scheduledv2 retains winning18:00–18:30 and exactlyone reschedule04:52:58 plus originalbooking04:51:26; no19:00overwrite.

## Safe continuation

Instance `cfe3-local-c17488af629b`; source `f7e171e0f25606b3635aae36fde1102493d68789`; `http://127.0.0.1:8015/`; America/Chicago. Current role physician.demo, Demo12 chart. Browser uses normal desktop viewport.

- Appointment14: Arrivedv3, Demo12/physician.demo, Dec22 18:00–18:30. Exactly one arrival04:53:27; no downstream encounter. Preserve for eligible encounter-start test097.
- Appointment15: Cancelledv3, Demo13/cfe.c174a.029.phys, Dec22 09:00–09:30. Cancellation04:59:33 with original reason/history retained. Earlier Dec23 same-time cross-physician observations preceded explicit same-day setup.
- Appointment16: Scheduledv1, Demo14/physician.demo, Dec23 09:00–09:30; created04:58:10. Do not book again.
- Appointment10 remained Arrivedv2, Demo02, Dec22 17:00–17:30, check-in02:13:46, during conflict checks. Existing SOAP6 Draftv1, SOAP5 Signedv2, medication f8bebadc Draftv1, MAR and financial records were not edited in this batch.

Remaining NOT_RUN: CFE3-061, CFE3-062, CFE3-093, CFE3-094, CFE3-096, CFE3-097, CFE3-098, CFE3-189, CFE3-261, CFE3-268, CFE3-271, CFE3-273, CFE3-274, CFE3-276, CFE3-280, CFE3-281, CFE3-282, CFE3-283, CFE3-284, CFE3-285, CFE3-287, CFE3-288. CFE3-008/009 await final inventory. Continue from CFE3-093 and preserve all completed records. Whole journeys are not declared complete from these individual passes. No uncertain commits remain. Only the evaluation branch is updated; no merge or deployment. Credentials, databases and setup archives are excluded.
