# CUA checkpoint — 124 closed

109 PASS, 7 FAIL, 8 BLOCKED, 2 IN_PROGRESS, 162 NOT_RUN = 288. Partial evaluation. 528 screenshots, including 47 new images. Previous verified checkpoint: 74f9901b7065117ae3338ed343218cdb08a64538.

This ten-case increment: CFE3-167,170,174,183,184,185,186,187,188 PASS; CFE3-176 BLOCKED_EVIDENCE. All existing results and images remain preserved. Evidence is committed every 10 newly closed cases, with per-case local persistence.

- 167: dedicated r1 draft remains Draftv1 after r1 retirement/r2 activation. The held old signing form was rejected by CSRF after switching roles; that generic error alone is not catalog evidence. A current-session signing review of the same unchanged obsolete-r1 snapshot was separately rejected: Select an active revision before signing. New r2 remained Active and no signature appeared.
- 170: held pre-claim cancellation was rejected by CSRF after role switching. A separate current-session cancellation of the same claimed/approved order was rejected with the actual rule: A claimed order must remain available for pharmacy review. Original signature and Approvedreviewv2 remained. Exact simultaneous cross-account stale-form business validation was not isolated from session rotation; the business boundary was directly observed on the fresh form.
- 174: empty required rejection Reason blocked in native form validation. Rejection with reason and approval on a separate order persisted with pharmacist actor/time. Approval UI has no Reason field; its conditional missing-reason step is documented accordingly. Neither order dispensed.
- 176 BLOCKED: observed approved-order dispense route, but no actual dispense links for rejected/cancelled objects. Frozen case forbids guessed-route denial as passing evidence. Their unchanged no-dispense states were recorded; direct-route denial remains UNVERIFIED.
- 183/184: patient1 threads1/2 each contain one patient message and one physician reply. Explicit Mark as read clears only that recipient's chosen thread; opening alone does not mark read. Other thread retains Unread until explicitly marked.
- 185: patient2 visiting patient1's actual thread URL receives only This page is unavailable, without message or reply disclosure. Owner history unchanged.
- 186: genuine same-session obsolete reply form rejected with This record changed. Reload before trying again. Earlier patient entry and single winning physician reply persist; distinct stale replyB absent. The error lies below the screenshot viewport and is preserved in the accompanying actual browser DOM artifact; screenshot is not misrepresented as showing the error.
- 187/188: request1 initially Pending with no booking. Empty Dec22 schedule checked, then staff approved once. Exactly one appointment6 Scheduledv1 Dec22 09:00-09:30CST was created at23:46:15; request/booking history retains actor and linkage. Portal distinguishes Approved request and Scheduled appointment.

## Environment and resumption

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. No resets, reseeding, code/database edits, application API or SQL. Existing patient31 SOAP1 Signedv4 and medicationcbff02d0 plus patient1 ae3449ff dispense/MAR records were not resubmitted. Resume snapshot confirms prior dispensing history; later clinical fixtures remain unchanged by this increment.

Current catalog r2Active/r1Inactive. Preserve stale draftf8bebadc v1; approveda9f9df7e and rejectedadf88e75 both Signedv2/reviewv2, undispensed. Original cancellede9a57e3a v3 unchanged. Threads1/2 read, two entries each. Request1 Approved, appointment6 Scheduledv1. No uncertain committed action.

Next179 can inspect patient1 own portal states.172 remains NOT_RUN: original approved second pharmacist exists but its private credential provenance was not recovered from the saved record or prior context; no guesses/resets/new duplicate account.180-182 need a same-patient published result fixture with a usable bound login. Existing patient31 reportr2 is preserved, but that custom portal account credential provenance is also unavailable. These cases have not been declared passing or silently skipped. CFE3-008/009 remain IN_PROGRESS for inventory closure. Full-suite/full-journey PASS is not claimed.

## Evidence integrity

All new images were visually inspected and decoded. Transient partial/lagged viewport captures were discarded; final message list recaptured full-page. Every criterion path resolves locally or to a verified historical GitHub blob. Original frozen288 definitions remain byte-identical. Git base tree preserves history even when older images are not materialized in this scratch workspace. Credentials, databases and setup archives excluded. Only evaluation artifacts changed.
