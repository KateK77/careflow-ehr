# CUA checkpoint — 224 closed

198 PASS, 11 FAIL, 15 BLOCKED, 2 IN_PROGRESS, 62 NOT_RUN = 288. Partial, nonsequential coverage. Closed means a recorded PASS/FAIL/BLOCKED verdict, not all criteria verified. Overall pass coverage 68.75%; conclusive pass rate 94.74%. Previous verified archive: 5b24895aca3f828f95d9ede7e16faaf9305a2102.

Exactly ten newly closed cases:127,128,129,130,131,135,136,140,143,145 — nine PASS, one BLOCKED. Frozen suite unchanged; package validation passed. Application interaction exclusively CUA.

## CFE3-127 — PASS (attempt-001)

Invalid vital values and units preserve input

- CFE3-127-AC01: PASS — Pain 11 rejected against visible 0–10 label with one readable server error. Heart rate -1 rejected by native validation against published input min=0. Unsupported units are not selectable: temperature C/F, height cm/m/in, weight kg/lb. Reopened appointment11 still has zero observations.
- CFE3-127-AC02: PASS — Observation time, Measured source, fictional equipment description and synthetic confirmation survived rejected submission; heart rate72 retained after pain rejection, then intentionally changed to -1 for separate boundary.
- CFE3-127-AC03: PASS — One readable pain bound error and one native minimum-value message; no database constraint, traceback or duplicate list errors. Old pain error remains displayed until another valid server request; no duplicate error produced.

## CFE3-128 — PASS (attempt-002)

Nursing observation chronology

- CFE3-128-AC01: PASS — Fresh assessment with Dec23 03:00 rejected against newly explicit UI rule Observation time cannot be in the future. One targeted submit; no reload of this rejected POST.
- CFE3-128-AC02: PASS — Rejected form preserves Dec23 03:00 rather than substituting now. Reopened appointment9 flowsheet empty and rooming record still absent before separate valid CFE3-131 setup.
- CFE3-128-AC03: PASS — Original no-bound gap preserved in attempt001. New displayed error during independent131setup established the rule and justified this targeted attempt002; no guessed chronology rule used in this attempt.

## CFE3-129 — BLOCKED (attempt-001)

Ineligible appointment blocks nursing write

- CFE3-129-AC01: UNVERIFIED — Opened real eligible Patient10 appointment11 vital4 correction form and entered unsaved HR75. Nurse appointment page offers no cancellation. Available browser inventory contains one connected Chrome profile. Could not perform state transition from another independent authorized session. Existing cancelled appointment6 shows read-only, but this is not counted as stale-submit verification.
- CFE3-129-AC02: PASS — Abandoned unsaved correction and reopened original vital4v2 HR74/pain2, update03:14:39 unchanged. Appointment11 stillArrivedv2. Existing Patient31 assessment/vitals list unchanged.
- CFE3-129-AC03: UNVERIFIED — Known completed encounter1 appointment5 explicitly read-only for nursing, with original assessment and3 observations. No concurrent completion transition submitted while a genuine Nurse form remained authenticated. No universal MAR restriction inferred.

## CFE3-130 — PASS (attempt-001)

Flowsheet correction retains original version

- CFE3-130-AC01: PASS — Vital observation4 appointment11 Patient10 createdv1 HR72/pain2, then one supported correction to HR74v2. Explicit synthetic transcription reason entered in source detail because no separate reason input offered. Refreshed/reopened current detail and flowsheet show HR74.
- CFE3-130-AC02: PASS — Expanded correction audit shows Version1→2, HR72→74, original source detail and corrected reason; recorded03:14:10 and corrected03:14:39 CST Dec22 by SyntheticNurse. Observationtime03:14 unchanged; audit serializes same instant with UTC/localoffset.

## CFE3-131 — PASS (attempt-001)

Latest assessment and vitals show separate sources

- CFE3-131-AC01: PASS — Physician summary independently labels assessment3 appointment9 observed03:18 CST and vital5 appointment13 observed03:21 CST. Latest assessment ready with fictionalcomplaint; vital HR76 pain2 Patientreported. BothsourceURLs actualpersistedrecords.
- CFE3-131-AC02: PASS — Explicit summary text says latest assessment and panel may be different appointments; separate time/appointment links shown. No combinedobservation implied; missingmeasurementsNotrecorded.

## CFE3-135 — PASS (attempt-001)

MAR refuses ineligible medication context

- CFE3-135-AC01: PASS — Nurse orderdetails rejectedadf88e75,approved-nondispensed a9f9df7e,cancelled e9a57e3a offer noMARadministration action. Knowndraftf8bebadc excludedfromNurselist andGETdenied404;authorconfirmed sameexistingDraftv1. Noavailableineligible submissioncontrol bypassed.
- CFE3-135-AC02: PASS — ReopenedPatient1MARstillonlytasks4and2Administeredv2 from priorreceipts. No event created duringread-onlysubchecks.
- CFE3-135-AC03: PASS — Allfourstates availableanddocumentedindividually:unsignedDraftv1author-only;Cancelledv3;Signedv2Rejectedreviewv2;Signedv2Approvedreviewv2withoutdispense. No unsupportedstate silentlyskipped. Theseencounter2fixtures nowCompleted,anadditionalrestrainingstate; UIonlyabsenceofeligibleactionsproved,nobackendforgeryclaim.

## CFE3-136 — PASS (attempt-001)

Omission and refusal are distinct outcomes

- CFE3-136-AC01: PASS — Two dedicated signed/dispensed order contexts: b7dbef7b→MAR5 Omitted/Notgivenv1 and1640b260→MAR6 Refusedv1. ReopenedPatient1MARshowsdistinctstates beside priorAdministeredtasks2/4.
- CFE3-136-AC02: PASS — MAR5 event03:28:53/recorded03:29:05 bynurse.demo, syntheticomissionreasonretained. MAR6 event03:29:19/recorded03:29:22 bynurse.demo, syntheticrefusalreasonretained. TimesDec22CST; refresh/reopenretainsonev1each.
- CFE3-136-AC03: PASS — Exceptionformoffersnoquantityinput; historyshowsnoadministeredquantity for eitherexception. Order/dispensereceipt2units visiblyseparatefromexceptionoutcome;notesstate noneadministered.

## CFE3-140 — PASS (attempt-001)

Nursing context stays bound to the selected patient

- CFE3-140-AC01: PASS — Patient1 appointment9 nursing form Encounter selector offers only blank and own encounter5; no foreign Patient2enc6/Patient10appt11. MAR4 correction fixes Patient1/enc5/order752b5506; no patient/order/appointment selector. Patient10 existing nursing correction fixes blank encounter. No foreign association offered.
- CFE3-140-AC02: PASS — Read-only check preserves MAR4Administeredv2 event01:36:04/correction01:36:31, Patient1assessment2v2 lasteditDec21 22:58:06, Patient10vital4v2 HR74pain2 lastedit03:14:39. Returned without any form submission.
- CFE3-140-AC03: PASS — Only rendered UI controls and known object links used. No forged option, cross-patient route, network request or hidden-state manipulation.

## CFE3-143 — PASS (attempt-001)

Repeated intentional panel order requires confirmation when specified

- CFE3-143-AC01: PASS — After first order991ec06f submitted, second same-panel draft4e435ed0 warned that noncancelled sameencounter/panel exists. Review without repeatcheckbox/reason rejected: Confirm intentional repeat testing and enter a reason for this existing panel order.
- CFE3-143-AC02: PASS — Unconfirmed repeat remainedDraftv1, Not submitted, no specimen prepared. Existing firstSubmittedv2order unchanged.
- CFE3-143-AC03: PASS — Explicit repeatcheckbox/reason plus finalconfirmation produced distinctorder4e435ed0Submittedv2 at03:26:50, specimenattempt1ed23aef8-0f01-4632-abd7-d6d27ca051bb, retainedreason. Reopenedlist exactlytwoorders; original991ec06f/specimen2877c97b preserved.

## CFE3-145 — PASS (attempt-001)

Lab order command replay is safe

- CFE3-145-AC01: PASS — Two real final-review pages opened beforemutation. Firstsubmitted991ec06f once03:25:28v2; stale second rejected This laboratory record changed. Reload before retrying. Reopenedlistcontains exactlyoneorder, one03:25:28submissionaudit. Error itself is in preservedrenderedtext; screenshot03viewportcutsofferror.
- CFE3-145-AC02: PASS — Sameorder991ec06f/catalogSYN-C174A-141r1 retainedv2. Exactlyonependingattempt1accession2877c97b-cc0c-40da-a4f2-02d5071f1130; no duplicatedorder or secondvisiblecatalogsnapshot after intentionalstalesubmit.

## Resume and evidence integrity

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. App clock Dec22 about03:29; original run ID retained. No reset/reseed. Current Nurse at Patient1 MAR. Next144 and remaining laboratory cases: inspect current catalogs/order states before mutations. 008/009 await final inventory closure. No whole-suite or whole-journey PASS.

Fixture ledger is the resume authority. New Patient10 vital4v2, Patient1 assessment3v1/vital5v1/appointment13Arrivedv2; MAR5Omittedv1 and MAR6Refusedv1; Patient2 two Submittedv2 laboratory orders and separate Pending specimens. All original records retained. No historical successful submission repeated. Only145 deliberately submitted a real stale form, as required by the frozen case;143 created an explicitly confirmed distinct intentional repeat order.

CFE3-128 originally blocked because no initial time bound was shown. During131 fixture setup, an unintentionally future observation time exposed the explicit UI rule. Original attempt001 remains immutable; targeted attempt002 subsequently verified the published future-time rejection, retained input and absence of replacement records. Reload of the initial rejected131 form may have replayed that rejected POST; no saved assessment existed before the valid03:18 submission. There is no uncertain committed write.

CFE3-129 remains BLOCKED_TOOL: only one shared Chrome authentication profile; Nurse has no cancellation/completion control and an independent concurrent authorized session is unavailable. The real unsaved nursing form was abandoned; no state transition made. Existing cancelled/completed contexts are visibly read-only, but this does not establish stale-submit enforcement. Resume with a second independent authorized session, retaining original attempt.

CFE3-145 screenshot03 captures the stale-response page but clips the exact error. The original rendered UI response is saved verbatim in evidence/CFE3-145/07-actual-rendered-response.txt; reopened one-order list and single audit/specimen screenshots corroborate the outcome. No command repeated to recreate a screenshot. Prior247 screenshot-loss limitation remains unchanged. Existing remote evidence retained. Credentials, databases and setup archives excluded. Evidence-only branch; no merge/deploy. Technical verification remains outside this CUA-only task.
