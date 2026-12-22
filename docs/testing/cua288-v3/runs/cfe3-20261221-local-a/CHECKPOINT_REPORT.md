# CUA checkpoint — 244 closed

209 PASS, 12 FAIL, 23 BLOCKED, 2 IN_PROGRESS and 42 NOT_RUN = 288 frozen cases. Closed means a recorded verdict, including blockers; it does not mean all criteria were verified. Overall pass coverage is 72.57%; the conclusive pass rate is 94.57% (209/221).

This checkpoint adds ten cases: 164, 172, 180, 181, 182, 215, 269, 270, 272 and 275 — six PASS, one FAIL and three BLOCKED. The previous verified archive is `83cfa55ed77d2dfc41ec06a55c785d7b0956047d`. Application interaction used only connected Chrome CUA; the frozen suite was not regenerated.

## Main findings

- Explicit report release worked: current corrected revision 3 was invisible before release, visible to its bound patient after one release, and denied to another patient at the same observed URL.
- Medication signature and laboratory publication resisted genuine old editable forms. Original values, versions, actors, timestamps and prior history remained unchanged.
- CFE3-164 failed the frozen optional-instructions acceptance clause: the otherwise valid empty-instructions draft was blocked as required. Other required fields were omitted individually, and invalid duration/quantity boundaries were rejected. C-27 describes composing instructions but does not explicitly label them optional; the failure is specifically against frozen AC04.
- CFE3-172 and CFE3-215 remain blocked by unavailable second actor credentials and independent authenticated sessions. No same-actor test was substituted for a distinct losing claimant.
- CFE3-269 demonstrated safe ordinary stale collection and one active attempt, but the required different-accession variant cannot be entered through the UI. It remains BLOCKED_FIXTURE.

## Case results

### CFE3-164 — FAIL

Medication draft required fields and quantity validation

- **CFE3-164-AC01 — PASS**: Individually omitted catalog, dose, route, frequency, duration, quantity and fictional-data confirmation with all other inputs valid. Each was clearly rejected by native validation. Negative duration and quantity were separately rejected; zero duration and zero quantity each received server >=1 error.
- **CFE3-164-AC02 — PASS**: Every omission retained other inputs. Server zero-boundary rejections retained catalog r2, dose2 demo units, oral/daily, the valid counterpart numeric field, tagged instructions and confirmation. Corrected valid control saved exactly once and reopened as dedicated Draft v1.
- **CFE3-164-AC03 — PASS**: No signature action was performed during validation. Only the final valid control created order025628d4, Draft v1 with a single creation event at04:11:24CST. Pre-existing f8bebadc remained Draft v1.
- **CFE3-164-AC04 — FAIL**: All eight rendered required controls were explicitly omitted one at a time. Instructions was required=true and an otherwise valid empty-instructions draft was blocked with 'Please fill out this field', contrary to the frozen optional-instructions acceptance clause. C-27 lists composing instructions without explicitly stating optionality; the failure is against frozen AC04, not an invented source quotation.

### CFE3-172 — BLOCKED

Pharmacist claim is exclusive

- **CFE3-172-AC01 — UNVERIFIED**: One assigned pharmacist after competing claim remains unverified: genuine unclaimed order025628d4 and claim form observed as pharmacist.demo, but no authorized second pharmacist session could be established. Claim was not submitted; same-actor replay is not substituted.
- **CFE3-172-AC02 — UNVERIFIED**: Losing claimant cannot alter or dispense remains unverified: genuine unclaimed order025628d4 and claim form observed as pharmacist.demo, but no authorized second pharmacist session could be established. Claim was not submitted; same-actor replay is not substituted.

### CFE3-180 — PASS

Unreleased laboratory result denied by patient URL

- **CFE3-180-AC01 — PASS**: Physician verified Patient1 order f94e6412 current Corrected revision 3, SYN-A 24.70 demo-U, published 01:48:55 CST. The same revision remained in the explicit release queue. Bound patient1.demo opened the observed results list: no released reports and no r3 content.
- **CFE3-180-AC02 — PASS**: Already-published r3 was absent from the bound patient list before any release action. The frozen case explicitly permits the observed list route; no result ID was guessed.

### CFE3-181 — PASS

Explicitly released eligible lab revision visible

- **CFE3-181-AC01 — PASS**: Physician released Demo01 current Corrected r3 exactly once. Reload retained Released. Bound patient1.demo followed actual list link /portal/results/5/ and refreshed: SYN-A 24.70 demo-U, Corrected 2026-12-22 01:48 CST. Foreign patient2.demo was denied the same observed URL; owner content remained unchanged.
- **CFE3-181-AC02 — PASS**: Current corrected r3 was independently absent before release (CFE3-180), then explicitly released. Earlier r2 release did not automatically expose r3. Withdrawn Patient2 reports remained absent, as independently verified in CFE3-157/158; no withdrawn revision was assumed eligible or released here.

### CFE3-182 — PASS

Foreign released lab result still denied

- **CFE3-182-AC01 — PASS**: Bound owner for this case is Patient B=patient1.demo; foreign Patient A=patient2.demo. After actual release to Patient1 and observed result5 URL, Patient2 opened that exact URL and saw only 'This page is unavailable', without report values or patient identity.
- **CFE3-182-AC02 — PASS**: Patient1 viewed and refreshed result5; Patient2 was denied. Signing back into Patient1 and reopening showed the same Corrected 24.70 demo-U, establishing patient-specific release without modification.

### CFE3-215 — BLOCKED

Conflicting radiology assignment cannot steal ownership

- **CFE3-215-AC01 — UNVERIFIED**: Radiology workspace shows no signed orders waiting assignment and completed own examinations1–3. A second distinct authorized radiology actor cannot be established. Competing assignment, loser authorship denial and stale conflict were not attempted; no same-actor substitute or existing-assignment mutation.
- **CFE3-215-AC02 — UNVERIFIED**: Radiology workspace shows no signed orders waiting assignment and completed own examinations1–3. A second distinct authorized radiology actor cannot be established. Competing assignment, loser authorship denial and stale conflict were not attempted; no same-actor substitute or existing-assignment mutation.
- **CFE3-215-AC03 — UNVERIFIED**: Radiology workspace shows no signed orders waiting assignment and completed own examinations1–3. A second distinct authorized radiology actor cannot be established. Competing assignment, loser authorship denial and stale conflict were not attempted; no same-actor substitute or existing-assignment mutation.

### CFE3-269 — BLOCKED

Competing specimen collection creates only one active attempt

- **CFE3-269-AC01 — PASS**: Two genuine Nurse collection forms loaded at orderv2. First collected attempt1; second old form was denied 'This laboratory record changed. Reload before retrying.' Reopened currentv3 shows exactly one Collected attempt, accession d15a25dd-98eb-4aac-98b0-8e501b772082, collected04:15:10 and recorded04:15:23CST. No new-attempt/recollection control offered while active.
- **CFE3-269-AC02 — UNVERIFIED**: Ordinary stale collection was safely rejected without accession replacement or a second attempt. Required distinct-accession variant remains unverified because both genuine forms have only identity checks and timestamp, no editable accession. No hidden-field/DOM/API manipulation substituted; normal recollection is not misreported as duplicate-command evidence.

### CFE3-270 — PASS

Rejected specimen cannot continue through a stale result-processing form

- **CFE3-270-AC01 — PASS**: Held genuine assigned Lab result editor atv6 for Received attempt1. Fresh rejection was initially refused because a draft must first be explicitly abandoned. Per documented UI workflow, abandoned r1 then rejected specimen at04:18:05. Original editor submitted valid numeric27.01/27.02 and performed04:17:00; denied record-changed. Reopenedv8 retained Rejected attempt and abandoned r1, no current publication. The rejection exercised combined version/state protection after prerequisite abandonment, not rejection in isolation.
- **CFE3-270-AC02 — PASS**: Rejected accessiond15a25dd/history and reason remained. Authorized Nurse Prepare recollection created only attempt2 Pending with distinct accessiondf17ea43-bb1b-45f6-beb2-0053dca0930c at04:19:02; refreshed history preserved attempt1 Rejected and no publication. Legitimate recollection is explicitly distinguished from replay.

### CFE3-272 — PASS

Lab draft form cannot overwrite a published report

- **CFE3-272-AC01 — PASS**: Dedicated11c47f7c current r2 Final stayed SYN-A27.20demo-U/SYN-B27.21demo-V, lab.demo, published04:20:49CST, orderFulfilledv14 after old editor submitted99.20/99.21. Prior r1Abandoned and rejected attempt1 remained; current publication uses distinct Received attempt2df17ea43, performed04:20:11.
- **CFE3-272-AC02 — PASS**: Genuine editor loaded before publication atv13. Other same-Lab tab previewed and published once. Old editor submitted changed valid numeric values and was denied 'This laboratory record changed. Reload before retrying.' Refreshed workflow and report history show only r1Abandoned/r2Final, no r3 or silent correction.

### CFE3-275 — PASS

Signed medication resists an old editable draft form

- **CFE3-275-AC01 — PASS**: After genuine old editable form submitted changed dose3/instructions, current order025628d4 remained Signed v2, catalog SYN-C174A-163 r2/12 demo units, dose2, duration1, quantity2, original CFE3-164 instructions and signing time04:12:22CST. Only creation v1 and signature v2 remained in history.
- **CFE3-275-AC02 — PASS**: Old edit form was opened before signing in a second same-physician tab; submission after signature was denied with 'This record changed. Reload before trying again.' No silent rewrite, extra version or history entry occurred.

## Resume without duplicate submissions

Continue the same isolated instance `cfe3-local-c17488af629b`, source `f7e171e0f25606b3635aae36fde1102493d68789`, at `http://127.0.0.1:8015/`, America/Chicago. The run ID remains `cfe3-20261221-local-a`. The application clock was approximately 04:21 CST on December 22. The current main tab is lab.demo on report history for order 11c47f7c. Temporary stale-form tabs have been closed.

Medication 025628d4 is Signed v2 and still unclaimed. Do not sign or claim it again merely to recover evidence. Original medication f8bebadc remains Draft v1. Patient1 f94e6412 r3 has already been released; do not release it again. The observed patient URL is `/portal/results/5/`.

Laboratory 11c47f7c is Fulfilled v14 with Final r2, 27.20 demo-U / 27.21 demo-V, published at 04:20:49 CST. It has not been acknowledged or released. Attempt1 is Rejected and report r1 Abandoned. Legitimate recollection attempt2 has its own accession and is Received. Preserve both histories. CFE3-270 followed the explicit prerequisite to abandon a draft before rejection, so its stale denial demonstrates the combined version/state protection after abandonment and rejection; it is not claimed as isolated rejection while a current draft remains active.

The ten newly closed cases include only intentional transitions required by their frozen workflow. Failed validations and expected stale denials did not create duplicate records. A direct Lab visit before assignment returned a 404, followed by normal queue claim; no hidden/API route access was used. All successful writes were reopened. No uncertain commits remain.

Review the remaining frozen cases beginning with 005/006/010 and registration gaps. Cases 008/009 await final inventory. Do not infer a whole-suite or journey PASS. Earlier FAIL/BLOCKED verdicts and the CFE3-247 lost-original-screenshot limitation remain unchanged. Every additional ten closed cases must be committed and remotely verified.

## Evidence preservation

Per-case attempts map each criterion to observations and screenshots. All earlier remote evidence is preserved, including files absent from the local scratch copy. Credentials, databases and setup archives are excluded. Only the evaluation branch is updated; no merge or deployment is performed. File integrity checks are archival checks, not application test substitutes.
