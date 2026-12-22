# Separate technical verification — reference only; excluded from the 288-case CUA execution

These 20 items are a retained reference only. The user has explicitly requested CUA-only execution: DO NOT EXECUTE TECH-01–TECH-20, seek permission to run them, or wait for them in this task. They identify what browser evidence cannot establish and are outside this run, not failures, blockers, pending CUA tasks or passes. Do not include them in a results table or denominator. No cryptographic attacks, credential recovery, production stress testing, real patient data or real transactions are required.

A CUA PASS proves the stated browser-observable criteria only. It does not certify backend transactions, exhaustive security, production concurrency, accessibility compliance, clinical readiness or the entire requirement.

## TECH-01 — Architecture and schema consistency

**Requirements:** V3-16,C-55  
**Evidence class:** Engineering verification, not CUA  
**Initial status:** UNVERIFIED

On a new disposable synthetic technical database, inspect the documented Django/modules/schema configuration, run project-supported checks and migration consistency commands, and record exact source commit and command results. Do not execute on an accepted database.

## TECH-02 — Registration atomicity and database uniqueness

**Requirements:** V3-05,V3-06,V3-07,V3-16,C-04,C-48  
**Evidence class:** Automated functional regression  
**Initial status:** UNVERIFIED

Use established regression tests on new disposable databases to verify case-insensitive username/MRN uniqueness, concurrent registration rollback and no orphan User/Patient/Enrollment/AccountEvent records. UI evidence alone cannot prove hidden rows are absent.

## TECH-03 — Review version and incompatible-state enforcement

**Requirements:** V3-10,V3-16,C-48  
**Evidence class:** Automated functional regression  
**Initial status:** UNVERIFIED

Run existing or separately authorized functional checks of review transaction/version checks, self-review and incompatible binding. Confirm role grant atomicity using synthetic fixtures; do not alter suite cases or accepted account records.

## TECH-04 — Server-side CSRF and session configuration

**Requirements:** V3-17,C-51,V3-A05  
**Evidence class:** Configuration and defensive regression  
**Initial status:** UNVERIFIED

Verify established CSRF/session middleware and expected rejection of missing/invalid CSRF tokens in project-supported security regression tests. Review cookie configuration; no CUA claim for hand-crafted HTTP tests.

## TECH-05 — Password storage and preserved credentials

**Requirements:** V3-17,C-51  
**Evidence class:** Secure implementation review  
**Initial status:** UNVERIFIED

Verify use of supported Django password hashing/validation configuration and normal authentication regression behavior. Do not output hashes/passwords, recover passwords, or change existing credentials. Browser login does not prove storage implementation.

## TECH-06 — Bounded throttling and trusted client-address source

**Requirements:** V3-17  
**Evidence class:** Configuration and isolated regression  
**Initial status:** UNVERIFIED

Review configured identity/address buckets, trusted proxy rules and bounded cleanup. Use isolated established tests for contention and safe limit responses. Do not load-test shared hosting or trust arbitrary forwarded headers.

## TECH-07 — Fresh local preview launch contract

**Requirements:** V3-18,C-53  
**Evidence class:** Operational verification  
**Initial status:** UNVERIFIED

In an explicitly disposable separate launch, verify preview creates a new synthetic DB and receives a private password without hardcoding. Record paths without secrets. Never invoke fresh-preview launcher to resume the CUA database.

## TECH-08 — Hosted fail-closed configuration

**Requirements:** V3-19,V3-20,V3-A08  
**Evidence class:** Deployment verification  
**Initial status:** UNVERIFIED

Inspect authorized hosted configuration for DEBUG false, explicit HTTPS origins/hosts, nondefault secret, secure cookies/CSRF and persistent storage path outside source. Exercise missing/insecure settings only in disposable rehearsals. Never print secret values or change live deployment.

## TECH-09 — HTTPS, secure cookies and static assets

**Requirements:** V3-19,V3-A08  
**Evidence class:** Transport/configuration evidence; separate from CUA  
**Initial status:** UNVERIFIED

Verify actual configured host HTTPS response/cookie attributes and collected locally served static files using authorized deployment tools or normal browser inspection. Record real target and timestamp; historical PythonAnywhere URL is provenance, not automatically the test target.

## TECH-10 — Hosted provisioning and operational limits

**Requirements:** V3-19,V3-20,V3-21  
**Evidence class:** Operations audit  
**Initial status:** UNVERIFIED

Verify new-only initial hosted provisioning and persistent path from authorized operation records; document capacity/renewal and shared-account limitations. No new hosting, paid service, credential publication or visitor isolation claim.

## TECH-11 — Direct request scope and relationship enforcement

**Requirements:** V3-06,C-01,C-03,C-20,C-38,C-47,C-51,V3-A05,A-13  
**Evidence class:** Backend authorization regression  
**Initial status:** UNVERIFIED

Use authorized project regression suites with synthetic users to check GET/POST role/object scopes and mismatched patient/encounter/order IDs. Verify new signup cannot attach to an existing chart via submitted MRN, name, DOB, email, URL parameter or guessed ID. Real UI stale-form submissions are CUA; injected selectors or hand-built HTTP requests are not.

## TECH-12 — Transaction, version and idempotency services

**Requirements:** C-21,C-28,C-40,C-48,A-13  
**Evidence class:** Backend functional/concurrency regression  
**Initial status:** UNVERIFIED

Verify service-level transaction boundaries, expected unique/check constraints and command receipts with disposable regression fixtures. Sequential two-tab CUA demonstrates stale handling, not simultaneous database serialization.

## TECH-13 — Atomic bed and ED occupancy

**Requirements:** C-43,C-44,C-45,C-46,C-48,A-12  
**Evidence class:** Isolated concurrency regression  
**Initial status:** UNVERIFIED

Run isolated existing race/rollback tests for admission, transfer, ED rooming and ED-to-inpatient coordination. Record SQLite limitations and actual concurrency method. Do not infer production capacity from passes.

## TECH-14 — Server-restart durability

**Requirements:** C-47,V3-19  
**Evidence class:** Operational restart plus post-restart CUA observations  
**Initial status:** UNVERIFIED

With explicit control of an isolated persistent instance, save tagged records, stop/restart the same application against the same database, then verify through UI. Record setup/server actions separately; do not run the fresh-preview launcher or restart another users session.

## TECH-15 — Protected database and record preservation

**Requirements:** C-50,C-53,A-14  
**Evidence class:** Read-only preservation audit  
**Initial status:** UNVERIFIED

Before/after isolated QA, record integrity hashes of untouched protected database files when stable snapshots are available, and semantic baselines of signed/published records. Exclude expected changes in the active evaluation DB; account honestly for SQLite WAL/checkpoint activity and legitimate concurrent writes. Never upload DB files.

## TECH-16 — Additive migrations and isolated upgrade rehearsal

**Requirements:** C-50,C-55  
**Evidence class:** Engineering verification  
**Initial status:** UNVERIFIED

Run project-supported migration/upgrade regression on disposable copies only when separately authorized. Preserve original databases and record commands. Do not reset/migrate/reseed any accepted database as a test shortcut.

## TECH-17 — Audit immutability scope and secret exclusion

**Requirements:** C-49,C-53  
**Evidence class:** Read-only audit and artifact review  
**Initial status:** UNVERIFIED

Review application append-only rules and artifact inventory. Distinguish application restrictions from privileged database tamper resistance. Scan proposed archival files for credentials, DBs and sensitive logs before upload; do not rewrite historical payloads.

## TECH-18 — Full regression and provenance reporting

**Requirements:** C-54,C-55,C-56,V3-A09  
**Evidence class:** Engineering and evidence governance  
**Initial status:** UNVERIFIED

Record actual Django checks/regression and scripted browser results as separate evidence categories, with source commit and commands. Keep supplied historical 536/32/9 and CUA-100 figures as historical only. No paid API, merge, deployment or release without separate authorization.

## TECH-19 — Timezone storage and daylight-saving boundaries

**Requirements:** C-50  
**Evidence class:** Time/storage regression  
**Initial status:** UNVERIFIED

Verify timezone-aware persisted timestamps and project-defined ambiguous/nonexistent local time behavior using established tests on a disposable DB. CUA checks displayed configured timezone; it does not prove storage representation.

## TECH-20 — Exact monetary representation

**Requirements:** C-37  
**Evidence class:** Data correctness regression  
**Initial status:** UNVERIFIED

Inspect supported decimal/minor-unit monetary storage and regression tests for precision, amount bounds, global reference uniqueness and reversal atomicity. UI decimal examples alone do not prove every backend amount path.
