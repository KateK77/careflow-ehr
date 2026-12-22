# CUA checkpoint — 174 closed

156 PASS,10 FAIL,8 BLOCKED,2 IN_PROGRESS,112 NOT_RUN =288. This is partial, nonsequential coverage, not completion of every case through239. Previous verified checkpoint4659c07b0fcce79e9976f671e0556f0ce7cf54bd.

This increment:CFE3-230 through239 all PASS. Frozen suite remains unchanged. Every application action was CUA; no app code/database/API/SQL operations.

-230: created fresh freeBedD and moved Stay1Demo03 fromA toD once,v2 at01:01. Original bed released; complete previous/new location, actorhospital.demo/time/reason preserved.
-231: occupiedBedB is excluded from originStay1 destination options; only freeA offered. Executed frozen inspect-denial branch without fabricating a POST. Reopened both occupants and capacity unchanged; no partial release. Visible-options artifact supplements screenshot because native dropdown popup is not captured.
-232: added freeBedE. Two actual forms held Stay1v2inD for valid destinationsA/E. First D-to-A createdv3 at01:03; stale D-to-E denied. WinningA occupied, oldD and attemptedE available; no orphan occupancy or extra event. Semantic B/C in frozen steps map to physicalA/E, recorded explicitly.
-233: owning physician saved synthetic plan/summary only,v4 at01:04. Reopened exact plan/history; stay remainedAdmitted andAoccupied. HospitalOperations then offered explicit discharge.
-234: HospitalOperations explicitly discharged Stay1once at01:05,v5; AAvailable. Original admission/two transfers/physicianplan/final documentation all retained.
-235: actual stale discharge form held before234, submitted once afterward; rejectedstale. One effective discharge, no reoccupation, coherent history. No additional transfer was submitted.
-236: one Demo07EDvisit registered viaHospitalOperations at01:06,Walk-in,Waitingv1. ReopenedWaitingfilter anddetail show correct identity/time, no room/clinician assigned.
-237: nurse recorded supportedDemoB plus exact synthetic observation once at01:07,Triagev2. Reopened fields and actor/time persist; no generated treatment advice.
-238: missinglabel submitted on independently verifiedTriagev2. Readable Select a fictional triage label; originalv2/DemoB/observation/history and unassigned room retained.
-239: UI-created separateEmergencyward andtwo rooms. Nurse explicitly assigned freeRoomA andphysician.demo at01:09,Roomedv3. Assigned physician explicitly beganreview01:09,Providerv4. Reopened board/detail/history preserve patient,room,clinician and both transition actors/times. No observation/discharge submitted.

## Resume state

Instancecfe3-local-c17488af629b,sourcef7e171e0f25606b3635aae36fde1102493d68789,http://127.0.0.1:8015/,America/Chicago. Original runIDDec21 retained; app clockDec22~01:10. No reset/reseed. Currentbrowserphysician.demo,EDVisit1Provider v4. FormMove to observation selected butunchecked/unsubmitted; do not replay Begin provider review. Next240 requires another eligible EDvisit to inspect occupiedRoomA conflict. Two emergencyrooms exist: SYN-C174A-239 ED Room A(occupiedVisit1Demo07) andRoomB(free),underEmergency239/Department225.

InpatientStay1Demo03Dischargedv5 at01:05hospital.demo; A/D/Efree. Stay2Demo04Admittedv1BedB; Stay3Demo06Admittedv1BedC. Request3Demo05Pending/noStay. Preserve completed discharge/transferhistory; no repeatwrites. Facility225Department/Ward/Room andfivebeds; Dtag230,Etag232. CFE3-226FAILretained: pendingrequest cannot independently save attending.

Imaging unchanged: order1report5Withdrawncontext-error,priorFinal3/Corrected4reviewmetadata retained/contentrestricted. Order2Final3Aunacknowledged; order3Final2unacknowledged. All examsCompleted,encounter4Inprogressv1/noSOAP4,catalogr4. Billing unchanged: statement1balance0.24/sixrows,statement2balance0.65/threepayments,statement3patient2balance1.00/no claim/payment. Original medicationdrafts andsignedSOAP not resubmitted.

008/009awaitinventoryclosure. EarlierNOT_RUNprerequisitesincluding172,180-182,189,215remainexplicit. TenFAIL/eightBLOCKEDretained. No whole-suite/whole-journey PASS claimed. Replaytabsclosed; no uncertain writes.

## Evidence integrity

Each criterion has actual observations and evidence paths. New viewportJPEGs visually inspected/decoded; no repeatedwrites to recover screenshots. PriorGitblobs/screenshots retained even when missing locally. Frozen288validatorchecks packageintegrity only, not app behavior. Credentials,databases andsetuparchives excluded. Evidence-only branch; no merge/deploy. fixture_ledger.json is current resume authority; journey timelines retain historic observations.
