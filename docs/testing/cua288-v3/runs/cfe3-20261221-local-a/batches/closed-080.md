# CareFlow EHR V3 frozen 288-case CUA evaluation — checkpoint 80

This is a partial evaluation: **80 closed (69 PASS, 5 FAIL, 6 BLOCKED), 3 IN_PROGRESS, 205 NOT_RUN**, totaling 288. There are **367 original JPEG screenshots**. Case order follows the frozen journey plan, not a contiguous numeric prefix.

Run: `cfe3-20261221-local-a`; instance: `cfe3-local-c17488af629b`; source: `f7e171e0f25606b3635aae36fde1102493d68789`; target: `http://127.0.0.1:8015/`; timezone: America/Chicago. Suite 1.1.0, handoff revision 3, unchanged canonical test hash `fd130d558f151cf2191385a0501257d654cc5574eb79abfee8a51192bee95a7e`.

## Records and evidence

[results.jsonl](results.jsonl) retains all 288 current case states and per-criterion observations; [attempts](attempts/) preserves attempt history and corrections. [evidence](evidence/) contains actual browser screenshots. [fixture ledger](fixture_ledger.json), [journey results](journey_results.json), [screen inventory](screen_inventory.json), and [checkpoint](checkpoint.json) support safe continuation. Screen inventory and connected journeys remain incomplete; no full-journey pass is implied.

## Since checkpoint 68

125/126 passed nursing assessment and all offered vital-unit variants before encounter creation. 095 passed explicit encounter creation and preserved the original appointment. 109 passed four history categories. 111/112 passed problem lifecycle, uncoded entry and invalid chronology rejection. 113/115 passed primary/secondary diagnoses and resolved-problem linkage; 114 passed rejection of a second primary. 099/100/101 passed SOAP creation, required synthetic consent and draft update history. These are 12 new closed cases, all PASS.

## Failures and blockers

Failures: 003 narrow directory scrolling hides both name and MRN; 026/031 common passwords accepted during signup; 076 chart anchor scrolling hides the identity banner; 085 reschedule history omits the prior interval despite retaining the new time.

Blocked: 042/044/045/046/048 need a second genuine Administrator or special pre-provisioned fixtures; 072 needs a truly empty unfiltered directory. No fixture reset or fabricated empty state was used.

## Safe continuation

060 was reconciled read-only: patient42 remained v2 with original phone and audit events; its interrupted stale Save was not repeated. Preserve patient42 as the A-01 fixture. Main clinical fixture is patient31, appointment4 Cancelled v3, appointment5 Arrived v2, encounter1 In progress v1. Assessment1 and vitals1/2/3 precede the encounter. SOAP note1 remains Draft v2 with the CFE3-101 Plan marker; S/O/A retain CFE3-099 markers.

102 was started by opening two forms, but no field edit or Save was issued. The temporary tab was closed and the main tab returned without saving for archival. Reconcile note1 v2 before creating fresh conflict forms. There is no uncertain application write. 008 and009 remain in progress. Create linked lab and medication orders before encounter signing/completion to preserve A-07 continuity.

## Scope and preservation

All application verdicts come from connected Chrome CUA (mixed visual/semantic). Package checksums, report validation and evidence handling are support activities, not application tests. Technical verification is outside this CUA-only task. Credentials, database files, caches and original archives are excluded. No application code, frozen case definitions, prior repository evaluations, signed notes or existing attempts are overwritten.

GitHub archival is explicitly authorized by the user. Issue [#70](https://github.com/KateK77/careflow-ehr/issues/70); branch `evaluation/careflow-v3-independent-cua-288`. This report does not itself certify remote upload; verify the commit receipt separately.
