# CUA checkpoint — 164 closed

146 PASS, 10 FAIL, 8 BLOCKED, 2 IN_PROGRESS, 122 NOT_RUN = 288. Partial evaluation with 164 closed cases; this is not sequential completion through229. Previous verified checkpoint8cd44a051c0e54356ca80a049e7643892bb69d50.

This ten-case increment220-229: nine PASS and one FAIL(226). Frozen definitions, historical attempts and screenshots preserved. No code/database/API/SQL app operations and no real clinical care.

- 220 PASS: order1 existing Final3 and prior review retained; correction4 published00:41 with explicit reason, then physician reviewed4 at00:42. New review attached to correction, not silently inherited from original Final3.
- 221 PASS: order1 context-error withdrawal5 at00:43 restricts report content in radiology and physician views; revision/actor/time/review metadata remain. No unauthorized historical content link exposed.
- 222 PASS: separate order2, Completed exam and Draft1/Preliminary2/Final3. Held pre-final form attempting changed draftB was rejected stale; original Final3 text and version retained after reopen.
- 223 PASS: blank and past scheduling on separate order3 denied with future clinic-local-time feedback; order2 missing correction reason rejected; Start on Completed rejected. Original states/history retained.
- 224 PASS: order3 completed at00:48, Draft1 then Final2 at00:49. Two actual finalization forms: first committed once, stale second denied. Reopened radiology and physician show one final and one review control. No acknowledgement submitted.
- 225 PASS: created isolated department, inpatient ward, room and bedsA/B/C. Full hierarchy and three available beds persisted after reopen/refresh.
- 226 FAIL: Request1 correctly links Demo03 and stays Pending without bed/stay. However request creation has no attending field, and its subsequent attending selector exists only inside Admit and allocate bed. No pending-request save-attending action exists; selecting without admission then reopening leaves it blank. AC01 fails; AC02 passes. This is the observed UI limitation, not an assertion about hidden database schema.
- 227 PASS: independently rechecked pendingRequest1/freeBedA, admitted exactly once. Stay1v1 Demo03/physician.demo/BedA at00:54 and hospital.demo event persist. One occupied bed, one stay at that observation.
- 228 PASS: separate Requests2Demo04/3Demo05 loaded in actual tabs targeting freeBedB. First admitted at00:55 to Stay2; second returned The selected record is unavailable. Reopened loserPending/noStay, winnerBedB, dashboard onlyStays1/2; no partial allocation.
- 229 PASS: separate Request4Demo06, two actual confirmations forBedC. First creates Stay3v1 at00:57; held identical second rejected stale. Reopened request retains requested/admitted history; dashboard has exactly one Demo06 stay. No duplicate occupancy.

## Resume state

Same instancecfe3-local-c17488af629b, sourcef7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. Application clock Dec22 shortly after midnight; runIDDec21 retained. No reset/reseed. Next230 requires a newly created free destination; bedsA/B/C currently occupied. Do not repeat admissions or submit pendingRequest3 unless specifically needed by a later documented case.

Request1Demo03/Stay1v1/BedA00:54; Request2Demo04/Stay2v1/BedB00:55; Request4Demo06/Stay3v1/BedC00:57. All attendingphysician.demo, actorhospital.demo. Request3Demo05 remainsPending/noStay. Facility hierarchy SYN-C174A-225 Department/Ward/Room. Current browser hospital.demo inpatient dashboard; replay tabs closed; no uncertain writes.

Order1report5Withdrawn(context error), previousFinal3 andCorrected4 acknowledgements metadata retained, content restricted. Order2Final3 originalA unchanged and unacknowledged. Order3Final2 unacknowledged. All three exams Completed; encounter4 remainsInprogressv1/noSOAP4. Catalogr4 unchanged. Do not repeat any finalization, review, withdrawal or signature.

Billing unchanged: statement1Releasedv4 balance0.24/six ledger rows; statement2Releasedv3 balance0.65/three payments; statement3patient2Releasedv3 balance1.00/no claim/payment. Original medication drafts and signed SOAP records were not resubmitted.

008/009 await final screen-inventory closure. Earlier unexecuted prerequisites, including172,180-182,189,215, remain explicit. FAIL now includes226 plus the prior nine; BLOCKED remains eight. No whole-suite or whole-journey PASS claimed.

## Evidence integrity

Each criterion maps to observed UI evidence. Screenshots inspected before storage; JPEGs decoded and paths checked. Full-page capture unavailable in current browser; viewport screenshots plus page navigation/focus used without repeating writes. Prior Git blobs and old screenshots preserved even if absent locally. Frozen288 package unchanged. Credentials, database and setup archives excluded. Evaluation evidence only, no merge/deploy. fixture_ledger.json is the current resume authority; journey timelines preserve historical states at observation time.
