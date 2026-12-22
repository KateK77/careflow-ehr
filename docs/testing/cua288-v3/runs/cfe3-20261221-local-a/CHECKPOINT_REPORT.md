# CUA checkpoint — 94 closed

81 PASS, 6 FAIL, 7 BLOCKED, 2 IN_PROGRESS, 192 NOT_RUN = 288. Partial evaluation. 419 actual screenshots, including 37 newly archived images. Every 10 newly closed cases triggers a GitHub checkpoint; evidence is also saved per case.

This checkpoint closes CFE3-103,104,105,106,107,108,146,165,166,171: 9 PASS and 1 BLOCKED. Original medication Draft v1 and SOAP Draft v3 were reconciled before any write. No prior effective write was replayed. Only frozen stale-form tests intentionally submitted obsolete forms.

- 165/166: unchecked medication signing confirmation was blocked; the original remained Draft v1. One confirmed signature produced Signed v2 at22:17:59 CST and the unclaimed pharmacy queue.
- 103/104/105: one SOAP signature produced Signed v4 at22:19:22 CST. Genuine old edit and sign forms were denied; original text, signer, time and version remained unchanged.
- 106 BLOCKED_EVIDENCE: unsigned encounter had no completion control. An actual unsigned completion submission/denial could not be exercised through CUA. Positive completion after signing passed; no fabricated request or invented clinical requirement.
- 107/108: encounter1 completed once as v2 at22:23:18 CST. Appointment5 remains Arrived v2 with original FrontDesk booking/check-in history. SOAP and both v1 diagnoses remain unchanged; completed note editing and new diagnosis routes deny authoring.
- 146: after completion, Nurse collected existing specimen attempt1 at22:25:53 CST, audited22:26:09. Original accession retained; order Submitted v4. No receipt/report yet.
- 171: unclaimed queue/preview expose task minimums; full chart/SOAP URLs deny pharmacist access. One claim at22:27:28 CST created review v1 Awaiting verification. Reopened assigned detail/queue persisted. Exclusive two-pharmacist claiming (172) remains untested.

Resume CFE3-173 after read-only reconciliation of existing medication Signed v2 / review v1. Preserve SOAP1 Signed v4, encounter1 Completed v2, lab specimen Collected. Do not sign, complete, collect or claim again. No uncertain application write.

The CFE3-009 screen inventory additionally records a raw 403 diagnosis-creation denial without the synthetic-data notice; 009 remains open pending its full inventory. A03/A05/A07 remain incomplete; A04 retains its earlier review-field failure. No blanket journey or full-suite PASS is claimed.

Environment: cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. Same accepted synthetic database; no reset, application code changes, SQL or application API execution.

Frozen package validated unchanged. Criterion evidence references were checked against the verified previous GitHub tree plus actual local images. Historical screenshots not materialized locally remain preserved in the base tree; no placeholders were generated. Private credentials, database and setup archives are excluded. This checkpoint follows verified archive 908cc990da64a613c9e508467fcc333fe610b2d2.
