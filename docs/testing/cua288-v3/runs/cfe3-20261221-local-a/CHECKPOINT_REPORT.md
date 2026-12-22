# CUA checkpoint — 234 closed

| Status | Cases |
| --- | ---: |
| PASS | 203 |
| FAIL | 11 |
| BLOCKED | 20 |
| IN_PROGRESS | 2 |
| NOT_RUN | 52 |
| Total frozen cases | 288 |

Coverage is partial and nonsequential. A closed case has a recorded PASS, FAIL or BLOCKED verdict; it does not necessarily have complete verification. Overall pass coverage is 70.49%. The conclusive pass rate is 94.86%. The previous verified archive is `d5c295636264b198fbeb6588c00ffe073e240bdf`.

This checkpoint adds ten case conclusions: five PASS and five BLOCKED. The frozen suite is unchanged and package validation passed. All application interaction used connected Chrome CUA.

## This batch

| Case | Status | Observation and detailed record |
| --- | --- | --- |
| CFE3-144 | PASS | The saved r1 catalog snapshot was rejected after r2 became active. The old draft and new catalog remained unchanged. [Attempt](attempts/CFE3-144/attempt-001.json) · [Screenshots](evidence/CFE3-144/) |
| CFE3-147 | PASS | Missing identity and a future collection timestamp were rejected. The original pending specimen remained eligible. [Attempt](attempts/CFE3-147/attempt-001.json) · [Screenshots](evidence/CFE3-147/) |
| CFE3-149 | PASS | A received specimen was rejected and recollected with a distinct accession. The old rejection reason and audit history remained. [Attempt](attempts/CFE3-149/attempt-001.json) · [Screenshots](evidence/CFE3-149/) |
| CFE3-150 | BLOCKED | Blocked: two independently authenticated role sessions are needed for cancellation while retaining a genuine Nurse collection form. [Attempt](attempts/CFE3-150/attempt-001.json) · [Screenshots](evidence/CFE3-150/) |
| CFE3-151 | BLOCKED | Numeric persistence and structured preview were verified. Complete type coverage is blocked by the unavailable valid categorical fixture. [Attempt](attempts/CFE3-151/attempt-001.json) · [Screenshots](evidence/CFE3-151/) |
| CFE3-152 | BLOCKED | Numeric, unit and required numeric-component checks were verified. The categorical validation variant remains blocked. [Attempt](attempts/CFE3-152/attempt-001.json) · [Screenshots](evidence/CFE3-152/) |
| CFE3-157 | PASS | A released report was visible to its patient before ordinary withdrawal. The same patient link became inaccessible; prior staff history remained. [Attempt](attempts/CFE3-157/attempt-001.json) · [Screenshots](evidence/CFE3-157/) |
| CFE3-158 | PASS | A released report was visible before context-error withdrawal. The patient link became inaccessible, physician payloads were withheld, and authorized Lab history retained the reason and prior revision. [Attempt](attempts/CFE3-158/attempt-001.json) · [Screenshots](evidence/CFE3-158/) |
| CFE3-161 | BLOCKED | Blocked: no legitimate inactive ordering physician fixture or authenticated covering physician is available. [Attempt](attempts/CFE3-161/attempt-001.json) · [Screenshots](evidence/CFE3-161/) |
| CFE3-162 | BLOCKED | Blocked: the second approved Lab Staff account has no available existing credential or independent session. [Attempt](attempts/CFE3-162/attempt-001.json) · [Screenshots](evidence/CFE3-162/) |

## Resume

The same isolated instance remains in use: `cfe3-local-c17488af629b`, source `f7e171e0f25606b3635aae36fde1102493d68789`, `http://127.0.0.1:8015/`, America/Chicago. The application clock was about 03:57 CST on December 22. The original run ID is retained. The current browser session is patient2.demo on the laboratory results list.

Next: CFE3-164 and the remaining medication/pharmacy cases. Read the frozen steps and current fixture ledger before mutations. CFE3-008/009 await final inventory. No full-suite or full-journey PASS is claimed.

Both existing Patient2 laboratory orders are now terminal Withdrawn, revision 2. Order `991ec06f` has an ordinary report-error withdrawal; its rejected first specimen, recollected second specimen and historical 15.71 result remain. Order `4e435ed0` has a context-error withdrawal; its prior 15.82 payload is retained in authorized Lab history and withheld from the responsible Physician view. Patient2 actually viewed both released results at `/portal/results/7/` and `/portal/results/6/` before withdrawal. The same links are now restricted. No acknowledgement was added. Do not repeat withdrawal or publication to recreate evidence.

The stale catalog draft `c7af5eb7` remains Draft v1, bound to catalog r1, with no specimen. Catalog r2 is active at activation v2; r1 is inactive at activation v3. The old-snapshot review was reopened after an authorized role switch, and its genuine confirmation was submitted once. This is not claimed as a pre-login-token replay or independent-session concurrency test.

## Evidence limitations and preservation

The first catalog activation attempt was rejected because r1 was still active. An accidental reload may have replayed that rejected POST. The unchanged catalog was verified before one successful deactivation and activation. There is no uncertain committed write.

CFE3-151/152 remain BLOCKED_FIXTURE for categorical and other component types. Two mixed-definition preparation attempts returned only a generic catalog error. Numeric-only evidence is not counted as complete type coverage. No hidden schema, application source, API or database was used to substitute for CUA.

The first result timestamp was copied from the receipt time displayed to seconds; the application rejected it when valid result data was submitted. Fractional seconds could explain this, but that is an inference. Numeric and unit rejection checks were then repeated with the already accepted 03:49 CST timestamp to isolate the validation condition. CFE3-152 screenshot 03 has a misleading `valid-time` filename; it captures the earlier unsuitable timestamp. Screenshots 06–09 are the decisive accepted-time checks. No successful invalid write or duplicate publication occurred.

CFE3-150 requires two independent role sessions. CFE3-162 requires the existing secondary Lab credential and an independent session. CFE3-161 requires an inactive-author fixture and covering-physician credentials. The primary physician was not deactivated and no credential was guessed or reset.

The existing CFE3-141 failure and earlier CFE3-247 screenshot-loss limitation remain unchanged. Previous attempts and remote evidence are preserved. Credentials, databases and setup archives are excluded. This is an evidence-only branch; no merge or deployment is performed. Technical verification remains outside the CUA-only scope.
