# CUA checkpoint — 194 closed

173 PASS, 10 FAIL, 11 BLOCKED, 2 IN_PROGRESS, 92 NOT_RUN = 288. Partial, nonsequential coverage; not every case through286 is complete. Previous verified commit:280c24080b40a7514a3a1e60466bb09efb9bc2ae.

This increment closes exactly ten cases:248,253,258,259,260,262,263,264,265,286 (9 PASS,1 BLOCKED). Frozen suite unchanged. Application interaction exclusively CUA.

## CFE3-248 — PASS

Lab f94e6412 Fulfilledv15 current Correctedr3 24.70 published01:48:55; r1/r2historical, specimenattempt1 unchanged; r3unreleased and reviewrequired.

- CFE3-248-AC01: PASS — One r3 correction draft created 2026-12-22 01:48:36 CST and published 01:48:55 by lab.demo. New current Corrected r3 SYN-A24.70 demo-U supersedes r2; r1/r2 preserved historical.
- CFE3-248-AC02: PASS — Original order f94e6412 author physician.demo and initial submission01:22:53, catalog CFE3-141/SYN-C174A-141 r1, patient Demo01/encounter4 unchanged. Exactly one Received specimen attempt remains accession3f0b470d-d843-431b-b1c8-93767061d1d0, collected01:25:13 by nurse.demo, received01:25:44 by lab.demo; performed01:25:57 retained in preview. Order version12->15 reflects correction workflow, not replaced author/catalog/collection.
- CFE3-248-AC03: PASS — Order remains Fulfilled and encounter4 Completed while report changes to r3; specimen remains Received, same one attempt. r1 acknowledgement remains historical and Current report review required persists. No new collection, order submission or acknowledgement performed.

## CFE3-253 — PASS

Imagingorder3 Correctedrevision3 published/acknowledged01:51 CST; Finalrevision2 acknowledgement01:50 preserved. SOAP4Signedv2 and encounter4Completedv2 unchanged.

- CFE3-253-AC01: PASS — Baseline publication for this case is imaging order3 Final revision2 (the first published version; revision1 was Draft). Physician acknowledged it at01:50 CST. Radiology published tagged Corrected revision3 once at01:51 with explicit reason. Old revision2 and its acknowledgement remain; revision3 offered fresh review and was separately acknowledged01:51. Reopened publication history shows both acknowledgements, no duplicate publication.
- CFE3-253-AC02: PASS — Patient1 encounter4 remains Completedv2 and SOAP4 Signed read-only v2. Before and after, created01:23:51, updated/signed01:24:03 CST Dec22 by physician.demo. All four exact CFE3-245 S/O/A/P texts unchanged after correction and new review.

## CFE3-258 — PASS

Thread1 nowthree messages, latest CFE3-258 physician reply01:52. Original two and thread2 unchanged.

- CFE3-258-AC01: PASS — Reopened physician message displays literal <b>CUA literal</b> & "quoted", including angle brackets. Read-only DOM inspection of this rendered article found zero b elements, confirming text rather than active bold markup.
- CFE3-258-AC02: PASS — Only required inert markup-like text used in a tagged synthetic message; no script, event handler, external resource or network payload.
- CFE3-258-AC03: PASS — One physician reply recorded2026-12-22 01:52 CST in thread1 and reopened through worklist with exact full string. Prior two messages retained unchanged; no duplicate reply.

## CFE3-259 — BLOCKED

Rate-limit behavior unverified; no new test accounts or throttle attempts for259.

- CFE3-259-AC01: UNVERIFIED — Documented endpoint thresholds and owner-approved total attempt cap absent from supplied run context. Normal staff login/signup guidance provides credential rules but no throttle threshold or recovery interval. No threshold-finding login/signup attempts made.
- CFE3-259-AC02: UNVERIFIED — No throttled state observed; no assertion about traceback/partial-account behavior at threshold. Ordinary read-only pages displayed normally.
- CFE3-259-AC03: PASS — Applied frozen rule: unknown thresholds/cap require BLOCKED_ENV, not guessed attempt counts or PASS.

## CFE3-260 — PASS

Patient1 demographic v2 with tagged contact email; identity and MRN unchanged. Single update audit preserved.

- CFE3-260-AC01: PASS — Saved a durable pre-submit checkpoint for patient 1 / DEMO-0001 v1, submitted the tagged contact-email change exactly once, and paused without recording success. A new browser tab opened the saved object URL and recovered v2 with cfe.c174a.260@example.invalid and one Email update by Synthetic FrontDesk at 2026-12-22 01:57:11 CST. No resubmission occurred.
- CFE3-260-AC02: PASS — The saved recovery rule requires BLOCKED_UNCERTAIN_COMMIT if current state cannot establish the outcome. Recovery was unambiguous: the unique tag, one version increment and one audit event established the committed action; no uncertain state was treated as success or retried.
- CFE3-260-AC03: PASS — The original baseline and fresh-view recovery are separately labeled, and the durable pre-submit checkpoint remains unchanged as an audit artifact.

## CFE3-262 — PASS

patient1.demo is signed in; no account or clinical object was created or changed.

- CFE3-262-AC01: PASS — One wrong-password attempt for patient1.demo and one unused-username attempt both returned the generic credential error. After each, opening the known /portal/results/ page redirected to /portal/login/?next=/portal/results/ with no protected values.
- CFE3-262-AC02: PASS — The unchanged correct credentials signed patient1.demo into the Demo01 Synthetic dashboard, with the known 16:00 portal-request encounter In progress and own medication/history rows. The application was available and the patient binding remained intact.

## CFE3-263 — PASS

Patient1 demographics v4, optional email blank, three preserved Email audit events. Patient2 demographics v2, shared tagged email, one Email audit. Usernames/passwords and chart identities unchanged. patient2.demo remains signed in.

- CFE3-263-AC01: PASS — The demographic form explicitly marks contact information optional. The same example.invalid email persisted on distinct patients DEMO-0001 and DEMO-0002, and clearing A's email persisted as Not recorded. No mailbox or verification code was requested.
- CFE3-263-AC02: PASS — Both existing usernames and unchanged passwords still signed into their distinct Demo01 / Demo02 dashboards. Staff demographic pages showed DEMO-0001 and DEMO-0002 unchanged; the portal displays patient names rather than MRNs, so binding was cross-checked against each patient's known encounter and statement. A retained statement1/encounter2; B retained statement3/encounter3 and was denied A's actual statement1 URL. No account merge, credential change or cross-patient grant was observed.

## CFE3-264 — PASS

Patient50/CUA-C174A-070 now v2 CuaExact Original DOB1993-06-07, Male; patient46/CUA-C174A-067 remains v1, Female. Same name/DOB but separate charts.

- CFE3-264-AC01: PASS — Changing patient50 first/last name and DOB to patient46's exact combination triggered a potential duplicate warning linking patient46 and an initially unchecked explicit duplicate-review checkbox. A fresh read before confirmation showed patient50 still v1 with its original identity.
- CFE3-264-AC02: PASS — After one explicit confirmation, patient50 became v2 CuaExact Original, DOB1993-06-07, retaining MRN CUA-C174A-070 and Male. The update audit at 02:00:13 CST names Synthetic FrontDesk and exactly First name, Last name, Date of birth. Patient46 remained v1 CUA-C174A-067, Female, with original registration audit; no merge or unreviewed commit occurred.

## CFE3-265 — PASS

Patient1 Encounter5 remains In progressv1; SOAP5 Signedv2 unchanged. Diagnosis3 Secondaryv2, code SYN-C174A-265-P. Diagnosis4 Primaryv3, code SYN-C174A-265-S2, original author/time retained.

- CFE3-265-AC01: PASS — Owning physician edited diagnosis4 within patient1/DEMO-0001 Encounter5 In progress. Revised description, comment and mock code persisted at v2 with original author/time retained and separate update history; later classification edit persisted at v3. Correct encounter URL was recovered via chart after a mistaken shortened URL returned404; no write occurred at the invalid URL.
- CFE3-265-AC02: PASS — Content edit retained Secondary and one existing Primary. Problem selector had no same-patient options, so optional linkage remained blank. Supported rank editing was exercised by demoting diagnosis3 first and then promoting diagnosis4, never introducing a second Primary. Final list has exactly these two records, diagnosis3 Secondaryv2 and diagnosis4 Primaryv3; signed SOAP5 remains v2 with its original timestamp/text.

## CFE3-286 — PASS

Read-only case; no medication, encounter, note or catalog mutation. Existing f8bebadc draft remainsv1;752b5506 signedv2; Encounter5Inprogressv1.

- CFE3-286-AC01: PASS — Reused existing medication orders: retained unsigned draft f8bebadc renders Duration 1 day and Quantity 2 simulated units; signed order752b5506 renders Duration 3 days and Quantity 6 simulated units. Singular/plural duration words agree and historical content/version remained unchanged. No new draft was needed or saved.
- CFE3-286-AC02: PASS — In the inspected medication/encounter surfaces, completed encounter2's retained draft offers no signing/edit action, administered signed order has recorded pharmacy/MAR state, and In-progress encounter5 offers supported Create medication/lab/imaging actions. The create form describes a synthetic workflow and current catalog revision. No contradictory availability or excluded-feature claim was observed on these applicable surfaces.

## Resume and evidence integrity

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. App clock Dec22 about02:04; original Dec21 run ID retained. No reset/reseed. Current physician.demo at patient1 Encounter5. Next254: read-only compare committed objects across logout/login. CFE3-008/009 await inventory closure; earlier gaps remain NOT_RUN. No whole-suite or whole-journey PASS.

Current resume authority: fixture_ledger.json. Lab f94e6412 current Correctedr3 24.70 published01:48:55, unreleased and reviewrequired; r1/r2 and specimen provenance preserved. Imagingorder3 Correctedr3 published/acknowledged01:51; priorFinalr2 and01:50ack retained. SOAP4/5 unchanged. Thread1 nowthree messages after one harmless literal-markup reply; thread2 remains two. Patient1 emailblankv4; patient2 sharedfictionalemailv2; distinct account bindings unchanged. Patient50 identity edited once with explicit duplicate confirmation; patient46 unchanged. Diagnosis3 Secondaryv2 anddiagnosis4 Primaryv3, samepatient1/encounter5. No new medicationdraft for286: reused existing1day and3days values. Never replay these writes.

CFE3-259 is BLOCKED_ENV: documented throttle thresholds and owner-approved attempt cap are absent. No rate-limit probing was attempted. The two ordinary invalid login checks belong to262. No hidden backend assertions were substituted for CUA. Prior247 screenshot-loss limitation remains in its immutable attempt; old remote blobs retained. All new screenshots saved and inspected. Credentials, databases and setup archives excluded. Evidence-only branch; no merge/deploy.
