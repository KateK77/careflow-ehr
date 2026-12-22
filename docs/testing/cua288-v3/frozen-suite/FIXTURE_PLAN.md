# Synthetic fixture and environment plan

This file specifies preparation, not an executed seed. All names, measurements, medication codes, reports, financial events and patients must be fictional. Do not send real messages, payments, prescriptions, claims or external clinical orders.

## Before the first case

1. Confirm the exact repository/source commit, base URL, active database path or instance identity, clinic timezone, and that the target is a dedicated writable synthetic evaluation instance. Discover existing context first; ask only for missing blocking facts. The historical URL in the source is not automatic authorization to mutate a shared deployment.
2. Record source commit and startup command. The supplied implementation marker is PR #61 / feature/v3-account-registration / f7e171e0f25606b3635aae36fde1102493d68789; a9ae1885ee9a98fad6687697db1fcb2581540c75 is a recorded hosted snapshot. These are provenance, not a command to replace the users checkout. Do not assume main has V3.
3. Provision genuine role accounts only on a NEW isolated synthetic database using existing authorized project fixture/setup tooling if needed. Label that work SETUP_ASSISTANCE. Store credentials privately, never in this package, screenshots, logs or Git. Existing passwords must not be changed.
4. Start/freeze the evaluation instance once and record its persistent database. Source launch command python tools/v3_preview.py --port 8015 creates a fresh database every launch; it must never be used blindly to resume. If that launcher is used for initial disposable setup, establish a supported same-database resume procedure before evaluation.
5. For each case, prepare the listed workflow states via actual UI where possible. Setup through seed commands is explicitly recorded as assisted preparation and cannot establish a CUA result. A clean basic seed does not imply populated advanced queues.
6. Create a durable fixture ledger before mutations: fixture key, patient synthetic MRN, account role (no password), object URLs/visible IDs, current state/version, creation/setup method and owning case. Inspect existing fixtures before preparing a replacement.
7. If the required fixture is absent, prepare it without changing application code or accepted data. If that is not possible, mark BLOCKED_FIXTURE with a concrete missing dependency; do not relax criteria.

## Naming and data

Use run_id such as cfe3-20261221-a (execution date/unique suffix, not a forced test date); short run token at most 8 lowercase alphanumerics. Usernames: cfe.<run_short>.<case_number>.<suffix>, staying within 3–40 allowed characters except intentional boundary tests. The three-character boundary case uses an unused three-character username and checks for collision first.
MRNs use CUA-<RUNSHORT>-<CASE>-<SEQ> within any documented field bound. Payment/reversal references use SYN-<RUNSHORT>-<CASE>-<SEQ>, uppercase letters/digits/hyphens only and globally fresh. Do not reuse original payment reference for reversal.
Names use Fictional <RunToken> / Case<Number>. Optional emails use cua.<token>@example.invalid and are demographic contacts only. Use visibly fictional addresses and no real phone numbers. Valid passwords are private runtime values passing current Django validators; do not copy the deliberately invalid password test string into actual accounts.
Appointment times are derived from the clinic-local execution date, with enough free intervals. Record timezone and explicit supported duration/time limits. No guessed office-hours, early check-in policy, maximum age, prescribing rule, or fixed rate-limit threshold.
For version tests use two genuinely loaded forms. Read the latest winning object after submission. This is a sequential stale-form check, not proof of simultaneous concurrency.
Role sessions use separate supported browser profiles/contexts if available. If not, deliberately log out/in and record the change; preserve stale forms only in cases designed for session changes. Never assume two tabs imply isolated logins.

## Profiles

### GLOBAL

**Actors:** Visitor and authorized role sessions

An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.

### REG

**Actors:** Visitor, Patient, Administrator or FrontDesk observer

Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.

### PENDING

**Actors:** Visitor, two verified Administrators, applicant sessions

Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.

### ACCESS

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only

Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.

### PATIENTS

**Actors:** FrontDesk or permitted patient administrator; Physician observer

Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.

### SCHED

**Actors:** FrontDesk; Physician A/B; relevant patient

Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.

### ENCOUNTER

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed

Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.

### HISTORY

**Actors:** Authorized clinician and owning Physician

Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.

### NURSING

**Actors:** Nurse; owning Physician; Pharmacist for preparation

Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.

### LAB

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator

Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.

### MED

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer

Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.

### PORTAL

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor

Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.

### BILL

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer

Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.

### IMG

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor

Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.

### HOSP

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending

Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.

### CROSS

**Actors:** Only the authorized roles needed for the specific handoff

Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.

## Preserve the run

Use case-owned mutable records. Shared immutable catalog data is permitted only with recorded revisions; catalog-changing tests get dedicated entries. Do not delete fixtures or their history to clean up. Do not overwrite signed notes, publish revisions in place, reset accepted databases or change application behavior to make a test pass.
A missing secret, role, fixture or CUA tool is a blocker, not authorization to weaken access controls. When UI evidence cannot establish an internal fact, leave the corresponding technical item UNVERIFIED.

## Journey-linked preparation

Use JOURNEY_PLAN.json to assign main-chain fixtures before running positive workflows. Case independence means a failed earlier verdict must not stop unrelated work; it does not prohibit reusing the same legitimate patient/episode state for connected acceptance. Seed-only transitions cannot stand in for the CUA actions required by a journey. Preserve documented branch IDs and avoid recreating an already committed action.
