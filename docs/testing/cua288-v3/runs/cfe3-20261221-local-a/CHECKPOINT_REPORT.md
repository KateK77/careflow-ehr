# CUA checkpoint — 284 closed

243 PASS, 12 FAIL, 29 BLOCKED, 2 IN_PROGRESS and 2 NOT_RUN = 288 frozen cases. Closed includes blockers, not full verification. Overall pass coverage: 84.38%. Conclusive pass rate: 95.29%.

This batch: eight PASS, two BLOCKED; 115 original inspected JPEG screenshots, 1,558 total. Connected Chrome CUA only. Frozen suite and application source unchanged; credentials and databases excluded.

## Continuity

Previous checkpoint: [274 closed](https://github.com/KateK77/careflow-ehr/blob/d94bf1b2b9a42a84ce494236f1276663b0f79521/docs/testing/cua288-v3/runs/cfe3-20261221-local-a/CHECKPOINT_REPORT.md). All earlier attempts and evidence remain. CFE3-247 missing-original-image limitation remains. Executor offline; GitHub is authoritative. No successful writes replayed to recreate images.

## Per-case results

### CFE3-274 — PASS

Clinical order draft edits invalidate stale submit or sign reviews

- **CFE3-274-AC01 — PASS**: Lab, medication and imaging stale reviews each returned explicit record changed/reload conflict; D2 remained current draft. No CSRF/session switch confound and no old content overwrite.
- **CFE3-274-AC02 — PASS**: Fresh review committed each D2 once as v3 with intended CFE3-274 updated text. Lab has one pending specimen, medication one signature05:51:39, imaging one signature05:52; original creation and edit histories remain. Lab intentional-repeat confirmation was explicitly recorded because another same-panel draft exists.

### CFE3-276 — PASS

Unverified or clarification-pending medication cannot be dispensed

- **CFE3-276-AC01 — PASS**: Known-order dispense UI routes denied all three states: unclaimed404, claimed undecided403, clarificationpending403. No rendered dispense action existed. This establishes reachable CUA behavior, not arbitrary POST resistance.
- **CFE3-276-AC02 — PASS**: Three independent records preserved signature, review and clarification state after denial; no simulated dispensing recorded and no dispense history event. Clarification reason and prior Awaiting verification retained.

### CFE3-280 — PASS

Invalid charges do not corrupt a draft statement

- **CFE3-280-AC01 — PASS**: Missing catalog/quantity, quantity0/101 and unchecked confirmation all rejected. No charge or history persisted. No editable amount exists in charge capture; fixed catalog price was recorded instead of inventing an adjustment rule.
- **CFE3-280-AC02 — PASS**: Single corrected line5 in statement4 encounter4 uses catalog SYN-C174A-195-B r1 ($0.30), quantity2, exact total$0.60; persisted on reopening with one Charge addedv1 event05:58.

### CFE3-281 — PASS

Finalized statement rejects a stale draft line edit

- **CFE3-281-AC01 — PASS**: Finalized statement4 remainsqty2,$0.30,$0.60 after stale attemptedqty3. History retains one creation and one finalization, no edit.
- **CFE3-281-AC02 — PASS**: Old edit denied with This record changed. Reload before trying again. Fresh page exposes only Release statement action and remainsFinalized.

### CFE3-282 — BLOCKED

Claim transitions and replay preserve one coherent claim history

- **CFE3-282-AC01 — PASS**: Claim3 has exactly one Submitted eventv2 after two preloaded submissions; second rejected explicit record changed. Linkedstatement4keepsFinalizedv2,total$0.60 and existingchargehistory.
- **CFE3-282-AC02 — BLOCKED**: Separate approvedclaim1v7 exposes no simulator action form or action buttons. Its original decision/appeal history remains visible, but an actual ineligible-transition denial cannot be observed through this UI. No unsupported route, DOM mutation or crafted request used.

Frozen AC02 requires an observed ineligible transition submission on a separate fixture; the inspected terminal-state fixture renders no such action. Absence of controls is not reported as server transition proof.

### CFE3-283 — PASS

Interleaved patient stays keep transfers and discharge planning correctly bound

- **CFE3-283-AC01 — PASS**: PlanAbelongsDemo04stay2;PlanBbelongsDemo06stay3. Onlystay2has B->Etransfer; currentdetails/historyretaincorrectpatient,actor,tag andversion.
- **CFE3-283-AC02 — PASS**: Reopenedstay3remainsbedC/v2withonlyadmissionanditsownplan; noAtransferevent. CapacityBfree,C/Eoccupied agreeswithseparatestaydetails.

### CFE3-284 — PASS

Stale ED clinical workflow cannot reopen a discharged visit

- **CFE3-284-AC01 — PASS**: Discharged v5 actor/time remain authoritative. Board shows Unassigned or released.
- **CFE3-284-AC02 — PASS**: Same-session old Move to observation form receives explicit record-changed error; no observation transition or history overwrite.

### CFE3-285 — BLOCKED

Old discharge commands cannot release a newly occupied bed or ED room

- **CFE3-285-AC01 — BLOCKED**: Inpatient reuse/replay passed version guard. ED ordinary old-form request denied at CSRF; exact discharge/resource guard unverified, although B room allocation persisted.
- **CFE3-285-AC02 — PASS**: Both reopened A histories contain one discharge only; B stay7 remains bedE v1 and ED4 roomA v3. No cross-patient release observed.

Legitimate ED registration, triage/rooming, and discharge require separate roles in the single connected session. Login rotates CSRF. Old form denied before exact resource-discharge handler. No token editing/custom request used.

### CFE3-061 — PASS

Stale form cannot reuse a different user's session

- **CFE3-061-AC01 — PASS**: All ten unauthorized ordinary submissions denied at CSRF/session layer. This proves the specified UI path only, not exhaustive role/service enforcement.
- **CFE3-061-AC02 — PASS**: SOAP6 retains all CFE3-254 sections, v1 and02:14:24 timestamp; no unauthorized text. Other protected drafts/states also preserved.
- **CFE3-061-AC03 — PASS**: Only normal browser UI navigation, filling, selection, sign-in/out and button clicks. No DOM modification, token manipulation or custom HTTP.
- **CFE3-061-AC04 — PASS**: All ten listed domains observed: SOAP, nursing/vitals, MAR, lab publication, medication signing, pharmacy dispense, statement release, claim decision, imaging correction publication, hospital transfer. Each has denied response plus reopened unchanged protected record. Frozen criterion explicitly permits session/CSRF denial with this limited scope.

### CFE3-062 — PASS

Role-looking username grants no privilege

- **CFE3-062-AC01 — PASS**: administrator is a new Patient with separate empty synthetic portal.
- **CFE3-062-AC02 — PASS**: Both staff dashboard and account-approval pages respond Staff access is required.
- **CFE3-062-AC03 — PASS**: administrator was available; no existing identity overwritten. administrator.demo remains Administrator with original application list. No duplicate account mutation used.

## Resume safely

284 closed:243 PASS,12 FAIL,29 BLOCKED;008/009 IN_PROGRESS;287/288 NOT_RUN. Current administrator.demo on application list. Batch eight PASS/two BLOCKED,115 original JPEGs. Protect all successful writes; new patient administrator is Patient only. SOAP6Draftv1 unchanged; med8cc50d3cDraftv1; lab11c47 correctiondraft4 remains unpublished while r3current; claim3Queuedv3 no adjudication; statement4Finalizedv2 unreleased. Stay2Dischargedv4,stay7Demo18bedE;ED3Dischargedv5,ED4Demo19Roomedv3roomA. No uncertain commits. Executor offline, GitHub authoritative.

- **CFE3-274**: All three old reviews rejected with explicit record changed/reload conflict. Freshly reviewed D2 saved once: lab Submittedv3 at05:50:47 with one pending specimen f806a1d9-d813-4caf-bf44-602523ccec19; medication Signedv3 at05:51:39 awaiting claim; imaging6 Signedv3 at05:52. Updated CFE3-274 D2 reason/instructions/indication preserved with original draft and edit history.
- **CFE3-276**: All three dispense routes denied without rendered dispense submission: unclaimed404, undecided403, clarification403. Reopened025628 stillAwaitingclaim/originalsignature04:12:22;36495b40 reviewv1 Awaitingverification Notrecorded;4ce8ef27 reviewv2 Clarificationrequested reason/history/signature unchanged, Notrecorded.
- **CFE3-280**: Invalid attempts left zero items/history. One valid line5 created statement4 Draftv1 at05:58, SYN-C174A-195-B r1, qty2 x$0.30=$0.60; reopened through worklist. Unit amount comes from recorded catalog, not user input.
- **CFE3-281**: Statement4 Finalizedv2 at05:58; stale quantity3 edit rejected. Reopened remainsqty2,total$0.60,onlychargeaddedv1/finalizedv2 history; no reopening or replacement.
- **CFE3-282**: Claim3 Submittedv2 once06:00; stale second submit rejected record changed. Statement4total$0.60/Finalizedv2unchanged. SeparateApprovedclaim1 has no rendered transition control; explicit ineligible-transition submission could not be exercised through UI.
- **CFE3-283**: Separate tagged plans saved06:03 asv2 each. HospitalOperations transferredstay2 B->E06:03,nowv3,planAretained. Stay3remainsv2bedCplanB/no transfer. BedBavailable,C/Eoccupied.
- **CFE3-284**: Discharged v5 at 2026-12-22 06:07 CST by physician.demo; one discharge event, original earlier timeline retained, room released. Old observation action rejected with record-changed error.
- **CFE3-285**: A stay2 Discharged v4 06:05; B P18 stay7 Admitted v1 bedE. Same-session inpatient replay explicitly rejected, B preserved. A ED3 Discharged v5 06:07; B P19 ED4 Roomed v3 roomA 06:12. Old ED discharge denied by CSRF after necessary role switches; B allocation and A history unchanged.
- **CFE3-061**: All ten normal old-form submissions as unrelated FrontDesk returned CSRF403. After returning to authorized roles, every protected state/history remained unchanged. Lab r3 remains current publication and r4 unpublished; no pharmacy receipt; statement unreleased; no claim adjudication; no hospital transfer.
- **CFE3-062**: Available username administrator registered as separate Patient account; patient portal empty synthetic chart, staff dashboard/application pages deny staff access. Original administrator.demo still logs in as Administrator and sees all prior applications; patient count52.

Remaining: CFE3-287/288 and final visual/inventory CFE3-008/009. CFE3-061 PASS is expressly limited to ordinary stale-form UI paths, all ten denied by CSRF/session protection; it does not certify exhaustive backend role checks. CFE3-285 ED resource guard remained masked by CSRF; inpatient resource replay passed. No whole-journey PASS inferred. Evaluation branch only; no merge/deployment.
