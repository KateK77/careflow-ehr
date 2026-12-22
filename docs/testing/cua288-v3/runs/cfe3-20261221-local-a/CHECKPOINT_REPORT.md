# CUA checkpoint — 154 closed

137 PASS, 9 FAIL, 8 BLOCKED, 2 IN_PROGRESS, 132 NOT_RUN = 288. Partial evaluation: 154 closed cases; this does not mean every case through219 has run. Previous verified checkpoint df716ce3bd39c767e807252c1359be3a9d9f7136.

This ten-case increment: CFE3-199,209,211,212,213,214,216,217,218,219 PASS. Original frozen definitions and prior attempts preserved. Per-case evidence saved locally; commit this batch before further testing.

- 199: created a separate usable patient2 billing fixture through UI only. Appointment8, completed encounter3/SOAP3 and Released statement3 total$1.00; no payment. Patient2 can reopen own statement and ledger, while actual-known patient1 statement1 and ledger URLs are denied. Original patient31 account was not reset.
- 209: real stale reversal forms; winner209-WINNER reverses207-B20c once. Held loser209-STALE rejected with business balance-changed feedback. Statement1 now$0.24 with six rows. Existing payment reference207-C and existing reversal reference208-REV rejected for global cross-type collision on separate statement2; its three rows and$0.65 remain.
- 211: UI encounter4 prepared from existing appointment7. Order1 draftv1A/Routine reopened, then editedv2B/Urgent reopened, then explicitly Signedv3 by physician.demo00:33CST. Catalogr4/patient1/encounter4 preserved. An unchecked initial confirmation click created no order, verified via empty encounter list before confirmed creation. No PACS or image upload; no completed exam or publication fabricated by draft/signature.
- 212: catalogr1 held in two tabs. WinningA createdr2; staleB rejected with code/latest-version/reload guidance. Explicit reload and reviewed reapplication producedr3; all earlier history preserved.
- 213: two real forms heldr3 with identical command. First createdr4; second rejected as stale. No automatic retry/r5; current coherent and priorr1-r3 intact.
- 214: radiology.demo assigned order1 once, scheduled Dec22 13:00CST. Reopened exam and assigned queue preserve identity/time; Signed order, Assigned exam and empty report remain distinct.
- 216: permitted simulation early start at00:35CST before13:00 schedule. Start actor/time and state persist; no invented timing restriction defect.
- 217: observed Performed then Completed exam, correct patient/order and radiology actor/time before any report preparation. Saved draft1 then Preliminary2; physician sees Preliminary with no Final/automatic acknowledgement.
- 218: assigned radiology explicitly published Final3 at00:36CST; text/author/history retained with draft1/preliminary2. ExamCompleted remains separate from unacknowledged Final.
- 219: physician explicitly acknowledged Final3 once at00:37CST. Same publication author/time/text preserved after reload and independent reopen. Full-page screenshot capture timed out; inspected viewport JPEG captures exact revision and acknowledgement, and reopened visible DOM preserves publication-history details. No write was repeated during screenshot recovery.

## Resume state

Same cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. Application clock Dec22 shortly after midnight; original run ID remains Dec21. No reset/reseed/code/database/API/SQL operations; all app interactions UI-only.

Next220: order1 report3Final acknowledged physician.demo00:37, radiology.demo assigned, examCompleted. Treat3 as existing final baseline; preserve its review/text and create only the required correction, then review that new revision. Do not repeat signature, exam completion, preliminary/final publication or acknowledgement. No uncertain writes or duplicate evidence tabs remain. Screenshot full-page capture may require viewport fallback.

Statement1 Releasedv4 total1.00, patient0,payer/combined0.24, six ledger rows. Statement2 Releasedv3 combined0.65(patient0.30/payer0.35), three payments. Statement3 patient2 Releasedv3 balance1.00,no claim/payment. All existing payment/reversal refs are already committed. Catalog SYN-C174A-211r4ActiveX-ray. Encounter4 remains Inprogressv1 and has no SOAP4. Original medication drafts and SOAP records were not resubmitted.

008/009 await inventory closure. Earlier unexecuted prerequisite cases, including172,180-182,189,215, remain explicit; no whole-suite or whole-journey PASS. Nine existing FAIL and eight BLOCKED outcomes retained. Test215 needs a usable separate radiology identity/session, not a same-user replay substitute.

## Evidence integrity

New JPEGs visually inspected and decoded; criterion evidence paths checked. Prior Git blobs and older screenshots preserved even when absent locally. Frozen288 package unchanged. Credentials, databases and setup archives excluded. Evaluation evidence only; no merge or deployment. Current source-of-truth resume state is fixture_ledger.json; journey timeline entries are historical observations at their recorded time.
