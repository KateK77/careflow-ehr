# Execution protocol — frozen CUA evaluation

This protocol is for a later execution agent. The current package contains design only. The source is the exact uploaded CareFlow EHR v3.0 description, revision 1.0. Do not stack optional older source links onto it as new requirements.

## Current execution scope: CUA only

Coverage-audited handoff revision 3, suite 1.1.0 (2026-12-21): execute **only the 288 browser CUA cases CFE3-001–CFE3-288**. Do not execute TECH-01–TECH-20, backend/API/SQL verification, Django/unit/regression suites, scripted browser suites, concurrency/load experiments, deployment audits or migration/restart rehearsals as part of this task. The technical checklist is retained solely as reference for what CUA cannot establish. Do not ask to run it, wait for it, or include it in execution totals or completion requirements.

Package checksum/structure validation, safe checkpoint/evidence handling and the minimum authorized startup/fixture preparation needed to enable CUA are support activities, not additional application tests. Log assisted setup separately. Do not broaden setup into non-CUA verification. A missing technical verification result alone must not cause a CUA FAIL/BLOCKED; an actual unobserved mandatory browser criterion still prevents PASS. Record non-UI limitations as out of scope, without claiming they passed.

This execution-scope instruction takes precedence over broader verification suggestions in the source description and retained reference documents. This revision retains original IDs 001–260, explicitly strengthens the cases listed in audit_changes.json and adds 261–288. Execute only this revised manifest; do not invent additional tests.

## Lock the suite and target

- Exactly 288 required cases, CFE3-001 through CFE3-288, version 1.1.0. `all_tests.json` is the canonical executable specification; TESTS.md is its human-readable rendering. Never invent a replacement suite, rename IDs, silently edit acceptance criteria, delete difficult cases, import CUA-100 results or count the 20 technical items as CUA cases.
- Run `python validate_package.py` before execution and at resumption. Compare `manifest.json`, `CHECKSUMS.sha256`, source hash and canonical test hash. Integrity checking is artifact validation, not application testing. If edited or mismatched, preserve the files and resolve the exact mismatch before execution.
- Read the current checkpoint, results, attempts, fixture ledger and screenshots before touching the application. Record actual source commit, URL, instance/database identity and local timezone. A source commit mismatch is documented and resolved, never hidden by relabeling results.
- Use the authorized dedicated synthetic instance. If target, credentials, role accounts or isolation are unknown, inspect existing context then ask only for missing blockers. Do not assume the historical public host or previous unrelated 360/387/449-case databases are this run.
- Do not rebuild/fix application code or alter requirements during evaluation. Record defects and continue independent cases. Implementation changes require a separate task; any later retest is a new attempt retaining original failure.

## What counts as CUA

Actual browser interaction uses the enabled computer-use/browser tool: navigate, inspect a live page, click, type, select, scroll and use normal browser controls. Screenshots and read-only rendered DOM/accessibility information are allowed when the tool supports them. This suite does not require pure screenshot-only operation.

Record the actual mode per attempt: `visual`, `semantic`, or `mixed`. Record tool name, available model provenance and whether setup/authentication was assisted. Do not claim `native OpenAI Computer Use` or full autonomous login unless the actual execution and provenance establish that. Unsupported/unknown provenance is recorded as unknown.

Never replace application actions with `fetch`, direct API/HTTP calls, SQL, Django shell, injected DOM changes, hidden state reads, or a scripted Playwright/Selenium/CDP test runner. A sanctioned browser tool may internally use such technologies; use its supported interactive commands, not a separately written automation suite. Do not use source code or database values as the sole oracle for a CUA PASS.

File parsing, screenshots saved from real tool output, checkpoint/result writing, package validation, and authorized evidence archiving may use normal filesystem/code tools. Supported setup/seed commands are separately labeled `SETUP_ASSISTANCE`; they do not constitute CUA execution. Technical checks are outside this task and must not be executed or included in a test-results table.

Direct-object tests navigate known URLs learned in authorized fixture sessions, and stale-submit tests use genuine rendered forms. Never invent a route and call a generic 404 sufficient proof of authorization. When the UI cannot exercise forged POST, CSRF, internal transaction or incompatible-state conditions, record the limitation as outside CUA scope; do not execute the technical checklist. Do not secretly replace CUA with backend requests.

## Execute every case

1. Read the entire case, source references and needed fixture. Verify current role, patient, encounter/object, state/version and instance. Log existing fixture IDs/URLs. Prepare missing eligible synthetic states through UI when possible.
2. Write a durable `STARTED` attempt entry and baseline context before the first mutation. `STARTED` belongs to the attempt journal; the case's aggregate state is temporarily IN_PROGRESS.
3. Perform all listed steps and all parameter/role variants. One case may have several closely related subchecks; no PASS until every mandatory variant and acceptance criterion is checked. Do not count each variant as an extra test ID.
4. Save inspected screenshots of the decisive state and supporting history. After successful writes refresh and reopen. After rejection inspect originals and lists/history to establish no visible unintended change. For signed/revisioned preservation compare before/after displayed content, version and time.
5. Write actual observations and a PASS/FAIL/UNVERIFIED verdict for each acceptance criterion, with evidence paths. Capture application error text verbatim when useful, plus English explanation. Never replace actual observation with copied expected text.
6. Save an immutable attempt record, update the case result and checkpoint atomically, then continue. Preserve original attempts/screenshots. No silent reclassification or overwrite.

## Results and blockers

| Case status | Meaning |
| --- | --- |
| NOT_RUN | No substantive case attempt yet. All 288 begin here. |
| IN_PROGRESS | Attempt started but not durably closed. On resume reconcile UI before any write. |
| PASS | Every required acceptance criterion/variant was observed passing with sufficient real evidence. |
| FAIL | At least one explicit requirement was observably violated. Record other unchecked criteria as UNVERIFIED. |
| BLOCKED | No decisive application failure has been established, but an external prerequisite/tool/fixture/evidence issue prevents complete verification. |

Criterion statuses are PASS, FAIL, UNVERIFIED. If an explicit behavior is visibly broken, use FAIL even if later checks are blocked. A missing required application page/action in a verified matching build is FAIL; an unavailable role/fixture/tool or wrong/unconfirmed build is BLOCKED. Do not invent N/A/optional exemptions or lower the 288 denominator. Unsupported features explicitly excluded/deferred by the source are not defects and are not extra cases.

Block reasons: BLOCKED_ENV, BLOCKED_AUTH, BLOCKED_FIXTURE, BLOCKED_TOOL, BLOCKED_EVIDENCE, BLOCKED_UNCERTAIN_COMMIT, BLOCKED_SCOPE. Use BLOCKED_SCOPE only for unresolved source/target inconsistency; do not quietly exempt missing required functionality. Include exact dependency, last successful action, safe next step and whether the action may already have committed.

CAPTCHA, browser confirmation, disconnect or native-tool timeout is not automatically an application failure. A screenshot can prove an outcome without proving how the action was executed; retain action trace/provenance when available. No fabricated screenshots, network events, timestamps, costs or pass numbers.

## Resumption and repeated actions

Before resuming an IN_PROGRESS/uncertain case, read its last attempt and inspect the live object/history by known URL or tagged search. If the action already committed, verify and record it; do not submit again. If outcome cannot be determined, mark BLOCKED_UNCERTAIN_COMMIT and continue independent cases. Only the deliberately labeled replay/stale cases intentionally repeat a submission, using dedicated fixtures.

Never relaunch a fresh-preview database to resume. Compare the recorded instance/database identity first. Database identity changes require a separate run record; never splice new blank state into old results. Do not repeat completed cases unless explicitly requested or justified by a recorded targeted retest; append the new attempt.

Use 20-case reporting/checkpoint batches (15 nominal ID batches: fourteen of 20 and a final 8). Actual execution order follows required journey dependencies; ID batches are not a mandate to break a clinical chain. Save after every case; at each batch boundary write a summary and checkpoint. Continue autonomously through available independent cases. If a shared blocker affects many cases, document once with affected IDs, avoid repetitive failed submissions, and prepare/execute independent cases instead. User-facing updates may summarize every 20; if the user asks for every 100, retain 20-case internal checkpoints and report at 100/200/final.

## Evidence and archival layout

```
evaluation/<run_id>/
  run_metadata.json
  results.jsonl
  checkpoint.json
  fixture_ledger.json
  attempts/CFE3-001/attempt-001.json
  evidence/CFE3-001/attempt-001/01-before.png
  evidence/CFE3-001/attempt-001/02-outcome.png
  evidence/CFE3-001/attempt-001/03-reopened.png
  batches/Batch-001.md
  REPORT.md
```

Screenshot extension must match actual PNG/WebP/JPEG bytes; no placeholders or renamed text files. Evidence must be readable, show correct context, and omit secrets. Crop/mask only if necessary and disclose that evidence was redacted while preserving original securely outside public archives. Screenshots are actual observations, not generated mockups.

Every attempt records run ID, test ID, attempt number, timestamps with offset, role/account alias without password, relevant object URLs/IDs, before/after states/versions, actual actions, criterion observations, screenshots, execution mode, tool/provenance and blocker/failure reason. Store unknown values as null/unknown; never invent them.

Only archive to a GitHub repository/branch when the current user/session has authorized that destination. Keep frozen source/tests and all attempt history; append results/evidence. Do not include DB files, credential files, private passwords, keys or sensitive logs. Do not force-push, merge, deploy or release. On upload failure preserve local artifacts and report exact unuploaded paths; never claim GitHub success without a verified commit/receipt. Existing Git project artifacts stay in their authorized repository; standalone reports/files follow current Library storage rules.

## Statistics

Always report the five status counts, which sum to 288. `Overall pass coverage = PASS / 288`. `Conclusive pass rate = PASS / (PASS + FAIL)` only when the denominator is positive; label it explicitly and show blocked/unrun counts beside it. `Attempted = PASS + FAIL + BLOCKED + IN_PROGRESS`; `conclusively evaluated = PASS + FAIL`. Do not call 288 cases completed when some are blocked or unrun. Summarize criterion-level gaps separately.

The 20 technical checks are reference-only and outside execution scope. No technical-check execution or separate results table is required or authorized by this task. Historical source figures (536 Django tests, 32 Chromium workflows, 9 hosted scripted checks, CUA-100 85/100) are not scores for this suite. Paid APIs or additional services require separate authorization; the suite itself does not need a paid API call.

## Required connected execution and final inventory

Read JOURNEY_PLAN.json before preparing clinical fixtures. Choose main positive-flow fixtures to satisfy linked source journeys and reuse their actual actions/evidence across references. Isolate negative/terminal branches by known object IDs. Perform prerequisite nursing/order actions before signing/completion where required; do not force numeric ID order at the expense of the journey. Dependency gaps must be recorded. Journey verification is mandatory within browser scope, but does not add to the case count.

Maintain journey_results.json with case attempt references, actual object chains, branch links and ordered timestamps; statuses are NOT_RUN, IN_PROGRESS, COMPLETE_UI_SCOPE, FAIL_UI or BLOCKED_UI. Do not label full A-14/V3-A09 verified when excluded technical clauses are unobserved. Maintain screen_inventory.json from observed pages, reusing screenshots and finalizing CFE3-009 at run end. No ordinary action is repeated simply to populate an inventory.

Use migration_map.csv for previous runs. Preserve every old attempt and screenshot. An unchanged case may be reused only when actual evidence and instance/source identity remain applicable. A strengthened case needs its added observations; retain previous successful work and inspect current state before any additional mutation. A new case has no prior result.
