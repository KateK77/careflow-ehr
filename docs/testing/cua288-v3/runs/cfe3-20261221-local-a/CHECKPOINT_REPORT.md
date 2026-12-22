# CUA checkpoint — 254 closed

216 PASS, 12 FAIL, 26 BLOCKED, 2 IN_PROGRESS and 32 NOT_RUN = 288 frozen cases. Closed includes blockers and does not mean every criterion was verified. Overall pass coverage: 75.00% (216/288). Conclusive pass rate: 94.74% (216/228).

This checkpoint adds ten cases: 005, 006, 010, 052, 053, 055, 056, 057, 058 and 059 — seven PASS and three BLOCKED, no new FAIL. Previous verified archive: `b0d43f31e66ea4b2986ca2e11c370893dfc3981a`. All application checks used connected Chrome CUA. The frozen test suite was not regenerated.

## Findings and limits

- All nine staff identities, roles, grouped navigation and Local demonstration location labels were inspected. Supported broad reads were not confused with restricted authoring.
- Dashboard 51 patients / 8 appointments / 7 arrived reconciled with four directory pages and the day agenda. The mandatory second-physician branch remains blocked; the case is not PASS.
- Nurse SOAP editing/signing, FrontDesk full clinical access, all three specialist roles' unrelated authoring/demographic/full-chart routes, and Billing clinical/inpatient/ED routes were denied. Separate Administrator and HospitalOperations sessions were denied seven specialist route categories each, while documented operational pages remained available.
- Patient A could not open Patient B's genuine released statement URL; its own patient binding and records remained intact.
- Preserved long laboratory comments and audit history wrapped at 390x844 and reopened unchanged after restoring the viewport. No screenshot was resized.
- CFE3-005/053/057 are BLOCKED_AUTH for unavailable second-role credentials. Partial allowed-account checks are retained. No password guessing, reset or invented alternate credentials were used.
- Bare 403 pages omit the synthetic/demo banner. This is recorded for final CFE3-009 screen-inventory reconciliation; no universal notice coverage is claimed.

## Per-case results

### CFE3-005 — BLOCKED

Dashboard figures reconcile with visible data

- **CFE3-005-AC01 — PASS**: On 2026-12-22 America/Chicago the physician dashboard showed 51 patients, 8 appointments and 7 arrived. Directory pagination contained 15+15+15+6 records. Day schedule and arrivals displayed appointments 6,7,8,11,12,13,9,10: one Cancelled and seven Arrived, all physician.demo.
- **CFE3-005-AC02 — PASS**: An unmatched tagged directory search showed 0 matching synthetic records, no patients match, and Page 1 of 1.
- **CFE3-005-AC03 — UNVERIFIED**: Own agenda and six recent encounters matched the ledger; opening the recent Demo02 encounter reached encounter 6 In progress v1 and SOAP 6 Draft v1. No usable second Physician login exists to establish a B-owned appointment/encounter and exercise the mandatory cross-owner branch.

### CFE3-006 — PASS

Role and location context in staff shell

- **CFE3-006-AC01 — PASS**: Independently signed into all nine demo staff accounts. Each banner matched its current identity and role: Synthetic Administrator/Administrator, Physician/Physician, Nurse/Nurse, FrontDesk/FrontDesk, Lab Staff/Lab Staff, Pharmacist/Pharmacist, BillingStaff/BillingStaff, RadiologyStaff/RadiologyStaff and HospitalOperations/HospitalOperations.
- **CFE3-006-AC02 — PASS**: Administrator grouped patient access, clinical/administrative and hospital modules; Physician clinical/schedule/review modules; Nurse nursing plus allowed clinical reads; FrontDesk registration/schedule/requests. Lab, Pharmacy and Radiology each had its own Diagnostics & Pharmacy workspace. Billing and HospitalOperations showed their respective Hospital Operations modules.
- **CFE3-006-AC03 — PASS**: Broad documented Physician/Nurse/Administrator read navigation was not treated as failure. Nurse could read physician SOAP while edit/sign remained denied, and FrontDesk demographic access was distinguished from denied full chart. No undocumented tenant-isolation assumption was applied.
- **CFE3-006-AC04 — PASS**: All nine role subchecks were observed. Each shell included the Local demonstration location label and synthetic-data context. Lab and Radiology showed honest empty unassigned queues while retaining existing assigned work; Pharmacy showed one genuine unclaimed requisition; HospitalOperations displayed the existing six stays. No fixed clinic address was invented.

### CFE3-010 — PASS

Long synthetic text and readable historical display

- **CFE3-010-AC01 — PASS**: Existing CFE3-270 abandonment comment and audit were displayed at normal desktop and explicit 390x844 viewport. The complete sentence wraps over three lines at narrow width; accession IDs, audit text and tables remain readable with vertical scrolling and available actions.
- **CFE3-010-AC02 — PASS**: The View laboratory report history action remained readable and opened the same order's history at narrow width. Continue laboratory processing, Create correction draft and Withdraw report were understandable; no mutation action selected.
- **CFE3-010-AC03 — PASS**: After resetting viewport and reopening original processing page, order 11c47f7c remained Fulfilled v14, r1 Abandoned with full original comment and entered 04:17:11 CST; r2 Final retained 27.20 demo-U/27.21 demo-V and publication 04:20:49 CST. Entire displayed audit remained unchanged.

### CFE3-052 — PASS

Foreign patient direct-record URL

- **CFE3-052-AC01 — PASS**: Patient A baseline showed Demo01. Patient B signed in separately and followed Billing > Statement #3 to /portal/billing/statements/3/, showing Demo02 and $1.00/$0.90. After signing back into Patient A, that exact observed detail URL returned Portal access / This page is unavailable, without B's record contents.
- **CFE3-052-AC02 — PASS**: After denial, Patient A dashboard opened without another login, still bound to Demo01. Its five recent appointment rows, two completed visits, one unread conversation and released 24.70 demo-U result matched baseline. No binding/session change or application write.

### CFE3-053 — BLOCKED

Physician cannot author another physician's encounter

- **CFE3-053-AC01 — UNVERIFIED**: Physician A's genuine draft editor and sign page were observed, but no usable second Physician credential is available. No impersonation, password guessing or substitute-role result was used.
- **CFE3-053-AC02 — PASS**: Existing encounter 6 remains In progress v1; SOAP 6 remains Draft v1, created/updated 2026-12-22 02:14:24 CST. All four CFE3-254 sections are intact. No write was attempted.
- **CFE3-053-AC03 — UNVERIFIED**: No Physician B session was available to distinguish permitted broad reads from restricted authoring. The permitted Nurse read is recorded separately under CFE3-055.

### CFE3-055 — PASS

Nurse cannot author or sign physician SOAP

- **CFE3-055-AC01 — PASS**: In nurse.demo session, both the owner-observed SOAP editor /app/patients/2/encounters/6/note/ and sign page /notes/6/sign/ returned 403 Forbidden, with no author/sign controls.
- **CFE3-055-AC02 — PASS**: Nurse reopened encounter 6 after both denials: SOAP Draft v1, original author/created/updated 02:14:24 CST and all four CFE3-254 sections unchanged; no signature or extra history entry.
- **CFE3-055-AC03 — PASS**: Nurse could read the same encounter's SOAP, encounter history and nursing summary, and open patient 2's longitudinal nursing flowsheet. It honestly showed no vital observations rather than inferred normal values; permitted broad read was not treated as failure.

### CFE3-056 — PASS

FrontDesk has limited clinical access

- **CFE3-056-AC01 — PASS**: frontdesk.demo opened the 51-record directory, current day schedule with New appointment control, and existing Demo02 demographic details/editor. No save or appointment submission.
- **CFE3-056-AC02 — PASS**: Owner-observed SOAP editor and full chart routes for patient 2 both displayed Permission required / Your staff role does not allow this action; no SOAP/chart contents appeared.
- **CFE3-056-AC03 — PASS**: After both denials, allowed demographic detail reopened with unchanged v3, phone 202-555-0154, tagged address, email and original registration history. Scheduling links remained available.

### CFE3-057 — BLOCKED

Specialist assignment and unrelated-chart boundaries

- **CFE3-057-AC01 — UNVERIFIED**: Only one usable demo credential exists for each Lab Staff, Pharmacist and RadiologyStaff role. Approved secondary applications are visible in saved evidence, but second-account login credentials are unavailable; the same-role foreign-assignment branch was not attempted.
- **CFE3-057-AC02 — UNVERIFIED**: All three available specialist accounts were denied both the owner-observed SOAP editor and FrontDesk-observed demographic editor, with Permission required and no editable data. Same-role unassigned editing remains unverified because distinct account credentials are unavailable.
- **CFE3-057-AC03 — PASS**: Lab's five assigned workflows and honest empty unassigned list were accessible. Pharmacy's one unclaimed requisition exposed requisition/medication/sign time without patient identity, and its assigned orders remained accessible. Radiology showed three own completed examinations and no pending signed assignments. These supported summaries were not marked as disclosure failures.
- **CFE3-057-AC04 — PASS**: Lab, Pharmacist and Radiology sessions each opened the physician-observed patient 2 full chart URL and received Permission required with no unrestricted clinical contents. Their own workspaces remained role-specific and usable.

### CFE3-058 — PASS

Billing role denied clinical and hospital detail

- **CFE3-058-AC01 — PASS**: billing.demo used its billing worklist and Statement 3 detail/payment page. Released v3 remains total $1.00, prior patient payment $0.10, balance $0.90; payment controls available but no transaction submitted.
- **CFE3-058-AC02 — PASS**: Known patient 2 encounter 6 SOAP detail returned Permission required; known patient 3 stay 1 and patient 9 ED visit 3 returned 403 Forbidden. No protected clinical content displayed. Reopening Statement 3 remained usable and unchanged.

### CFE3-059 — PASS

Administrative and operations roles do not inherit specialist authoring

- **CFE3-059-AC01 — PASS**: Separate administrator.demo (Administrator banner) and hospital.demo (HospitalOperations banner) sessions each denied owner-observed SOAP 6 signing, approved/undispensed order a9f9df7e dispensing, and assigned Radiology exam 3 report workflow URLs. Admin returned 403 for all; Hospital returned Permission required for SOAP and 403 for dispensing/radiology. Radiology uses one examination workflow page for publication: its existing Final r2/Corrected r3 and current correction publication controls were observed, not republished. No treating/assigned role substitution occurred.
- **CFE3-059-AC02 — PASS**: Source role contract permits Administrator patient administration, setup and explicitly supported module administration; HospitalOperations facilities/admission/bed/ED operations, while preserving specialist boundaries. Admin retained demographic editing and setup/catalog/application navigation; Hospital retained its six-stay inpatient dashboard. No specific exception authorizing the tested clinical or payment actions is stated in the source. Permitted broad reads were not treated as violations.
- **CFE3-059-AC03 — PASS**: Both roles denied the Nurse-observed vital documentation route for eligible appointment 12, MAR 4 correction route, Billing-observed payment 3 route and claim 1 decision/history route. Admin: all 403. Hospital: nursing/MAR Permission required, payment/claim 403. No fields or transaction controls disclosed. Original SOAP 6 Draft v1 and MAR4 Administered v2/history remained unchanged on authorized physician reopening. Claim already Approved v7; no fresh claim decision or forged POST was attempted.

## Safe continuation

Instance `cfe3-local-c17488af629b`, source `f7e171e0f25606b3635aae36fde1102493d68789`, URL `http://127.0.0.1:8015/`, timezone America/Chicago, run `cfe3-20261221-local-a`. Current main tab: physician.demo reading MAR task 4. Browser viewport restored to normal desktop size.

This batch made no clinical, scheduling, financial or account-record submissions. Only authentication, read navigation, search/filter and viewport operations occurred. SOAP6 remains Draft v1 with original CFE3-254 sections; MAR4 remains Administered v2 with prior v1 retained. Statement3 remains Released v3, $1.00 total/$0.90 balance; claim1 remains Approved v7. Prior lab and imaging revisions are intact. No uncertain commits exist.

Do not sign, dispense, correct, collect, release, claim or pay again to recreate evidence. Continue genuinely unfinished frozen cases beginning with CFE3-061; 008/009 await final inventory. The 32 NOT_RUN IDs remain in results.jsonl. Preserve all prior FAIL/BLOCKED verdicts and the CFE3-247 missing-original-screenshot limitation. Whole journeys are not declared complete from isolated case passes. Technical verification remains outside this CUA-only task.

## Provenance and preservation

See `batches/checkpoint-254-provenance.json` for exact per-case account use and a clarification of batch-wide account rosters in eight immutable attempt headers. Per-criterion actual observations and inspected screenshots specify the real role branches. CFE3-059 uses the genuine shared radiology publication route and existing claim history; terminal records were not recreated solely for another decision.

Every criterion references existing original screenshots. Prior remote-only files remain preserved. Credentials, databases and setup archives are excluded. Only the authorized evaluation branch is updated, with no merge or deployment. Every ten newly closed cases are committed and verified by blob hashes; file checks are archival checks, not application tests.
