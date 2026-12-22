# CareFlow EHR 288 CUA checkpoint 005

Run: cfe3-20261221-local-a  
Instance: cfe3-local-c17488af629b  
Source: f7e171e0f25606b3635aae36fde1102493d68789  
URL: http://127.0.0.1:8015/  
Timezone: America/Chicago  
Saved: 2026-12-21T18:13:31.732630-06:00

68 closed: 57 PASS, 5 FAIL, 6 BLOCKED; 2 IN_PROGRESS and 218 NOT_RUN. Total 288. This is a partial checkpoint, not a completed evaluation.

## Original-state reconciliation

060 PASS: the interrupted stale-form Save was not repeated. Fresh protected access required sign-in. Read-only comparison confirmed patient42 remains v2 with phone202-555-0116 and the original registration/update events. Cached Back-history was distinguished from fresh access.

## Since checkpoint 004

075 PASS: missing synthetic consent rejected while retaining input; explicit consent correction created patient51 once.
077 PASS: patient31 booking created appointment4 once. 081 PASS: overlapping different-patient booking rejected on final confirmation; original appointment unchanged.
085 FAIL: reschedule persisted v2, but visible history omits the prior 18:30-19:00 interval. The new interval is 19:30-20:00 CST.
087 PASS: cancellation requires a reason; appointment4 retained Cancelled v3. 088 PASS: a distinct appointment5 used the freed 19:30-20:00 slot; both records remain.
089 PASS: appointment5 Arrived v2, checked in by FrontDesk at17:17:05 CST; physician chart contains no automatically generated encounter or clinical note.
076 FAIL: overview/history/nursing links preserve patient31. Clicking Encounters scrolls the name/MRN banner outside the normal viewport, violating persistent visible identity. Directory View Patient still returns the correct record.

## Retained failures and blockers

FAIL003: narrow directory horizontal scrolling hides both patient name and MRN. FAIL026/031: common password inputs accepted in public signup. New failures are076 and085.
BLOCKED042/044/045/046/048: required second genuine Administrator or special fixtures unavailable. BLOCKED072: no legitimate truly empty directory fixture; no-match search and Clear subchecks passed. No database reset or fabricated empty scope was used.
008 report readability and009 full screen notice inventory remain IN_PROGRESS. Connected journeys remain incomplete; A-02 has a visible history defect, and084 boundary branch remains pending.

## Resume safely

Continue the SAME instance/database. Main clinical fixture: patient31 Synthetic Visitor, MRN PORTAL-B9E0754E074A46199970, portal alias cfe.c174a.011, assigned physician.demo. Appointment4 Cancelledv3; appointment5 Arrivedv2. Keep patient42 as A-01 demographic fixturev2. Patient51 and registration fixtures43-50 remainv1.
Next125/126 nursing before095 encounter start. The user interrupted the nurse sign-in call; inspect the current page before retrying login. No nursing/encounter submission was initiated, and no clinical write outcome is uncertain. Consult case-level ledger before any write and preserve historical records. Only planned negative/replay cases may deliberately retry.

324 original JPEG screenshots, per-criterion outcomes, immutable attempts, fixture/journey ledgers and checksums are included. Historical corrections/tool-context evidence are retained with their original meaning. Application verdicts came only from CUA; local validation checks report structure and evidence files, not application behavior. Credentials, databases, temporary artifacts and caches are excluded. No GitHub upload was performed.
