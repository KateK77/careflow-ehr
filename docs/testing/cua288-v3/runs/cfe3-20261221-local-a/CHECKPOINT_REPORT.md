# CUA checkpoint — 134 closed

118 PASS, 8 FAIL, 8 BLOCKED, 2 IN_PROGRESS, 152 NOT_RUN = 288. Partial evaluation. 567 screenshots, including 39 new images. Previous verified checkpoint: 0cdb57086f2534d74730b2ba9f432e9aaa5feadd.

This ten-case increment: CFE3-179,191,192,193,194,195,196,197,198 PASS; CFE3-190 FAIL. Per-case evidence persisted immediately; this batch is committed before starting more cases. Earlier reports remain available in Git history and immutable attempts remain in place.

- 179: bound patient1 own appointments, medications, empty released reports/billing and visit summary were reviewed against actual staff state. Empty is reported as empty, not inferred clinical content.
- 190 FAIL: request2 remained Pending while original appointment6 stayed09:00. Approval correctly moved the same appointment to10:00 v2, but appointment history only records Scheduled→Scheduled, actor/time, without original start/end or request linkage. Manually supplied original time in a reason does not replace structured booking history.
- 191: request4 did not cancel appointment6 until staff approval. Cancellationv3 at23:57:15CST retained actor/reason/history; bound patient sees the approved cancellation outcome.
- 192: two real FrontDesk tabs loaded request3 Pending. First approved A; second submitted distinct stale rejection B once and received This record changed. Reload before trying again. Request retains only approval A and exactly one11:00 booking, appointment7.
- 193: fictional policy SYN-C174A-193-01 has distinct r1 Active Individual and r2 Inactive Group, original/current dates retained; no real insurance verification.
- 194: end-before-start successor rejected with explicit technical coverage-date constraint message. Reopening confirms r2 unchanged and no r3. UI specified no additional forbidden status/date combination.
- 195: catalog A r1 20c, B r1 30c; each quantity2 gives40c+60c=$1.00 on statement1, linked to patient1 encounter2. Catalog revisions are visible in catalog/selector, rather than a separate per-line revision column. Required UI fixture setup documented SOAP2 and completed encounter2; original patient31 note unchanged.
- 196: statement1 finalizedv3 with original two line snapshots and finalizer billing.demo at00:01CST. Draft edit/void actions disappear.
- 197: catalog A r2 changed description and20c→50c. Reopened statement1 retains old r1 descriptions/prices and$1.00 total. Separate fresh statement2 uses explicitly selected r2 qty2 at50c. Historical r1 remains selectable; no newest-revision enforcement is claimed.
- 198: patient1 sees no released statements while statement1 is Finalized. Explicit releasev4 at00:03CST changes visibility; patient detail shows exact original itemized$1.00. No payment submitted.

## Environment and resumption

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. Observed application clock crossed midnight from Dec21 to Dec22 during this batch; original run ID retained. No reset, reseeding, application code/database edits, API or SQL. Clinical writes used only authorized UI fixture steps.

Patient1 SOAP2 Signedv2 atDec22 00:00:14, encounter2Completedv2 at00:00:20. Old patient31 SOAP1Signedv4 and prior medication signatures/dispenses/MAR history remain preserved. Statement1 Releasedv4 total/balance$1.00; statement2Draftv1 for patient31; no payments. Appointment6Cancelledv3; appointment7Scheduledv1 Dec22 11:00-11:30. Requests2/3/4 already decided: never repeat. No uncertain committed action.

Next199: actual observed portal statement1 /portal/billing/statements/1/ and payment-history /portal/billing/statements/1/payments/ are available. Continue frozen cases, preserving distinct statement and ledger fixtures. Prior unresolved prerequisites remain explicit:172 second pharmacist private credential provenance;180-182 published report bound to usable patient login;189 slot conflict variants.008/009 remain IN_PROGRESS for inventory closure. Cases not executed are not claimed passing. Full-suite/full-journey PASS is not claimed.

## Evidence integrity

New screenshots visually inspected and decoded; every criterion has actual observation and resolvable evidence. Prior screenshot blobs preserved with the verified Git base tree, including files not locally materialized. Frozen288 definitions unchanged. Credentials, database and setup archives excluded; only evaluation artifacts changed. All prior failures/blockers remain in results and immutable attempt records.
