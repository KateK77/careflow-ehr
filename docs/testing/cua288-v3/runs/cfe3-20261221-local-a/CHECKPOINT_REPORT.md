# CUA checkpoint — 274 closed

235 PASS, 12 FAIL, 27 BLOCKED, 2 IN_PROGRESS and 12 NOT_RUN = 288 frozen cases. Closed includes blockers; it does not mean every criterion was verified. Overall pass coverage: 81.60%. Conclusive pass rate: 95.14%.

This batch adds nine PASS and one BLOCKED case, with 113 original inspected JPEG screenshots (1,443 total). All application interactions used connected Chrome CUA. The frozen suite, source application and database identity were preserved. Credentials and databases are excluded.

## Evidence continuity

Previous verified checkpoint: [264 closed](https://github.com/KateK77/careflow-ehr/blob/a821ccb71638da561944899af12634e2b330ac66/docs/testing/cua288-v3/runs/cfe3-20261221-local-a/CHECKPOINT_REPORT.md). Earlier attempts, failures, blockers and the CFE3-247 missing-original-image limitation remain preserved. The executor remains offline; original retained browser captures and canonical records are archived through the authorized GitHub connector. No successful application action was replayed to recreate screenshots.

## Per-case results

### CFE3-097 — PASS

Duplicate encounter start is prevented

- **CFE3-097-AC01 — PASS**: After two genuine preloaded start forms were submitted sequentially, chart lists only Encounter7 Inprogressv1 started05:08:31. Appointment14 exposes one Open encounter link; retained Arrivedv3/check-in04:53:27. No duplicate encounter.
- **CFE3-097-AC02 — PASS**: Second genuine form explicitly rejected: An encounter already exists for this appointment. No repeated fresh start or reconstructed POST used.

### CFE3-096 — PASS

Unarrived appointment cannot start encounter

- **CFE3-096-AC01 — PASS**: Assigned physician pages for Scheduled16 and Cancelled6 contain no Start encounter action, whereas eligible14 exposed it. No target-specific start route for these ineligible records was previously observed, so no route was invented. Scheduled Demo14 chart explicitly has no encounters; neither record exposed Open encounter. Verdict covers reachable CUA behavior only.
- **CFE3-096-AC02 — PASS**: Scheduled16 staysv1 with sole booking04:58:10. Cancelled6 staysv3 with original bookingDec21 23:46:15, reschedule23:52:35 and cancellation23:57:15/reason unchanged. No start action occurred.

### CFE3-098 — PASS

Chart sections and measurement provenance

- **CFE3-098-AC01 — PASS**: All eleven C-11 categories reachable as physician within persistent Patient1 context, with encounter5 clearly identified for SOAP and diagnoses. Existing populated Patient2 histories also accessible under explicit Patient2 banner.
- **CFE3-098-AC02 — PASS**: Latest chart assessment identifies appointment9/03:18/Nurse, distinct from vital5 appointment13/03:21 observation and03:22:13 recording. Flowsheet preserves Patient reported source and units. SOAP shows author, created01:34:28, updated/signed01:34:40/v2. History lists show sources, review and last update; lab orders show ordering physician and time.
- **CFE3-098-AC03 — PASS**: Vital5 shows HR76 and pain2; missing BP, respiration, temperature, SpO2, height,weight explicitly Not recorded. Encounter5 has no encounter-accessible vital observations rather than borrowing appointment13 values. Empty Patient1 histories say no recorded history does not establish absence; allergy Unknown retained.

### CFE3-093 — PASS

Two tabs compete for one physician interval

- **CFE3-093-AC01 — PASS**: Exactly one booking17 persisted after sequential confirmations from two preloaded reviews; sole booking history05:17:21.
- **CFE3-093-AC02 — PASS**: Losing form says The physician is unavailable during this interval. Choose another time.
- **CFE3-093-AC03 — PASS**: No Demo16 appointment onDec22; fullDec23 agenda before094 contains17 andexisting16 only. No partial second booking.

### CFE3-094 — PASS

Clinic-local date and agenda linkage

- **CFE3-094-AC01 — PASS**: Configured America/Chicago used as oracle.17startsDec22 23:45endsDec23 00:15;18startsDec23 00:30ends01:00. Calendar carries17 ontoDec23 as explicitly documented.
- **CFE3-094-AC02 — PASS**: Agenda/calendar links open17Demo15and18Demo16, bothSyntheticPhysician withtheir distinct correct intervals.
- **CFE3-094-AC03 — PASS**: Review anddetail labelAmerica/Chicago/CST; comparison usesconfiguredclinicdatesandinputvalues, nothost/browsertimezone.

### CFE3-261 — PASS

Duplicate pending staff application preserves the original enrollment

- **CFE3-261-AC01 — PASS**: Duplicate returned This username is unavailable. Choose another. OriginalrequestedNurse/Pendingv1/application23/sole05:19registrationretained;originalpasswordstillrecognizedwithpendingguidance.
- **CFE3-261-AC02 — PASS**: Originalcredentials showawaitingAdministratorapproval, noauthenticatedstaffshell; protecteddashboardredirectstologin. AdminlistshowsoneusernameNursePending, historyonlyoriginalregistration,norolegrant.

### CFE3-189 — PASS

Conflicting request approval does not create booking

- **CFE3-189-AC01 — PASS**: Bothnewandrescheduleapprovalsshowphysicianunavailableduringinterval;noapprovalcommits.
- **CFE3-189-AC02 — PASS**: FullDec23agendaonly17,18,16,20,19;only20at10:00andoriginal19at11:00. NoP2new/partial/replacementbooking.
- **CFE3-189-AC03 — PASS**: Reopened7and8stillPending,soleSubmittedhistory05:22and05:23;nofalseApprovedresponse.
- **CFE3-189-AC04 — PASS**: Resched8retainsselectedoriginal11:00Scheduled;19remainsv1withsolebooked05:21:45history. New-request7andresched8denialsseparatelyobserved.

### CFE3-268 — PASS

Interleaved encounters of one patient keep orders and diagnoses correctly linked

- **CFE3-268-AC01 — PASS**: All eight newlysavedrecordsretainP1andcorrectencounter5/8despiteother-tabnavigation. Encounter5linksappt9;8linksappt13;tagA/Banddistinctmeddose1/2retained. Diagnosis6/7Secondaryv1;lab936cba31/20d8575ev1;med5f8dfeb8/5d159bcav1;imaging4/5v1.
- **CFE3-268-AC02 — PASS**: Reopened eachrecordthroughoriginatingencounter'sdiagnosis/orderlinks;separateA/Btag,author,time,versionpersist. Encounter8listcontainsitsBdrafts/diagnosisalone;5retainsitsAdraftspluspriorrecords. ChartshowsbothdistinctIPencounters.

### CFE3-271 — PASS

Clinical catalog revisions preserve previously submitted order snapshots

- **CFE3-271-AC01 — PASS**: Oldlab11c47keepsoriginalpanellabel,SYN-A/B27.20demo-U/27.21demo-V,orderingphysician/submission04:14:49/reportpublished04:20:49. Med025628keepsr2tablet12/OralDaily/Signedv2/sign04:12:22; imaging3keepsoldnameX-ray/Signedv12/sign00:46andfullhistoryafterMRIr5exists.
- **CFE3-271-AC02 — PASS**: Freshlab7a7c0eb9v1explicitlyr3revisedpanel;activecatalogr3recordsMockwholebloodandnewdemo-W/Xdefinitions. Freshmed36495b40v1explicitlyr3gel15/TopicalTwicedaily. Imaging6v1r5newnameMRI. Allthreecreatedasdraftsonlyandreopenedwithsamefields;historicalclinicalcontentnotredefined.

### CFE3-273 — BLOCKED

Stale acknowledgement cannot satisfy review of a corrected report

- **CFE3-273-AC01 — BLOCKED**: Both genuine old forms were denied and did not acknowledge a newer report. However switching roles in the shared browser session rotated CSRF protection; both requests stopped at CSRF verification before the application revision guard. Do not infer a successful version-concurrency test from this denial.
- **CFE3-273-AC02 — PASS**: Read-only reopening shows lab r3 current with no acknowledgements and r2 historical values unchanged. Imaging r4 still displays an unchecked review confirmation and Acknowledge report; publication history retains r3 Final and r2 Preliminary. No fresh acknowledgement was submitted.

Independent simultaneously authenticated role sessions are needed to distinguish the exact application revision guard from CSRF rejection. No token manipulation, backend requests or repeat publication was used.

## Safe continuation

Instance `cfe3-local-c17488af629b`; source `f7e171e0f25606b3635aae36fde1102493d68789`; America/Chicago; http://127.0.0.1:8015/. Current physician.demo. Preserve all existing successful writes.

- **CFE3-097**: Encounter7 Inprogressv1 started05:08:31 CST, linked appointment14. Exactlyone encounter in chart; appointment14 remainsArrivedv3 with check-in04:53:27 unchanged; noSOAPcreated.
- **CFE3-096**: Neither ineligible detail page offers Start encounter or Open encounter;16patientchart has noencounters.16and6 retain original versions/histories. No mutation submitted.
- **CFE3-098**: Read-only review reached all eleven C-11 chart categories. Context stayed Patient1 except explicitly selected supplemental Patient2 history. SOAP5 remains Signedv2 at01:34:40; no edits/submissions.
- **CFE3-093**: Appointment17 Demo15 Scheduledv1 booked05:17:21; second Demo16 confirmation rejected; filtered Dec22 agenda forDemo16 empty; next-day agenda has only17 crossing midnight.
- **CFE3-094**: Appointment18 Scheduledv1 booked05:18:07;17/18 eachreopened fromcalendar/agendalinks. Dec22shows17;Dec23shows17and18; correctpatient/physician/time preserved.
- **CFE3-261**: Sameapplication23 remainsNursePendingv1withsoleoriginalregistrationevent; duplicatePhysicianapplicationrejected; originalpasswordgetsPendingguidance and dashboardrequireslogin.
- **CFE3-189**: Bothapprovalattemptsrejectconflict.7and8remainPendingwithsoleSubmittedhistory.19unchangedv1/time/history;20unchangedv1;fullDec23agendaexact5expectedbookings,nopartialnew/replacement. Existingrequest6untouched.
- **CFE3-268**: Twoindependentsets: Aenc5 diagnosis6v1,lab936cba31v1,med5f8dfeb8v1,imaging4v1; Benc8 diagnosis7v1,lab20d8575ev1,med5d159bcav1,imaging5v1. AllordersDraft,notreplayedorsigned. Reopenedalleightfromoriginatingencounterlinks;P1contextandA/Btagsmatch. SOAP5Signedv2unchanged;8hasnoSOAP.
- **CFE3-271**: Admincreatedlabcatalogr3Mockwholebloodrevisedlabels/demo-W/X,activatedafterretiringr2;medr3gel15demo unitsTopicalTwicedailyactivatedafterretiringr2;imagingr5MRInewnameactive. Oldacceptedordersunchanged. Freshenc8draftslab7a7c0eb9v1,med36495b40v1,imaging6v1useR+1andreopenedunchanged.
- **CFE3-273**: Lab r3 Corrected published 05:39:38 CST with 27.30 demo-U / 27.31 demo-V. Imaging r4 Corrected published 05:40 CST. Both old forms submitted once and rejected with 403 CSRF token from POST incorrect after role switching. Reopened current publications still require their own acknowledgement; original publications remain in history. Exact revision-concurrency handler was not reached.

Remaining NOT_RUN: CFE3-061, CFE3-062, CFE3-274, CFE3-276, CFE3-280, CFE3-281, CFE3-282, CFE3-283, CFE3-284, CFE3-285, CFE3-287, CFE3-288. CFE3-008/009 await final inventory. Begin CFE3-274 using the three explicitly recorded current-catalog drafts after read-only state checks. Whole journeys remain separately assessed; individual PASS cases do not establish every journey branch. Original SOAP6 Draftv1, SOAP5 Signedv2, medication f8bebadc Draftv1 and existing financial/MAR records were not edited in this batch. Only the evaluation branch is updated; no merge or deployment.
