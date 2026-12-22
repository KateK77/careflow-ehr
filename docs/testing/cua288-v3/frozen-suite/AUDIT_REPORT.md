# CareFlow EHR V3 coverage audit — revision 1.1.0

**Result: the original 260-case design had real gaps and partial coverage. The revised design contains 288 CUA cases: 28 added, 39 original cases strengthened, and 221 original cases unchanged. All original IDs are retained.**

The revised cases contain 765 acceptance criteria. Criteria and parameter/role variants are not extra test IDs. No website/application execution occurred during this audit.

## What was reviewed

Read the exact uploaded V3 description, all 260 original titles/steps/assertions, the role table, connected acceptance journeys and scope exclusions. Compared actual actions and expected outcomes to source facets; a requirement-number link alone was not treated as sufficient coverage. The original claim that all 100 numbered IDs were mapped was traceability, not proof that every clause or workflow was exercised.

The audit covers all 100 numbered source IDs, plus the role table and explicit exclusion/version boundaries. The full manual facet inventory and before/after case mapping are in requirement_audit.csv/json. Current requirements remain the supplied final description; optional old GitHub source references were not stacked onto it.

## Added coverage

| Case | Missing behavior or distinct failure boundary |
| --- | --- |
| CFE3-261 | Duplicate pending staff application preserves the original enrollment — Existing duplicate checks covered patient signup and cross-portal collisions but not a repeated pending staff enrollment. |
| CFE3-262 | Patient login rejects wrong and unknown credentials before valid login — Generic login failures were tested on staff endpoints and staff identities, not a real patient with a wrong password. |
| CFE3-263 | Optional demographic email does not control authentication or ownership — The suite checked absence of signup email but did not test the distinct optional contact-email behavior. |
| CFE3-264 | Demographic edit invokes duplicate review only when identity now matches — Creation duplicate review and MRN-edit uniqueness did not cover identity-duplicate detection triggered by an edit. |
| CFE3-265 | Edit an in-progress diagnosis without changing its patient or encounter — Diagnosis creation/second-primary/completed denial were covered, but authorized in-progress modification was not. |
| CFE3-266 | Diagnosis authoring denies another physician and nonphysician roles — Earlier restricted-authoring checks targeted SOAP; the diagnosis endpoint could have a different permission gap. |
| CFE3-267 | Other-physician clinical order authoring is denied across order domains — SOAP authorization and specialist assignment checks did not directly exercise physician lab/medication/imaging authoring boundaries. |
| CFE3-268 | Interleaved encounters of one patient keep orders and diagnoses correctly linked — Most association checks distinguished two patients, leaving wrong-encounter joins within a single patient implicit. |
| CFE3-269 | Competing specimen collection creates only one active attempt — One active attempt was checked after success, but no direct competing-attempt test established that boundary. |
| CFE3-270 | Rejected specimen cannot continue through a stale result-processing form — Cancellation blocked old receipt/collection, but rejection-to-processing eligibility was not explicitly tested. |
| CFE3-271 | Clinical catalog revisions preserve previously submitted order snapshots — Stale catalog rejection was tested, but accepted lab/medication/imaging orders were not compared after later catalog revisions. |
| CFE3-272 | Lab draft form cannot overwrite a published report — Imaging had a draft-after-finalization test; the separate laboratory publication implementation did not. |
| CFE3-273 | Stale acknowledgement cannot satisfy review of a corrected report — Renewed review after correction was tested only after reloading; a stale acknowledgement form could incorrectly acknowledge the new revision. |
| CFE3-274 | Clinical order draft edits invalidate stale submit or sign reviews — Catalog staleness and repeated signing were covered, but a changed order draft itself could bypass review/version protection. |
| CFE3-275 | Signed medication resists an old editable draft form — Clarification preserved signature, but ordinary stale draft editing after signature was not directly tested. |
| CFE3-276 | Unverified or clarification-pending medication cannot be dispensed — Dispense denial only named cancelled/rejected orders; the remaining pre-verification eligibility states were not exercised. |
| CFE3-277 | Patient medication view shows only accessible own information — Portal appointment/visit/results/billing were explicit, but populated accessible medication information was omitted. |
| CFE3-278 | Message recipient and staff-thread access follow the documented scope — Foreign patient-thread access was tested, but allowed recipient selection and unrelated physician access were not. |
| CFE3-279 | Appointment requests cannot target another patient records — Own appointment-request lifecycles were covered without direct foreign request/appointment boundary checks. |
| CFE3-280 | Invalid charges do not corrupt a draft statement — Ledger amount errors were covered, but charge-entry validation and its draft-statement totals were not. |
| CFE3-281 | Finalized statement rejects a stale draft line edit — Catalog repricing preservation did not prove a previously loaded statement-edit form cannot change closed financial history. |
| CFE3-282 | Claim transitions and replay preserve one coherent claim history — Happy-path claim lifecycle omitted stale/replayed claim commands while other financial replay tests covered only payments. |
| CFE3-283 | Interleaved patient stays keep transfers and discharge planning correctly bound — Bed race tests checked occupancy but not patient/stay linkage when multiple valid stays are open. |
| CFE3-284 | Stale ED clinical workflow cannot reopen a discharged visit — Inpatient post-discharge stale actions were covered; the separate ED clinical state path was not. |
| CFE3-285 | Old discharge commands cannot release a newly occupied bed or ED room — Released resources were checked immediately; stale commands after legitimate reuse could affect a different patient allocation. |
| CFE3-286 | Singular and plural units and availability wording match visible state — V3-15 explicitly names singular/plural units and obsolete availability wording, neither of which had a concrete oracle. |
| CFE3-287 | Signup URL identity hints cannot bind an existing patient chart — A new chart was checked after ordinary signup, but the source explicitly forbids ownership derived from supplied URL/identity hints. |
| CFE3-288 | Valid lowercase signup collides with an existing mixed-case username — Rejecting uppercase input did not establish case-insensitive uniqueness against an already-existing mixed-case username. |

## Strengthened existing cases

These retain their IDs; added or revised criteria and clarified executable steps are explicitly versioned in audit_changes.json. Historical results must not be silently promoted to pass the strengthened criteria.

| Case | Correction |
| --- | --- |
| CFE3-001 | Branding criteria omitted neutral surfaces, semantic feedback colors and visible CSS presentation. |
| CFE3-002 | The account-scope wording did not explicitly check misleading professional-identity claims. |
| CFE3-003 | Mobile coverage checked appointment tables but did not explicitly cover patient-directory and registration layouts. |
| CFE3-004 | Keyboard coverage did not explicitly exercise both account signup forms. |
| CFE3-005 | Matching counts to a list could pass even if both used an overbroad physician scope. |
| CFE3-006 | Role shell checks sampled only three staff roles. |
| CFE3-008 | Grouped demographic presentation was not an explicit assertion. |
| CFE3-009 | A representative notice sample did not cover the every-product-screen requirement. |
| CFE3-011 | Patient signup did not explicitly check visible Enrollment/AccountEvent linkage. |
| CFE3-031 | Staff signup only checked mismatch and consent; it did not exercise weak credentials on the separate form. |
| CFE3-036 | Different requested and granted roles were only conditional, so the distinction could go untested. |
| CFE3-037 | Eight role applications were covered, but approval-to-workspace access was only tested for one role. |
| CFE3-048 | The older case wording could direct the executor to non-CUA verification. |
| CFE3-055 | Nursing clinical read permission was not explicitly contrasted with restricted note authoring. |
| CFE3-056 | FrontDesk denial checked SOAP authoring without an explicit unrelated full-clinical-chart read. |
| CFE3-057 | Specialist restrictions needed direct unrelated clinical read checks in addition to authoring denial. |
| CFE3-059 | Administrative/operations boundary omitted nursing authoring and billing-specialist actions. |
| CFE3-061 | One SOAP stale-session submission did not exercise ordinary form submission boundaries in other independently implemented modules. |
| CFE3-063 | The distinction between clinical patient creation and user-account enrollment was not checked. |
| CFE3-072 | A search with no results is not the same state as an actually empty directory. |
| CFE3-110 | History edit/review coverage sampled one of four independently rendered categories. |
| CFE3-111 | Optional mock terminology was absent from the problem-state criteria. |
| CFE3-113 | Optional problem linkage was implicit rather than separately verified. |
| CFE3-118 | Allergy clinical/verification values were saved once but supported updates were not explicitly checked. |
| CFE3-122 | Stopped/historical statements were created directly; stopping an existing current statement could be missed. |
| CFE3-126 | Vital measurements used only one unit system. |
| CFE3-129 | The source requires eligible encounter as well as appointment state. |
| CFE3-137 | The original either/or wording could skip one implemented MAR history action. |
| CFE3-142 | Lab explicit confirmation was only exercised on a happy path. |
| CFE3-152 | Typed-value errors did not explicitly test required component omissions. |
| CFE3-157 | Patient withdrawal visibility was conditional on a fixture that might never be released. |
| CFE3-158 | Context-error visibility was not guaranteed to begin from a patient-visible revision. |
| CFE3-161 | Reassignment success lacked explicit denial before authorization and required-reason checks. |
| CFE3-164 | Medication required-field validation sampled only one documented required field. |
| CFE3-189 | Request approval conflict coverage omitted the reschedule-request path. |
| CFE3-209 | Global reference uniqueness had only been asserted for payments, not reversal references. |
| CFE3-211 | Imaging draft was saved and signed without explicitly editing the draft or observing independent pre-sign state. |
| CFE3-212 | Stale catalog feedback was checked but the supported reload/reapply recovery was not. |
| CFE3-217 | Examination completion was a preparation instruction without an acceptance criterion. |

## Connected journeys were an execution gap

The original package described connected acceptance journeys as supplementary evidence. That was insufficient for the source A-01–A-14 and V3-A09. JOURNEY_PLAN.json now makes the browser-observable connected paths mandatory, with exact case IDs, shared object/episode continuity, timing and permitted terminal branches. A seeded final state or unrelated independently passing fixtures cannot be called a completed connected journey.

Do not rerun or recount an action simply because two journeys reference it. Record one genuine attempt with its object IDs, timeline and evidence, and reference it from all applicable cases/criteria/journeys. If a distinct negative branch needs a new object, label that branch rather than pretending it is the original object.

CFE3-009 now collects the demo-notice inventory across the run and closes after final reconciliation. This addresses the difference between checking a few representative pages and the source requirement for product screens. It does not claim exhaustive backend route enumeration.

## Deduplication decisions

- Kept role/field variants under one case when the same rule is being tested (for example eight role approvals). Every variant must still be observed and reported.
- Kept positive workflow, stale/replay rejection and preservation checks distinct where they test different state transitions or failure boundaries.
- Grouped related cross-domain invariants in one new case where appropriate: clinical catalog snapshots, current-revision acknowledgements and draft-versus-sign review version conflicts.
- Retained separately implemented laboratory versus imaging publication checks: similar wording does not establish identical permissions or persistence code.
- Added no extra numbered end-to-end journey tests; composition uses existing IDs and genuine evidence.
- Verified unique IDs/titles and no identical step-plus-criterion body. This mechanical check supplements the manual semantic review; it is not a mathematical proof of no overlap.

## Uncertain rules and non-CUA boundaries

No new application feature or stricter business policy was invented. The source does not fix every duration/quantity limit, exact nursing-state graph, all specialist administration exceptions or every communication scope. Executors must record the supported rule/visible controls before testing those conditional boundaries. An unknown required rule/fixture is a documented blocker, never an assumed pass.

The audit deliberately did not assert that all new lab/medication/imaging authoring must be forbidden after encounter completion: the source explicitly specifies completion restrictions for SOAP/diagnoses and allowed downstream processing, but does not fully enumerate all order-authoring eligibility rules. Actual order-state rules must not be invented.

Only CUA executes. Database transactions/constraints, arbitrary forged POST/CSRF cases, password storage, real concurrent serialization, server restarts, migrations, hosted secret/cookie/configuration and protected database-file hashes remain outside this run. The 20 reference technical items are not queued, not counted and not an execution prerequisite. Full A-14 and full V3-A09 cannot be claimed verified from browser evidence alone.

The source exclusions remain intact: no real clinical decisions/orders/payments, clinical AI, external labs/pharmacies/payers, FHIR/PACS/DICOM, visitor sandbox/reset, email recovery, new working-hours/early-check-in policies, autosave, note addenda or complete AVS. Early imaging start remains explicitly allowed.

## Use and migrate

Use the revision 1.1.0 package and matching prompt together. Original 001–260 IDs are preserved; new IDs start at 261. Read migration_map.csv before resuming an older run. Unchanged cases can reuse old results only after actual environment/evidence checks. Strengthened cases require the new observations, preserving earlier attempts and avoiding duplicate writes. Newly added cases start NOT_RUN.

This is a source-based test-design audit, not a claim that the application implements the features, that every possible input combination was enumerated, or that the tests have passed.
