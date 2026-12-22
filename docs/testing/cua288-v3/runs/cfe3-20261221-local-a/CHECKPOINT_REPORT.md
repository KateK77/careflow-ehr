# CUA checkpoint — 204 closed

179 PASS, 11 FAIL, 14 BLOCKED, 2 IN_PROGRESS, 82 NOT_RUN = 288. Partial, nonsequential coverage. Closed means PASS/FAIL/BLOCKED, not all successfully verified. Overall pass coverage 179/288 (62.15%); conclusive pass rate 179/190 (94.21%). Previous verified archive commit: 6193dfa6636baba9024008034326998fb5cff7bb.

This increment closes exactly ten cases:252,254,255,256,257,266,267,277,278,279 (6 PASS,1 FAIL,3 BLOCKED). Frozen suite unchanged. Application interaction exclusively CUA.

## CFE3-252 — PASS

Statement1 remainsReleasedv4 total1.00; sevenledgerrows withnewSYN-C174A-252-REV70c at02:17CST; payer/combined0.94,patient0. Claim1Approvedv7 andAppeal1v3 unchanged. patient1.demo signedin.

- CFE3-252-AC01: PASS — One70-cent payer reversal SYN-C174A-252-REV of original207-C increased payer/combinedoutstanding from0.24 to0.94. The released patient ledger shows0.94; patientresponsibility remains0.00 under approvedclaim allocation, so the statement's patientbalance correctly remains0.00.
- CFE3-252-AC02: PASS — Released patient paymenthistory contains allsevenentries: new70-cent reversal plus original70-centpayment and allfiveother priorentries. Supported portal columns areSource/Entry/Amount/Recorded; no staff-onlyreference/recorder visibility is assumed. Existing208 defect about missing explicit original-payment linkage/reason remains unchanged.
- CFE3-252-AC03: PASS — Statement1 retains originaltwo finalizedlines qty2x0.20 and2x0.30 total1.00, originalrelease00:03. Claim1 staysApprovedv7 coverage revision3,total1.00, payer1/patient0, priorDeniedv4 and Appeal1Denied-overturnedv3 withoriginalreason/history intact.

## CFE3-254 — PASS

Patient2demographicsv3; appointment10Arrivedv2; Encounter6Inprogressv1; SOAP Draftv1 created02:14:24 remainsunsigned. Statement3Releasedv3 total1.00 onepaymentSYN-C174A-254-PAY10c, balance0.90. Currentphysician.demo.

- CFE3-254-AC01: PASS — Four tagged records persisted after explicit logout and new browser-tab authenticated sessions: patient2 demographicv3 phone202-555-0154/addressCFE3-254; appointment10 Dec22 17:00-17:30 Arrivedv2 with booking/checkin history; Encounter6 SOAP Draftv1 created/updated02:14:24 with all four exact tagged sections and creation history; statement3 single10-cent payment SYN-C174A-254-PAY bybilling.demo at02:15, patient/combinedbalance0.90. No duplicate record or extra version appeared.
- CFE3-254-AC02: PASS — This was browser-only persistence across explicit sign-out and new login/page sessions within the connected Chrome profile. The server/database were not restarted; no server-restart durability or separate OS/browser-profile claim is made.

## CFE3-255 — PASS

No successful fixture write: appointment10 Arrived v2/day count5; stay4 BedA Admitted v1; statement1 Released v4/seven entries/balance$0.94.

- CFE3-255-AC01: PASS — Three invalid UI commands produced no visible success artifact: overlapping appointment Dec22 17:00 physician.demo denied with unavailable-interval error, day schedule remained five appointments and appointment10 retained two original events/v2; stay4 transfer without destination returned selected-record-unavailable and freshly reopened stay retained BedA/v1 and only admission event; 95-cent payer payment against $0.94 balance rejected, statement1 remained seven ledger entries/$0.94 and Released v4. No tagged CFE3-255 appointment, movement or payment appeared.
- CFE3-255-AC02: PASS — Only unintended successful appointment/movement/payment artifacts were treated as failures. Legitimate failed-attempt/security logging is allowed; no claim is made that such internal logs are absent. Error-state transfer page was reloaded once while inspecting, then reopened via dashboard; no successful transfer or version change occurred.
- CFE3-255-AC03: PASS — Internal database rollback is explicitly UNVERIFIED and outside CUA scope. PASS applies to the observed UI outcomes, not hidden transaction internals.

## CFE3-256 — FAIL

All existing objects unchanged: lab current r3, medication 752b5506 Signed v2/review v3, statement 1 seven ledger entries and combined balance $0.94.

- CFE3-256-AC01: FAIL — Read-only reconciliation confirmed FrontDesk registration/update of CUA-C174A-070, appointment 7 arrival, lab.demo publication of f94e6412 revision 3, pharmacist.demo dispense of 752b5506 and billing.demo reversal SYN-C174A-252-REV with matching actors/actions/local times/context. However the billing history exposes no original-payment linkage or entered reversal reason; the required reason cannot be audited in the available UI. This reproduces the existing CFE3-208 visibility defect without another reversal.
- CFE3-256-AC02: UNVERIFIED — Expanded medication versions 1 and 2 retain dose, route, frequency, duration, quantity, catalog revision and instructions; laboratory report revisions 1/2/3 retain distinct values and correction reasons. Complete historical payloads for registration, appointment and billing are not exposed in these views, so preservation of their inaccessible fields is UNVERIFIED; labels alone are not treated as proof.
- CFE3-256-AC03: PASS — Unavailable historical payload fields and the absent reversal reason/link are explicitly identified above; no database/API inspection or silent PASS inference was used.

## CFE3-257 — PASS

All fixtures unchanged; SOAP6 Draft v1, encounter6 In progress v1. Timestamp observations agree with America/Chicago.

- CFE3-257-AC01: PASS — Configured America/Chicago matches CST in appointment, nursing, lab and hospital UI. Appointment 7 booking Dec21 23:55:23 and arrival Dec22 00:27:06 retain the midnight date boundary; its scheduled time is Dec22 11:00. Ledger records Dec22 12:15–12:22 a.m. and 2:17 a.m. consistent with recorded local execution times, although its display omits a timezone suffix. No cross-module UTC/local date shift observed.
- CFE3-257-AC02: PASS — Nursing observation 22:57:00 is distinguished from recorded 22:57:39 and corrected 22:58:06 on Dec21. Lab collection observed 01:25:13 differs from audit collection action 01:25:26; report entered/published times are separate (r3 01:48:36/01:48:55). Hospital admission/transfer/discharge events and ledger Recorded column identify action times.
- CFE3-257-AC03: PASS — Patient2 encounter6 displays no rooming assessment and no vital-sign observations, without inferred observation times; real encounter and draft-note times remain separately identified. Internal timestamp storage is outside CUA scope and not claimed verified.

## CFE3-266 — BLOCKED

Diagnoses unchanged: #4 Primary v3, #3 Secondary v2. No diagnosis write.

- CFE3-266-AC01: UNVERIFIED — Owner physician.demo exposes actual create/edit forms for encounter5. Nurse receives 403 Forbidden at both observed create/edit URLs; FrontDesk receives Permission required at both, with no action form. Required other-physician variant remains UNVERIFIED because the approved secondary physician credentials are not available; no guessed password/reset was attempted.
- CFE3-266-AC02: UNVERIFIED — Executed Nurse/FrontDesk denials disclose no diagnosis content. Owner reopens diagnosis4 Primary v3 and diagnosis3 Secondary v2, same labels/comments/codes, unlinked problem and original history times. No visible record change occurred. Full all-role criterion remains UNVERIFIED pending Physician B.

## CFE3-267 — BLOCKED

No new orders, signatures or submissions; encounter6 SOAP6 Draft v1 preserved.

- CFE3-267-AC01: UNVERIFIED — Owner physician.demo can open three distinct encounter6 authoring forms: laboratory catalog SYN-C174A-141 r1, medication SYN-C174A-163 r2 and imaging SYN-C174A-211 r4. No forms were submitted and no sign/submit fixture was manufactured while the required Physician B login is unavailable. All three B-denial variants remain UNVERIFIED.
- CFE3-267-AC02: UNVERIFIED — Distinct owner authoring evidence is recorded separately for all three domains; it is not interpreted as proof of another physician's authorization. Broad chart read vs restricted authoring behavior for Physician B remains UNVERIFIED. No password guess/reset or hidden-state check was used.

## CFE3-277 — BLOCKED

Patient2 history statement1 v1 Historical recorded Dec22 02:34:13 CST. Patient1 orders unchanged; no prescribing/dispensing action.

- CFE3-277-AC01: PASS — Patient1 portal list contains six existing signed/cancelled orders whose names, dose 2 demo units and pharmacy states match authorized staff order history: three dispensed, one approved, one rejected, one cancelled. Unsigned draft f8bebadc is excluded. Patient2 has one newly recorded distinct patient-reported Historical statement at staff history1 v1 and its matching portal row; no orders fabricated. Staff-only order/audit fields were not assumed patient-visible.
- CFE3-277-AC02: UNVERIFIED — List-level isolation observed: Patient1 does not see Patient2 CFE3-277 history, and Patient2 does not see Patient1 six orders. Both accounts use /portal/medications/ with no medication detail links or patient-specific detail route exposed. Required direct foreign patient-detail check remains UNVERIFIED; no guessed URL/generic 404 substituted as authorization proof.

## CFE3-278 — PASS

New thread3 contains one patient1.demo message at Dec22 02:26 CST to physician.demo. Existing thread1 has three messages and thread2 remains in same Patient1 owner list.

- CFE3-278-AC01: PASS — Before submission, C-33 documented authorized-physician messaging without treating-only thread-read restriction. Patient UI further states recipients come from existing appointment history and offers only physician.demo for Patient1. Sent one tagged fictional message to that option; thread3 persists with Patient1 owner and physician.demo clinician, whose staff page exposes reply authority. No unrelated physician-only restriction was invented.
- CFE3-278-AC02: PASS — BillingStaff is outside documented clinical communication scope. It receives This page is unavailable for both existing thread1 and actual observed new staff thread3 URL, with no messages/reply form. Owner physician reopens: thread3 still one patient message and same owner/clinician; thread1 still original three messages. No unauthorized reply was offered or attempted. Threads1/2 both belong to Patient1 per actual owner list (earlier working summary calling thread2 Patient2 was corrected).

## CFE3-279 — PASS

Request6 Pending, one Submitted event, appointment2 still Scheduled. Patient1 original requests1–5 unchanged.

- CFE3-279-AC01: PASS — Patient2 own reschedule/cancel forms offer only its Scheduled Dec21 16:48 appointment2. Created pending cancellation request6 as an independent foreign fixture and captured actual detail URL. Patient1 receives This page is unavailable at request6; the same observed reschedule/cancel entry URLs expose empty appointment selectors, never Patient2's appointment. No genuine foreign-target action is offered, so none was forced.
- CFE3-279-AC02: PASS — Patient1 list retains its five existing Approved requests and its own new-request form is usable with clinician/time/duration/reason controls. Reauthenticated Patient2 list has exactly its one Pending request6; detail retains one Submitted event by patient2.demo at 02:35 CST and target appointment remains Scheduled. No foreign request, approval, cancellation or scheduling change occurred.

## Resume and evidence integrity

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. App clock Dec22 about02:37; original run ID retained. No reset/reseed. Current patient2.demo at request6. Next121 begins remaining history cases after baseline reconciliation. CFE3-008/009 await inventory closure. No whole-suite or whole-journey PASS.

Current resume authority: fixture_ledger.json. Patient2 demographicv3, appointment10 Arrivedv2/Dec22 17:00–17:30, encounter6 Inprogressv1, SOAP6 Draftv1 remain from254. Statement3 has one10-cent SYN-C174A-254-PAY, balance$0.90. Statement1 has seven entries after one70-cent SYN-C174A-252-REV, balance$0.94; do not repeat payment/reversal. Claim1 Approvedv7 and statement1 Releasedv4 unchanged. Invalid255 actions created no visible booking/movement/payment. Patient1 encounter5 SOAP5 Signedv2 and diagnoses3 Secondaryv2/4 Primaryv3 unchanged.

New thread3 contains one patient message, Patient2 medication-history statement1 Historicalv1 is saved, and Patient2 cancellation request6 is Pending with appointment2 still Scheduled. Do not resend, recreate or approve these fixtures. Labf94e currentCorrectedr3/unreleased/reviewrequired and imaging3 Correctedr3/reviewed remain unchanged. CFE3-256 FAIL reflects reversal reason/original-payment linkage not exposed, consistent with prior208; inaccessible payload fields are explicitUNVERIFIED. CFE3-266/267 BLOCKED_AUTH require an existing secondary physician credential, never a password reset. CFE3-277 BLOCKED_EVIDENCE requires an actual patient medication detail route; list-level isolation was observed but no URL was invented.

Prior247 screenshot-loss limitation remains in its immutable attempt; old remote evidence is preserved. All new screenshots were saved and inspected. Credentials, databases and setup archives excluded. Evidence-only branch; no merge/deploy. Technical verification remains outside this CUA-only task.
