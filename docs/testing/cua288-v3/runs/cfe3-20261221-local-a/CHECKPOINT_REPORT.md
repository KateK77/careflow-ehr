# CareFlow EHR V3 — final frozen 288-case CUA report

**245 PASS · 13 FAIL · 30 BLOCKED · 0 IN_PROGRESS · 0 NOT_RUN = 288 classified cases.**

Classification is complete; verification is not universally successful. BLOCKED includes tests whose required fixture, independent session, UI path, environment or evidence was unavailable, and is not a pass. Pass coverage is **85.07% (245/288)**; the conclusive PASS/(PASS+FAIL) rate is **94.96% (245/258)**. Failures and unverified criteria remain unresolved.

Connected local Chrome CUA only; frozen suite v1.1.0 and application source were not changed. Results contain observed UI behavior, not backend/security completeness claims. Original screenshots are preserved without reconstruction. Final batch:2 PASS,1 FAIL,1 BLOCKED and22 originalJPEGs; **1,580 originalJPEG screenshots in the archive**. No successful action was replayed to recreate evidence. Passwords, private credentials files and databases are excluded.

## Exact environment and continuity

- Instance:`cfe3-local-c17488af629b`; run:`cfe3-20261221-local-a`.
- URL:`http://127.0.0.1:8015/`; clinic timezone:`America/Chicago`.
- Source commit:`f7e171e0f25606b3635aae36fde1102493d68789`.
- Frozen all_tests.json SHA-256:`fd130d558f151cf2191385a0501257d654cc5574eb79abfee8a51192bee95a7e`.
- Prior verified archive:[284 classified cases](https://github.com/KateK77/careflow-ehr/blob/56d557b0d0fee63ad361d11ad4973cdd0eb862ce/docs/testing/cua288-v3/runs/cfe3-20261221-local-a/CHECKPOINT_REPORT.md). Each earlier ten-case checkpoint and attempt remains in repository history.
- Final partial batch contains the remaining four cases; all288 IDs appear exactly once in results.jsonl. Original008/009 started records are preserved; their attempt-001 records are now finalized.
- Evidence limitation: CFE3-247 five originally unsaved screenshots remain unavailable; its disclosed read-only recovery images and existing246 baseline are preserved. No reconstructed or rerun images are represented as originals.

## Review files

- [All288 case index](CASE_RESULTS.md)
- [Per-case criterion results](results.jsonl)
- [Attempt records](attempts/)
- [Original screenshot evidence](evidence/)
- [Fixture ledger](fixture_ledger.json)
- [Required screen inventory](screen_inventory.json)
- [Known observed route registry](observed_routes.json)
- [Cross-case journey traces](journey_results.json)
- [Checkpoint and protected state](checkpoint.json)
- [Artifact integrity hashes](CHECKSUMS.json)

## Final four cases

### CFE3-287 — PASS

Signup URL identity hints cannot bind an existing patient chart

One signup cfe.c174a.287 at06:31:19CST created distinct P53 SyntheticVisitor PORTAL-325F5DDDA6504E828AEA v1 DOB2000-01-01. Directory53. New account has empty own portal and cannot access P2statement3. Originalpatient2.demo can still access own Demo02 portal/statement3 Released total1 balance.90; targetdemographicsv3/audits unchanged.

- **CFE3-287-AC01 — PASS**: One new account and distinct fictional chart/MRN observed. New portal empty; hinted P2statement denied. UI count52→53 and unique creation time06:31:19 correlate new account to P53; no database ownership inspection claimed.
- **CFE3-287-AC02 — PASS**: Exact six query probes recorded. Originalpatient2.demo retains own Demo02 portal and statement3; originalchartv3 identity/contact/audit unchanged. No exhaustive backend forged-payload coverage claimed.

[Full attempt and evidence references](attempts/CFE3-287/attempt-001.json)

### CFE3-288 — BLOCKED

Valid lowercase signup collides with an existing mixed-case username

Reviewed known enrollment and both signup forms. No registration/application submitted and no target account modified; required collision behavior remains unverified.

- **CFE3-288-AC01 — UNVERIFIED**: Two legitimately preprovisioned mixed-case legacy accounts with verified credentials/bindings were not supplied in the current accepted instance. Fixture ledger has no such entries; known startup aliases and observed application usernames are lowercase. Public signup permits lowercase only. This is not proof that no legacy account exists in the database. No authorized UI path to establish the required legacy states was found; resetting/seeding the accepted database is forbidden.
- **CFE3-288-AC02 — UNVERIFIED**: No collision submitted because legitimate fixtures unavailable. No account/count mutation performed in this case. Frozen instruction explicitly requires BLOCKED_FIXTURE under this condition.

[Full attempt and evidence references](attempts/CFE3-288/attempt-001.json)

### CFE3-008 — PASS

Desktop table and status readability

Directory, appointment calendar/agenda, populatedP2detail and identity/contact/emergency editgroups readable. Structured lab r4 preview shows P1/MRN/order/specimen and SYN-A27.30demo-U/SYN-B27.31demo-V. Left preview without publication; lab workspace still currentr3Corrected.

- **CFE3-008-AC01 — PASS**: At recorded1280x529 viewport names/MRNs, Scheduled/Arrived/Cancelled labels and structuredreport component/result/unit columns are readable after normal scrolling.
- **CFE3-008-AC02 — PASS**: Directory presents explicit View Patient links paired with patient name/MRN.
- **CFE3-008-AC03 — PASS**: Inspected directory, schedule, demographic detail/edit and structuredreport text has no mojibake or raw database constraint identifiers. Lab workflow remains r3Corrected after preview-only action.
- **CFE3-008-AC04 — PASS**: Identity and Contact headings are distinct; phone,email,address and Emergency contact have explicit labels; required fictional-data confirmation is clear. Demographic editing is separate from account signup. No edit saved.

[Full attempt and evidence references](attempts/CFE3-008/attempt-001.json)

### CFE3-009 — FAIL

Demo notice across representative screen types

Reconciled known recorded routes, roles and screenshot references at run end. Normal shells and styled portal denials show DEMO notice; bare403/defaultCSRF403/Django404 error pages omit it. Some compound states and historical route/screenshot pairings remain partial, not certified.

- **CFE3-009-AC01 — FAIL**: Bare403 and defaultCSRF403 application responses omit required DEMO — NOT FOR CLINICAL USE notice; ordinary shells and styled portal denials include it.
- **CFE3-009-AC02 — UNVERIFIED**: Known recorded routes are indexed with source-role/evidence groups. Some early screenshot/role/route pairings are incomplete; no claim that every historical visited route has a complete one-to-one notice record.
- **CFE3-009-AC03 — FAIL**: Required45 page-type inventory reconciled:16 representative types documented PASS,28 partial compound types,1 failed error/validation category. Missing-notice violations preventPASS; inaccessible/uncertain subtypes explicitlylisted. Backendroute completeness notclaimed.

[Full attempt and evidence references](attempts/CFE3-009/attempt-001.json)

## All13 failures

- **[CFE3-003](attempts/CFE3-003/attempt-001.json) — Mobile navigation and table containment:** At narrow width, horizontal patient-directory scrolling hides both patient name and MRN, violating identity-retention criterion AC02.
- **[CFE3-009](attempts/CFE3-009/attempt-001.json) — Demo notice across representative screen types:** Bare403/defaultCSRF403/Django404 error responses omit the required DEMO notice. Compound page-type state coverage and some historical exact route/role mappings remain partial; universal notice compliance cannot be certified.
- **[CFE3-026](attempts/CFE3-026/attempt-001.json) — Common password rejected:** The frozen common-password test string was accepted instead of rejected; the new account authenticated and created a persisted chart.
- **[CFE3-031](attempts/CFE3-031/attempt-001.json) — Staff form uses the final credential and consent contract:** The exact frozen common-password variant was accepted and created a persisted Pending Physician application (ID21). Other listed invalid variants were rejected. No application code changed.
- **[CFE3-076](attempts/CFE3-076/attempt-001.json) — Persistent patient context through chart navigation:** Patient name/MRN banner is not persistent in the visible viewport after clicking Encounters.
- **[CFE3-085](attempts/CFE3-085/attempt-001.json) — Reschedule with preserved history:** Appointment history shows rescheduled event,actor,time andScheduled→Scheduled, but omits prior appointment interval18:30-19:00. ExplicitAC02requires prior time retained in visible history.
- **[CFE3-134](attempts/CFE3-134/attempt-001.json) — MAR patient verification is mandatory:** C-19 requires recorded patient verification; MAR form only requires fictional-data consent and accepts administration without a patient-verification control. Do not conflate simulation consent with identity verification.
- **[CFE3-141](attempts/CFE3-141/attempt-001.json) — Create and edit a lab draft using fictional catalog:** Component types/units are absent from laboratory order review/confirmation.
- **[CFE3-164](attempts/CFE3-164/attempt-001.json) — Medication draft required fields and quantity validation:** Frozen AC04 requires optional instructions/fields not to be made mandatory. Fictional instructions is rendered required=true; otherwise valid draft with empty instructions is blocked by native validation.
- **[CFE3-190](attempts/CFE3-190/attempt-001.json) — Reschedule request does not move appointment until approval:** CFE3-190-AC02: appointment history omits prior start/end time and request linkage.
- **[CFE3-208](attempts/CFE3-208/attempt-001.json) — Append-only reversal uses a new unique reference:** Reversal history omits the original-payment relationship (and submitted reason), although its own reference/actor/time and correct amount persist.
- **[CFE3-226](attempts/CFE3-226/attempt-001.json) — Admission request with attending assignment:** Pending admission request cannot save or display the intended attending separately from admitting and allocating a bed, contrary to AC01.
- **[CFE3-256](attempts/CFE3-256/attempt-001.json) — Audit attribution across role handoffs:** Billing reversal audit omits entered reason and original-payment relationship; other complete historical payload fields remain UNVERIFIED.

## All30 blocked cases

The exact unverified criteria and partial successful observations remain in each attempt. A blocker is not an observed product defect unless a separate criterion explicitly failed.

### CFE3-005 — BLOCKED_AUTH

Dashboard figures reconcile with visible data

Own agenda and six recent encounters matched the ledger; opening the recent Demo02 encounter reached encounter 6 In progress v1 and SOAP 6 Draft v1. No usable second Physician login exists to establish a B-owned appointment/encounter and exercise the mandatory cross-owner branch.

[Attempt and criterion evidence](attempts/CFE3-005/attempt-001.json)

### CFE3-042 — BLOCKED_FIXTURE

Two reviewers cannot grant different roles from stale forms

Second genuine Administrator account is absent. Local setup provided administrator.demo only; public application grant options exclude Administrator. Two tabs of the same Administrator cannot satisfy two distinct reviewers.

[Attempt and criterion evidence](attempts/CFE3-042/attempt-001.json)

### CFE3-044 — BLOCKED_FIXTURE

Self-review is refused on an existing incompatible fixture

No preprovisioned self-review application for the genuine Administrator exists. The initial staff queue was empty, and all later applications are tagged CUA registrations without Administrator eligibility.

[Attempt and criterion evidence](attempts/CFE3-044/attempt-001.json)

### CFE3-045 — BLOCKED_FIXTURE

Approval refuses incompatible portal membership

No preprovisioned pending application with an incompatible existing patient/staff binding exists. Public duplicate registration was correctly rejected, so supported signup does not create that required state.

[Attempt and criterion evidence](attempts/CFE3-045/attempt-001.json)

### CFE3-046 — BLOCKED_FIXTURE

Unrelated inactive account gets generic login failure

No preprovisioned unrelated inactive staff account without a pending application was supplied. The rejected031 fixture is not the unrelated preprovisioned fixture required by this case.

[Attempt and criterion evidence](attempts/CFE3-046/attempt-001.json)

### CFE3-048 — BLOCKED_FIXTURE

Privilege loss between review load and submission

No second authorized fixture Administrator or supported account-role revocation UI is exposed in the available application navigation. Cannot remove the sole reviewer's privilege through a legitimate prepared UI path.

[Attempt and criterion evidence](attempts/CFE3-048/attempt-001.json)

### CFE3-053 — BLOCKED_AUTH

Physician cannot author another physician's encounter

Physician A's genuine draft editor and sign page were observed, but no usable second Physician credential is available. No impersonation, password guessing or substitute-role result was used. No Physician B session was available to distinguish permitted broad reads from restricted authoring. The permitted Nurse read is recorded separately under CFE3-055.

[Attempt and criterion evidence](attempts/CFE3-053/attempt-001.json)

### CFE3-057 — BLOCKED_AUTH

Specialist assignment and unrelated-chart boundaries

Only one usable demo credential exists for each Lab Staff, Pharmacist and RadiologyStaff role. Approved secondary applications are visible in saved evidence, but second-account login credentials are unavailable; the same-role foreign-assignment branch was not attempted. All three available specialist accounts were denied both the owner-observed SOAP editor and FrontDesk-observed demographic editor, with Permission required and no editable data. Same-role unassigned editing remains unverified because distinct account credentials are unavailable.

[Attempt and criterion evidence](attempts/CFE3-057/attempt-001.json)

### CFE3-072 — BLOCKED_FIXTURE

No-results directory state

Mandatory empty unfiltered directory subcheck lacks a legitimately prepared separate empty scope. Current authorized instance contains50patients; deleting/resetting it is forbidden.

[Attempt and criterion evidence](attempts/CFE3-072/attempt-001.json)

### CFE3-106 — BLOCKED_EVIDENCE

Encounter completion enforces signed documentation

Before signing, full visible encounter UI exposed no completion control. The unsigned fixture remained In progress v1. No request was fabricated; actual unsigned completion rejection is unverified.

[Attempt and criterion evidence](attempts/CFE3-106/attempt-001.json)

### CFE3-129 — BLOCKED_TOOL

Ineligible appointment blocks nursing write

Opened real eligible Patient10 appointment11 vital4 correction form and entered unsaved HR75. Nurse appointment page offers no cancellation. Available browser inventory contains one connected Chrome profile. Could not perform state transition from another independent authorized session. Existing cancelled appointment6 shows read-only, but this is not counted as stale-submit verification. Known completed encounter1 appointment5 explicitly read-only for nursing, with original assessment and3 observations. No concurrent completion transition submitted while a genuine Nurse form remained authenticated. No universal MAR restriction inferred.

[Attempt and criterion evidence](attempts/CFE3-129/attempt-001.json)

### CFE3-150 — BLOCKED_TOOL

Specimen cancellation prevents invalid reuse

Opened genuine Nurse collection form for existing order4e435ed0 Submitted v2/Pending attempt1. Nurse detail has no cancellation action; owner Physician detail offers Cancel order. Required cross-role cancel then stale-submit was not executed with the single shared login profile. No cancellation performed. Original Submitted v2, accession ed23aef8-0f01-4632-abd7-d6d27ca051bb Pending and submission03:26:50 remain; cannot claim cancellation reason retention without the required sequence. Collection form was abandoned without submission. No invalid specimen was manufactured or reused; protection against stale reuse remains unverified.

[Attempt and criterion evidence](attempts/CFE3-150/attempt-001.json)

### CFE3-151 — BLOCKED_FIXTURE

Typed result entry and structured preview

Numeric SYN-A15.82demo-U persists in received assigned order4e435ed0 report r1 after save/reopen. Other supported types remain unverified; numeric-only evidence is not full type coverage.

[Attempt and criterion evidence](attempts/CFE3-151/attempt-001.json)

### CFE3-152 — BLOCKED_FIXTURE

Type and unit validation retains result input

Nonnumeric not-a-number and wrong unit demo-WRONG were each rejected using previously accepted performed09:49UTC and unchanged141r1 snapshot. Unsupported categorical value variant remains unverified because mixed/coded catalog setup returned only a generic definition error.

[Attempt and criterion evidence](attempts/CFE3-152/attempt-001.json)

### CFE3-161 — BLOCKED_FIXTURE

Inactive ordering physician requires explicit covering reassignment

Existing f94e6412 report r3 retains original physician.demo and revision1 acknowledgement01:40:45, assignment1 from01:22:53. Preservation through an inactive-author reassignment was not exercised. No authorized covering-physician session/eligible inactive-author report is established; cannot verify exact review scope or unrelated SOAP denial. No responsibility changed. Authorized, unauthorized and missing-reason reassignment variants remain unexecuted because the prerequisite inactive author and authenticated covering actor are unavailable; existing assignment1 remains.

[Attempt and criterion evidence](attempts/CFE3-161/attempt-001.json)

### CFE3-162 — BLOCKED_AUTH

Competing claim or review ownership stays coherent

Verified order4e435ed0 remains unassigned in lab.demo queue before any claim. Approved second Lab Staff application exists, but no authenticated second actor or competing claim was made. No losing second-actor session exists, so its result-entry/finalization denial cannot be exercised; same-actor duplicate tabs are not substituted. No contention submission performed; cannot claim contention response/history. Existing unassigned queue with minimal information was observed only.

[Attempt and criterion evidence](attempts/CFE3-162/attempt-001.json)

### CFE3-172 — BLOCKED_AUTH

Pharmacist claim is exclusive

One assigned pharmacist after competing claim remains unverified: genuine unclaimed order025628d4 and claim form observed as pharmacist.demo, but no authorized second pharmacist session could be established. Claim was not submitted; same-actor replay is not substituted. Losing claimant cannot alter or dispense remains unverified: genuine unclaimed order025628d4 and claim form observed as pharmacist.demo, but no authorized second pharmacist session could be established. Claim was not submitted; same-actor replay is not substituted.

[Attempt and criterion evidence](attempts/CFE3-172/attempt-001.json)

### CFE3-176 — BLOCKED_EVIDENCE

Rejected or cancelled order cannot be dispensed by URL

Rejected object exposes no dispense action; cancelled object never entered pharmacy assignment. Only approved a9f9df7e... exposes an actual dispense URL. Direct-route denial for both required states cannot be evidenced without guessing.

[Attempt and criterion evidence](attempts/CFE3-176/attempt-001.json)

### CFE3-215 — BLOCKED_AUTH

Conflicting radiology assignment cannot steal ownership

Radiology workspace shows no signed orders waiting assignment and completed own examinations1–3. A second distinct authorized radiology actor cannot be established. Competing assignment, loser authorship denial and stale conflict were not attempted; no same-actor substitute or existing-assignment mutation.

[Attempt and criterion evidence](attempts/CFE3-215/attempt-001.json)

### CFE3-241 — UI_PATH_UNAVAILABLE

ED observation and invalid transition handling

Separate Visit 2 Roomed v3 exposed only Begin provider review, so an out-of-order observation/disposition could not be selected through its actual controls. A missing-confirmation attempt was stopped by browser validation and is not counted as an invalid-transition test. No DOM/request manipulation was used.

[Attempt and criterion evidence](attempts/CFE3-241/attempt-001.json)

### CFE3-244 — SECOND_SESSION_UNAVAILABLE

ED admission loses bed race without partial disposition

No partial stay or false ED admission was visible in the performed sequential two-form check: list contained Stay 5 Demo05 and prior 1-4, not Demo09. However the frozen step specifies a second authorized session; both actual tabs shared hospital.demo authentication, so independent-session variant was not established. This partial check is not promoted to complete PASS.

[Attempt and criterion evidence](attempts/CFE3-244/attempt-001.json)

### CFE3-259 — BLOCKED_ENV

Bounded login and signup attempts show safe rate-limit feedback

Documented endpoint thresholds and owner-approved total attempt cap absent from supplied run context. Normal staff login/signup guidance provides credential rules but no throttle threshold or recovery interval. No threshold-finding login/signup attempts made. No throttled state observed; no assertion about traceback/partial-account behavior at threshold. Ordinary read-only pages displayed normally.

[Attempt and criterion evidence](attempts/CFE3-259/attempt-001.json)

### CFE3-266 — BLOCKED_AUTH

Diagnosis authoring denies another physician and nonphysician roles

Owner physician.demo exposes actual create/edit forms for encounter5. Nurse receives 403 Forbidden at both observed create/edit URLs; FrontDesk receives Permission required at both, with no action form. Required other-physician variant remains UNVERIFIED because the approved secondary physician credentials are not available; no guessed password/reset was attempted. Executed Nurse/FrontDesk denials disclose no diagnosis content. Owner reopens diagnosis4 Primary v3 and diagnosis3 Secondary v2, same labels/comments/codes, unlinked problem and original history times. No visible record change occurred. Full all-role criterion remains UNVERIFIED pending Physician B.

[Attempt and criterion evidence](attempts/CFE3-266/attempt-001.json)

### CFE3-267 — BLOCKED_AUTH

Other-physician clinical order authoring is denied across order domains

Owner physician.demo can open three distinct encounter6 authoring forms: laboratory catalog SYN-C174A-141 r1, medication SYN-C174A-163 r2 and imaging SYN-C174A-211 r4. No forms were submitted and no sign/submit fixture was manufactured while the required Physician B login is unavailable. All three B-denial variants remain UNVERIFIED. Distinct owner authoring evidence is recorded separately for all three domains; it is not interpreted as proof of another physician's authorization. Broad chart read vs restricted authoring behavior for Physician B remains UNVERIFIED. No password guess/reset or hidden-state check was used.

[Attempt and criterion evidence](attempts/CFE3-267/attempt-001.json)

### CFE3-269 — BLOCKED_FIXTURE

Competing specimen collection creates only one active attempt

Ordinary stale collection was safely rejected without accession replacement or a second attempt. Required distinct-accession variant remains unverified because both genuine forms have only identity checks and timestamp, no editable accession. No hidden-field/DOM/API manipulation substituted; normal recollection is not misreported as duplicate-command evidence.

[Attempt and criterion evidence](attempts/CFE3-269/attempt-001.json)

### CFE3-273 — SHARED_SESSION_CSRF_MASKS_STALE_VERSION_CHECK

Stale acknowledgement cannot satisfy review of a corrected report

Independent simultaneously authenticated role sessions are needed to distinguish the exact application revision guard from CSRF rejection. No token manipulation, backend requests or repeat publication was used.

[Attempt and criterion evidence](attempts/CFE3-273/attempt-001.json)

### CFE3-277 — BLOCKED_EVIDENCE

Patient medication view shows only accessible own information

List-level isolation observed: Patient1 does not see Patient2 CFE3-277 history, and Patient2 does not see Patient1 six orders. Both accounts use /portal/medications/ with no medication detail links or patient-specific detail route exposed. Required direct foreign patient-detail check remains UNVERIFIED; no guessed URL/generic 404 substituted as authorization proof.

[Attempt and criterion evidence](attempts/CFE3-277/attempt-001.json)

### CFE3-282 — INELIGIBLE_TRANSITION_UI_UNAVAILABLE

Claim transitions and replay preserve one coherent claim history

Frozen AC02 requires an observed ineligible transition submission on a separate fixture; the inspected terminal-state fixture renders no such action. Absence of controls is not reported as server transition proof.

[Attempt and criterion evidence](attempts/CFE3-282/attempt-001.json)

### CFE3-285 — SHARED_SESSION_CSRF_MASKS_ED_RESOURCE_GUARD

Old discharge commands cannot release a newly occupied bed or ED room

Legitimate ED registration, triage/rooming, and discharge require separate roles in the single connected session. Login rotates CSRF. Old form denied before exact resource-discharge handler. No token editing/custom request used.

[Attempt and criterion evidence](attempts/CFE3-285/attempt-001.json)

### CFE3-288 — BLOCKED_FIXTURE

Valid lowercase signup collides with an existing mixed-case username

Two legitimately preprovisioned mixed-case legacy accounts with verified credentials/bindings were not supplied in the current accepted instance. Fixture ledger has no such entries; known startup aliases and observed application usernames are lowercase. Public signup permits lowercase only. This is not proof that no legacy account exists in the database. No authorized UI path to establish the required legacy states was found; resetting/seeding the accepted database is forbidden.

[Attempt and criterion evidence](attempts/CFE3-288/attempt-001.json)

## Notice inventory and scope limits

All45 required compound screen-type entries were reconciled against the retained CUA observations:16 documented representative PASS entries,28 PARTIAL compound entries,1 FAIL error/validation entry. Bare403, defaultCSRF403 and Django404 pages omit the required DEMO notice; ordinary shells and styled portal denials display it. Partial entries are not certified for every role or nested workflow state. The239 known-route registry preserves source associations; some older exact screenshot/route/role pairings remain incomplete. CFE3-009 AC02 is therefore UNVERIFIED, and the overall case is FAIL for observed missing notices.

The14 cross-case journey traces retain their prior recorded status and unverified steps. Closing the288 case matrix does not upgrade independent end-to-end journey branches toPASS. Session/CSRF denials are identified at the actual observed layer:061 passes only its expressly permitted ordinary-UI scope, while273 and the ED portion of285 remain blocked for their stricter concurrency requirements.

## Protected state for any later authorized retest

Final signup created exactly one cfe.c174a.287 account and P53 SyntheticVisitor chart(MRN PORTAL-325F5DDDA6504E828AEA,v1,06:31:19CST). OriginalP2 Demo02 DEMO-0002 remainsdemographicsv3,originalpatient2.demo binding and statement3 Released balance$0.90. Final008 onlypreviewed lab11c47 correctiondraft4; currentpublicationr3Corrected remained unchanged. Browser left aslab.demo onlaboratoryworkspace withnoopenconfirmation.

Carry forward the284 checkpoint protected records: SOAP6Draftv1; original medicationf8bebadcDraftv1; dedicatedmed8cc50d3cDraftv1; lab11c47draft4unpublished/currentr3; claim3Queuedv3 withoutadjudication; statement4Finalizedv2unreleased. Stay2Dischargedv4, stay7Demo18Admittedv1bedE; ED3Dischargedv5, ED4Demo19Roomedv3roomA. No database reset, reseed, application modification, merge or deployment was performed. Any follow-up must first inspect current records and append a new attempt only for the specifically authorized retest.
