# CareFlow EHR V3 — 288 CUA cases, revision 1.1.0

All cases are NOT_RUN. Original CFE3-001–260 IDs remain; CFE3-261–288 are audit additions. Strengthened original cases are identified explicitly. This document is generated from all_tests.json.

Use EXECUTION_PROTOCOL.md and JOURNEY_PLAN.json. Required connected browser journeys reuse these cases and do not add a second denominator. Every variant named in a step is mandatory unless the source explicitly makes that feature conditional; record each variant separately in the criterion observation. Do not execute the retained technical reference checklist.

## CFE3-001 — Landing identity and four entry paths

**Module:** Public website and usability · **Difficulty:** Easy · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-01, V3-02, V3-A01

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-001`. Runtime passwords stay private.

**Steps**

1. Open the configured test base URL signed out
2. Follow each of Staff Sign In, Patient Sign In, Create Patient Account and Apply for Staff Access, returning between visits
3. Inspect the rendered landing and available success/warning/error feedback from this run for typography, neutral surfaces and meaningful feedback styling; reuse real case evidence instead of repeating submissions.

**Acceptance criteria**

- CFE3-001-AC01: Blue primary styling and DEMO — NOT FOR CLINICAL USE notice are visible
- CFE3-001-AC02: Each entry opens the corresponding real page, without a placeholder action
- CFE3-001-AC03: Primary actions are blue, neutral surfaces remain restrained, and success/warning/error feedback is visually distinguishable with readable text; loaded CSS produces the intended layout. This is visible rendering evidence, not server static-asset configuration proof.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-002 — Login and registration scope wording

**Module:** Public website and usability · **Difficulty:** Easy · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-02, V3-12, V3-A06

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-002`. Runtime passwords stay private.

**Steps**

1. Read both login pages and both signup pages
2. Inspect recovery/help links without entering credentials
3. Read signup/application success and help wording for any claim that username/password enrollment itself verifies professional identity or employment.

**Acceptance criteria**

- CFE3-002-AC01: Both logins expose their respective signup path
- CFE3-002-AC02: No required email, verification code, advertised email recovery or public password-change flow
- CFE3-002-AC03: Staff wording does not claim only four staff roles
- CFE3-002-AC04: Enrollment/approval wording does not claim independently verified professional identity or employment merely from account signup.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-003 — Mobile navigation and table containment

**Module:** Public website and usability · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-03, V3-04, V3-A01, C-55

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-003`. Runtime passwords stay private.

**Steps**

1. Use a supported 390x844 viewport or record the actual narrow viewport
2. Open landing, staff menu, patient menu and a populated appointment table
3. Scroll the table horizontally if needed
4. At the same narrow viewport inspect a populated patient directory, grouped demographic form and both registration forms; tab to each required control without submitting extra records.

**Acceptance criteria**

- CFE3-003-AC01: Navigation and primary actions remain reachable
- CFE3-003-AC02: Table scrolling does not create page-wide overflow or hide patient identity
- CFE3-003-AC03: Demo notice remains visible
- CFE3-003-AC04: Patient tables scroll within their container, and grouped identity/contact/consent fields and submit controls stay reachable without page-wide overflow.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-004 — Keyboard navigation and visible focus

**Module:** Public website and usability · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-03, V3-04, V3-A07

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-004`. Runtime passwords stay private.

**Steps**

1. Using keyboard only, traverse landing links, a login form and staff navigation
2. Activate a link and return using normal browser navigation
3. Keyboard-traverse patient signup and staff application through username, both password controls, role where applicable, consent and submit; do not commit a duplicate registration.

**Acceptance criteria**

- CFE3-004-AC01: Focus is visible and follows a usable order
- CFE3-004-AC02: No keyboard trap
- CFE3-004-AC03: Labels and action names remain readable
- CFE3-004-AC04: Both registration paths are keyboard-operable, labels/focus identify required controls, and consent changes only through explicit user action.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-005 — Dashboard figures reconcile with visible data

**Module:** Public website and usability · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-03, C-10

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-005`. Runtime passwords stay private.

**Steps**

1. Sign in as a fixture physician
2. Record dashboard count labels, active filters and local date
3. Follow each supported count link and compare its represented visible list, including pagination
4. Include known appointments/recent encounters for Physician A and B in the fixture ledger; as A compare own agenda and recent-encounter actions with those identities and documented scope.

**Acceptance criteria**

- CFE3-005-AC01: Counts match the same authorized scope and time window
- CFE3-005-AC02: Empty scope shows zero/empty state without invented records
- CFE3-005-AC03: A sees the authorized own schedule and appropriate recent encounters; known B-only restricted schedule/authoring entries are not exposed as A-owned work. Links open the correct patient/encounter and show current status.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-006 — Role and location context in staff shell

**Module:** Public website and usability · **Difficulty:** Easy · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-03, C-02

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-006`. Runtime passwords stay private.

**Steps**

1. Visit each supported staff shell using Administrator, Physician, Nurse, FrontDesk, Lab Staff, Pharmacist, BillingStaff, RadiologyStaff and HospitalOperations fixtures; record one subcheck per role.
2. Inspect current identity, role/location and grouped navigation

**Acceptance criteria**

- CFE3-006-AC01: Displayed identity and role match each session
- CFE3-006-AC02: Navigation reflects supported role responsibilities
- CFE3-006-AC03: Broad permitted read scopes are not mislabeled as failures
- CFE3-006-AC04: All nine staff-role shell subchecks are recorded; a role without a populated advanced queue still shows its real identity, documented location and honest workspace.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-007 — New patient honest empty dashboard

**Module:** Public website and usability · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-03, C-31

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-007`. Runtime passwords stay private.

**Steps**

1. Sign in as an unused patient fixture with no clinical activity
2. Open every patient dashboard section

**Acceptance criteria**

- CFE3-007-AC01: Only the bound fictional identity appears
- CFE3-007-AC02: Missing appointments, results, medications and bills have honest empty states

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-008 — Desktop table and status readability

**Module:** Public website and usability · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-04, V3-15, V3-13

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-008`. Runtime passwords stay private.

**Steps**

1. Use a supported 1440x900 viewport or record actual size
2. Inspect patient directory, appointment list and one structured report preview
3. Inspect a populated demographic detail and edit form, separating patient identity, optional contact/address and emergency-contact groups.

**Acceptance criteria**

- CFE3-008-AC01: MRNs, names and status labels are readable
- CFE3-008-AC02: View Patient actions are clear
- CFE3-008-AC03: Text has no mojibake or raw constraint identifiers
- CFE3-008-AC04: Demographic groups have clear headings/labels and do not conflate clinical registration with account signup.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-009 — Demo notice across representative screen types

**Module:** Public website and usability · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-52, V3-01, C-55

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-009`. Runtime passwords stay private.

**Steps**

1. Visit landing, both sign-ins, both signup pages, staff chart, lab preview, billing detail, hospital detail, patient detail and an access-denied screen
2. Open screen_inventory.json for the run. During all other cases add every encountered application page type/state and role with screenshot reference and notice verdict; reuse those observations rather than revisit actions.
3. Close this case only at the end of the run after reconciling the required page-type inventory with all reachable planned modules. List inaccessible required page types and exact blockers; do not certify unvisited routes.

**Acceptance criteria**

- CFE3-009-AC01: Every visited application screen displays DEMO — NOT FOR CLINICAL USE
- CFE3-009-AC02: Record every route inspected; do not infer unvisited screens passed
- CFE3-009-AC03: Every encountered product screen and every required page type in the planned reachable workflow inventory has recorded demo-notice evidence. A missing notice is FAIL; an unobserved required type prevents a complete PASS. Backend route completeness is not claimed.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-010 — Long synthetic text and readable historical display

**Module:** Public website and usability · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-03, V3-15, C-49

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-010`. Runtime passwords stay private.

**Steps**

1. Open a fixture with a long preserved synthetic comment and a readable audit trail
2. Inspect at desktop and narrow width
3. Reopen the original record

**Acceptance criteria**

- CFE3-010-AC01: Long text wraps or scrolls without breaking actions
- CFE3-010-AC02: Action labels are understandable
- CFE3-010-AC03: Display work has not replaced or truncated stored historical content

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-011 — Valid registration creates a new linked chart

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-05, V3-06, V3-07, V3-A02, V3-16

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-011`. Runtime passwords stay private.

**Steps**

1. Record existing visible patient count and a different patient MRN
2. Register a fresh valid username with a private valid password, matching confirmation and consent
3. Sign in through Patient Portal and refresh
4. As an authorized account reviewer inspect the newly created account/enrollment/event view if exposed and compare username, new chart/MRN, enrollment time and outcome with the signup. Inspect the fictional placeholder values against the documented seed/registration convention.

**Acceptance criteria**

- CFE3-011-AC01: One account can authenticate immediately
- CFE3-011-AC02: One newly bound fictional chart has a new synthetic MRN and fictional placeholders
- CFE3-011-AC03: Existing patient remains distinct
- CFE3-011-AC04: Visible enrollment/account-event information links this registration to its new fictional chart, never the comparison existing patient. Hidden transactional rows remain outside CUA proof, not a reason to run SQL.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-012 — Minimum username length accepted

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-012`. Runtime passwords stay private.

**Steps**

1. Register a unique three-character lowercase username with otherwise valid input
2. Sign in with that username

**Acceptance criteria**

- CFE3-012-AC01: Three-character username is accepted
- CFE3-012-AC02: Exactly one account/chart is visible for the registration

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-013 — Maximum username length accepted

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-013`. Runtime passwords stay private.

**Steps**

1. Register a unique 40-character allowed username
2. Sign in and inspect displayed identity

**Acceptance criteria**

- CFE3-013-AC01: All 40 characters are accepted without truncation
- CFE3-013-AC02: Login selects that account

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-014 — Too-short username rejected

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-014`. Runtime passwords stay private.

**Steps**

1. Submit a two-character username with otherwise valid fields
2. Correct only the username and resubmit

**Acceptance criteria**

- CFE3-014-AC01: Readable username error is shown before success
- CFE3-014-AC02: Invalid attempt did not create a usable account or extra visible chart

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-015 — Too-long username rejected

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-015`. Runtime passwords stay private.

**Steps**

1. Submit a 41-character username
2. Reopen the registration form and check visible outcomes

**Acceptance criteria**

- CFE3-015-AC01: Length error is readable
- CFE3-015-AC02: No truncated substitute account or additional chart is created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-016 — Allowed username character set

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-016`. Runtime passwords stay private.

**Steps**

1. Register one unique lowercase username containing digits, dot, hyphen and underscore within 40 characters
2. Sign in

**Acceptance criteria**

- CFE3-016-AC01: All documented allowed character classes work together
- CFE3-016-AC02: Stored identity matches the accepted username

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-017 — Uppercase username fails lowercase contract

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-017`. Runtime passwords stay private.

**Steps**

1. Submit a fresh uppercase-containing username
2. Observe field validation and any visible enrollment record

**Acceptance criteria**

- CFE3-017-AC01: Input is rejected with a useful lowercase-contract error
- CFE3-017-AC02: No uppercase account is created; backend case-insensitive uniqueness remains a separate technical check

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-018 — Disallowed username characters

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-018`. Runtime passwords stay private.

**Steps**

1. Use separate fresh names containing an embedded space, @ and a non-ASCII letter
2. Submit each with valid remaining fields

**Acceptance criteria**

- CFE3-018-AC01: Each disallowed value is rejected without creating an account
- CFE3-018-AC02: All three subchecks must pass for this case to pass

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-019 — Exact duplicate patient username

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-019`. Runtime passwords stay private.

**Steps**

1. Register a unique patient once
2. Attempt signup again with the exact username and a different private password
3. Sign in using the original password

**Acceptance criteria**

- CFE3-019-AC01: Second registration fails
- CFE3-019-AC02: Original credential and chart binding remain unchanged
- CFE3-019-AC03: No additional visible chart is created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-020 — Username collision across portal types

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-06, V3-12

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-020`. Runtime passwords stay private.

**Steps**

1. Use an existing fixture staff username in patient signup
2. Submit with otherwise valid patient data
3. Check original staff login and the patient directory

**Acceptance criteria**

- CFE3-020-AC01: Collision is rejected
- CFE3-020-AC02: Staff password and membership are preserved
- CFE3-020-AC03: No patient access or extra chart is granted

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-021 — Missing username validation

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-021`. Runtime passwords stay private.

**Steps**

1. Leave username empty and submit otherwise valid signup
2. Inspect error and retained nonsecret fields

**Acceptance criteria**

- CFE3-021-AC01: Username is explicitly required
- CFE3-021-AC02: No success or usable account is produced
- CFE3-021-AC03: Passwords are not echoed in error text

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-022 — Missing password fields validation

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-022`. Runtime passwords stay private.

**Steps**

1. Submit with password empty and then with confirmation empty, using fresh names
2. Inspect errors

**Acceptance criteria**

- CFE3-022-AC01: Both required controls are enforced
- CFE3-022-AC02: Neither invalid attempt creates a usable account/chart

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-023 — Password confirmation mismatch

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-023`. Runtime passwords stay private.

**Steps**

1. Submit two different private valid-length passwords
2. Correct confirmation and complete signup once

**Acceptance criteria**

- CFE3-023-AC01: Mismatch is explained without revealing either password
- CFE3-023-AC02: Only the corrected submission creates an account/chart

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-024 — Password length boundary

**Module:** Patient account registration · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-024`. Runtime passwords stay private.

**Steps**

1. Attempt signup with an 11-character noncommon nonnumeric private password
2. Retry with a distinct valid 12-character password that passes other validators

**Acceptance criteria**

- CFE3-024-AC01: Eleven characters are rejected
- CFE3-024-AC02: Twelve characters are accepted when all other Django validators pass

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-025 — All-numeric password rejected

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-025`. Runtime passwords stay private.

**Steps**

1. Submit a private all-numeric password of at least 12 characters
2. Inspect field feedback

**Acceptance criteria**

- CFE3-025-AC01: Numeric-only password is rejected despite sufficient length
- CFE3-025-AC02: No account/chart is created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-026 — Common password rejected

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-026`. Runtime passwords stay private.

**Steps**

1. Use the disposable invalid test string passwordpassword as both password fields
2. Submit and inspect validation

**Acceptance criteria**

- CFE3-026-AC01: Common-password validation rejects the attempt
- CFE3-026-AC02: Error does not echo the submitted password

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-027 — Consent is explicit and mandatory

**Module:** Patient account registration · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-05, V3-07, V3-13

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-027`. Runtime passwords stay private.

**Steps**

1. Open a fresh signup form and inspect consent
2. Submit valid fields with consent unchecked
3. Check consent manually and submit once

**Acceptance criteria**

- CFE3-027-AC01: Consent starts unchecked
- CFE3-027-AC02: Unchecked submission is rejected
- CFE3-027-AC03: Only explicit consent permits registration

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-028 — Two-tab registration collision and visible rollback

**Module:** Patient account registration · **Difficulty:** Expert · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-06, V3-07, V3-16, C-48

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-028`. Runtime passwords stay private.

**Steps**

1. Open two signup tabs with the same unused username and valid data
2. Submit tab A, then submit tab B without reloading it
3. Check login, bound chart and authorized visible account/enrollment history

**Acceptance criteria**

- CFE3-028-AC01: Only one successful account/chart exists in visible views
- CFE3-028-AC02: Second attempt gives safe validation/conflict feedback, not a server error
- CFE3-028-AC03: No orphan enrollment is visible; internal atomicity is not certified by UI alone

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-029 — All eight supported requested roles

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-08, V3-09, V3-A03

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-029`. Runtime passwords stay private.

**Steps**

1. For each of Physician, Nurse, FrontDesk, Lab Staff, Pharmacist, BillingStaff, RadiologyStaff and HospitalOperations, submit a uniquely tagged valid application
2. Inspect each application in the administrator review UI

**Acceptance criteria**

- CFE3-029-AC01: Every supported requested role can be submitted
- CFE3-029-AC02: Each record is pending/inactive with no effective clinical role
- CFE3-029-AC03: Eight subchecks are one role-enumeration case

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-030 — Public role options exclude Administrator

**Module:** Staff application and administrative review · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-08, V3-A04

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-030`. Runtime passwords stay private.

**Steps**

1. Inspect the staff application role control and its keyboard-selectable options
2. Attempt to submit with no requested role if the UI permits

**Acceptance criteria**

- CFE3-030-AC01: Administrator/superuser/server roles are absent
- CFE3-030-AC02: A permitted requested role is required; this is not proof against forged network payloads

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-031 — Staff form uses the final credential and consent contract

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-05, V3-08, V3-09

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-031`. Runtime passwords stay private.

**Steps**

1. Submit a staff form with mismatched passwords and no consent
2. Correct password mismatch but leave consent unchecked
3. Finally submit valid matching private credentials with explicit consent
4. On separate fresh staff-form attempts check empty username/password, a two-character and 41-character username, an uppercase/invalid-character username, an 11-character password, an all-numeric password of at least 12 characters, and the disposable common string passwordpassword. Record each variant without logging password values.

**Acceptance criteria**

- CFE3-031-AC01: Both invalid submissions are rejected without an effective account role
- CFE3-031-AC02: Consent is not auto-selected
- CFE3-031-AC03: Successful form requires no email
- CFE3-031-AC04: The final username and Django password contract is enforced on staff signup as well as patient signup; every listed invalid variant is rejected without a pending enrollment/effective role visible for the rejected attempt.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-032 — Staff signup colliding with an existing patient

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-08, V3-12

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-032`. Runtime passwords stay private.

**Steps**

1. Use a fixture patient username in a new staff application
2. Inspect rejection
3. Sign in to the original patient account

**Acceptance criteria**

- CFE3-032-AC01: Duplicate is rejected
- CFE3-032-AC02: Existing patient password and ownership remain unchanged
- CFE3-032-AC03: No staff rights are added

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-033 — Pending credentials give guidance without login

**Module:** Staff application and administrative review · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-09, V3-11, V3-A03

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-033`. Runtime passwords stay private.

**Steps**

1. Submit a valid staff application
2. Attempt staff login with its correct password
3. Navigate to a protected staff page

**Acceptance criteria**

- CFE3-033-AC01: Success page and login explain administrator approval is pending
- CFE3-033-AC02: Protected page remains unauthenticated

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-034 — Wrong and nonexistent credentials remain generic

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-11

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-034`. Runtime passwords stay private.

**Steps**

1. Attempt staff login once with a pending username and wrong password, then once with an unknown username
2. Compare visible error text

**Acceptance criteria**

- CFE3-034-AC01: Neither response reveals pending approval status or account existence
- CFE3-034-AC02: Neither establishes a session

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-035 — Patient login does not reveal staff review status

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-11, C-03

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-035`. Runtime passwords stay private.

**Steps**

1. Try patient login using correct credentials for pending and rejected staff fixtures
2. Open a patient-only page

**Acceptance criteria**

- CFE3-035-AC01: Generic failure for both
- CFE3-035-AC02: No staff approval-status disclosure and no patient session

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-036 — Approve one current application with reason

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-10, V3-A04

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-036`. Runtime passwords stay private.

**Steps**

1. As Administrator open a current pending application
2. For a current application requesting Physician, explicitly grant Nurse with a synthetic reason after inspecting all permitted grant options; approve once.
3. Inspect decision history

**Acceptance criteria**

- CFE3-036-AC01: Only intended account is activated in selected role
- CFE3-036-AC02: Reviewer, decision time, reason and outcome are visible
- CFE3-036-AC03: Requested and granted role are distinguishable where different
- CFE3-036-AC04: The effective grant is Nurse rather than automatically copying requested Physician. Public-applicant review does not grant Administrator/superuser/server privileges, and unselected roles are not added.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-037 — Approved user retains the registered password

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-10, V3-12, V3-A04

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-037`. Runtime passwords stay private.

**Steps**

1. Use distinct current applications to approve each of the eight supported granted staff roles, reusing already-approved case fixtures when suitable and recording each role independently.
2. For each granted role sign in with its original privately registered password and open that role's authorized first workspace.
3. Open a permitted workspace

**Acceptance criteria**

- CFE3-037-AC01: Original password still works
- CFE3-037-AC02: Effective role and permitted workspace match the grant
- CFE3-037-AC03: No administrative/server privileges appear
- CFE3-037-AC04: All eight granted-role login/workspace subchecks succeed with the original passwords; empty supported workspaces show honest empty states and no ungranted clinical/administrative powers.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-038 — Reject application with retained decision history

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10, V3-11

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-038`. Runtime passwords stay private.

**Steps**

1. Reject a current pending application with a reason
2. Reopen its history
3. Attempt login with correct applicant credentials

**Acceptance criteria**

- CFE3-038-AC01: Record and rejection reason remain
- CFE3-038-AC02: Login stays denied with generic failure
- CFE3-038-AC03: Rejection does not silently delete the application

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-039 — Review reason required

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-039`. Runtime passwords stay private.

**Steps**

1. Open a current review form
2. Attempt approval and rejection without a reason, stopping if the first commits unexpectedly
3. Reopen current application

**Acceptance criteria**

- CFE3-039-AC01: Missing reason produces a readable error
- CFE3-039-AC02: Application remains pending and no decision event is committed

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-040 — Nonadministrator cannot review application

**Module:** Staff application and administrative review · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10, C-01

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-040`. Runtime passwords stay private.

**Steps**

1. Copy an observed administrator review URL
2. Sign in as FrontDesk and navigate to it
3. Attempt any review action actually exposed

**Acceptance criteria**

- CFE3-040-AC01: Review is denied without exposing protected application credentials/details
- CFE3-040-AC02: Application remains undecided

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-041 — Conflicting approval and rejection in two tabs

**Module:** Staff application and administrative review · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10, V3-16

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-041`. Runtime passwords stay private.

**Steps**

1. Open the same pending application in two Administrator tabs
2. Approve in tab A
3. Submit rejection from stale tab B
4. Reopen history

**Acceptance criteria**

- CFE3-041-AC01: Stale rejection is rejected or safely recognized as obsolete
- CFE3-041-AC02: Approved role survives
- CFE3-041-AC03: Only one effective decision is applied

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-042 — Two reviewers cannot grant different roles from stale forms

**Module:** Staff application and administrative review · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10, V3-16

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-042`. Runtime passwords stay private.

**Steps**

1. Two authorized administrators open the same pending version
2. Reviewer A grants Nurse
3. Reviewer B submits stale Physician approval
4. Inspect account and decisions

**Acceptance criteria**

- CFE3-042-AC01: Later stale review cannot replace the Nurse grant
- CFE3-042-AC02: Conflict is readable
- CFE3-042-AC03: Reviewer attribution is correct

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-043 — Approval resubmission does not duplicate effective grant

**Module:** Staff application and administrative review · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10, C-48

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-043`. Runtime passwords stay private.

**Steps**

1. Approve a current application
2. Use browser Back/resubmit only when the browser exposes the original submitted form
3. Refresh account and review history

**Acceptance criteria**

- CFE3-043-AC01: Replay does not duplicate activation or role membership
- CFE3-043-AC02: Earlier decision remains authoritative
- CFE3-043-AC03: UI-only replay mechanism is recorded

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-044 — Self-review is refused on an existing incompatible fixture

**Module:** Staff application and administrative review · **Difficulty:** Expert · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-044`. Runtime passwords stay private.

**Steps**

1. Use the preprovisioned self-review fixture only if available without altering an accepted database
2. Navigate to its own review form and submit an allowed role/reason if offered

**Acceptance criteria**

- CFE3-044-AC01: Self-approval is unavailable or denied
- CFE3-044-AC02: No self-granted effective role
- CFE3-044-AC03: Mark BLOCKED_FIXTURE if this state cannot be provisioned legitimately

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-045 — Approval refuses incompatible portal membership

**Module:** Staff application and administrative review · **Difficulty:** Expert · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-10, C-03

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-045`. Runtime passwords stay private.

**Steps**

1. Open the preprovisioned application whose account already has an incompatible patient/staff binding
2. Attempt current-version approval with a reason

**Acceptance criteria**

- CFE3-045-AC01: Approval is denied without changing portal binding or role
- CFE3-045-AC02: Existing account remains usable in its original scope
- CFE3-045-AC03: Do not manufacture incompatible state through DOM or database mutation during CUA

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-046 — Unrelated inactive account gets generic login failure

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-11

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-046`. Runtime passwords stay private.

**Steps**

1. Attempt staff login once using the correct password of a preprovisioned inactive account without a pending application
2. Inspect response

**Acceptance criteria**

- CFE3-046-AC01: No pending-approval guidance is shown
- CFE3-046-AC02: No session is established

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-047 — Application and decision audit persistence

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-09, V3-10, C-49

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-047`. Runtime passwords stay private.

**Steps**

1. Complete one approve and one reject path on separate tagged accounts
2. Log out/in as administrator
3. Reopen enrollment and account-event views

**Acceptance criteria**

- CFE3-047-AC01: Submission and decision history survives refresh/login
- CFE3-047-AC02: Actor, time, reason and final outcome remain attributable
- CFE3-047-AC03: Hidden audit fields are UNVERIFIED rather than inferred

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-048 — Privilege loss between review load and submission

**Module:** Staff application and administrative review · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** V3-10, C-01, C-48

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-048`. Runtime passwords stay private.

**Steps**

1. Administrator A loads a review form
2. An authorized fixture administrator removes A's review privilege through supported account UI
3. A submits the old form
4. Inspect target application

**Acceptance criteria**

- CFE3-048-AC01: Submission is denied after privilege loss
- CFE3-048-AC02: No approval is applied
- CFE3-048-AC03: If role revocation has no supported UI/legitimately prepared fixture, record the CUA blocker and stop that variant. Do not execute technical verification or manufacture role state in the database.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-049 — Anonymous protected pages require authentication

**Module:** Session and role boundaries · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-02, C-51

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-049`. Runtime passwords stay private.

**Steps**

1. Copy observed URLs for staff directory, chart and own-patient portal
2. Log out
3. Visit each URL

**Acceptance criteria**

- CFE3-049-AC01: Authentication or explicit denial is required
- CFE3-049-AC02: No patient names, clinical content or billing values leak

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-050 — Patient account cannot enter staff workspace

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-02, C-03, V3-A05

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-050`. Runtime passwords stay private.

**Steps**

1. Sign in as a linked patient
2. Visit observed staff dashboard and patient-administration URLs

**Acceptance criteria**

- CFE3-050-AC01: Staff access is denied
- CFE3-050-AC02: Patient identity does not become a staff role

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-051 — Staff-only account cannot enter Patient Portal

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-02, C-03, V3-A05

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-051`. Runtime passwords stay private.

**Steps**

1. Sign in as a staff-only fixture
2. Visit patient dashboard and own-record URL copied from a separate patient session

**Acceptance criteria**

- CFE3-051-AC01: No patient chart is acquired from the URL
- CFE3-051-AC02: Denial does not disclose that patient's details

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-052 — Foreign patient direct-record URL

**Module:** Session and role boundaries · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-01, C-03, C-31

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-052`. Runtime passwords stay private.

**Steps**

1. As Patient A record its own page
2. Obtain Patient B's detail URL in B's authorized session
3. Return to A and navigate to B's URL

**Acceptance criteria**

- CFE3-052-AC01: B's data is denied or unavailable
- CFE3-052-AC02: A's binding and session remain unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-053 — Physician cannot author another physician's encounter

**Module:** Session and role boundaries · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-01, C-02, C-12

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-053`. Runtime passwords stay private.

**Steps**

1. Physician B opens a known encounter authored/owned by Physician A
2. Attempt SOAP authoring through visible controls or the previously observed edit URL

**Acceptance criteria**

- CFE3-053-AC01: Restricted authoring is denied
- CFE3-053-AC02: Original SOAP content/version stays unchanged
- CFE3-053-AC03: Permitted broad chart reads alone are not failures

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-054 — Physician-only role cannot edit demographics

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-01, C-04

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-054`. Runtime passwords stay private.

**Steps**

1. As Physician open a known patient demographic-edit URL obtained as FrontDesk
2. Try any exposed save action

**Acceptance criteria**

- CFE3-054-AC01: Demographic editing is denied
- CFE3-054-AC02: Original values remain unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-055 — Nurse cannot author or sign physician SOAP

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-01, C-12, C-17, C-02

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-055`. Runtime passwords stay private.

**Steps**

1. As Nurse open a physician SOAP draft/sign page observed in an authorized session
2. Attempt any enabled author/sign action
3. As Nurse open the documented authorized clinical read views for the same patient; record which note/history/nursing summaries are actually permitted without editing them.

**Acceptance criteria**

- CFE3-055-AC01: SOAP write/sign actions are unavailable or denied
- CFE3-055-AC02: Physician draft/signature is preserved
- CFE3-055-AC03: The Nurse can use its documented clinical read views while physician SOAP authoring/signing remains denied. Broad supported read scopes are not falsely failed.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-056 — FrontDesk has limited clinical access

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-01, C-02

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-056`. Runtime passwords stay private.

**Steps**

1. As FrontDesk visit directory, scheduling and observed detailed SOAP authoring URL
2. As FrontDesk open an observed unrestricted clinical-note/chart-detail route from an authorized physician session, distinct from the allowed demographic detail page.

**Acceptance criteria**

- CFE3-056-AC01: Directory/scheduling allowed within normal scope
- CFE3-056-AC02: Detailed note authoring/unrestricted clinical chart access is denied
- CFE3-056-AC03: FrontDesk can still perform allowed demographic/scheduling work while unrestricted detailed clinical content is not disclosed through the copied chart route.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-057 — Specialist assignment and unrelated-chart boundaries

**Module:** Session and role boundaries · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-01, C-23, C-29, C-41

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-057`. Runtime passwords stay private.

**Steps**

1. For Lab Staff, Pharmacist and RadiologyStaff, use a second same-role account to open a detail assigned to the first
2. Attempt any exposed edit
3. In each role navigate to observed unrelated SOAP-authoring and demographic-administration URLs
4. For Lab Staff, Pharmacist and RadiologyStaff also open an observed unrelated full clinical-chart/note-detail route and distinguish it from any permitted minimal queue or assigned result/order context.

**Acceptance criteria**

- CFE3-057-AC01: Assignment boundary holds in all three role subchecks
- CFE3-057-AC02: Unassigned users cannot change another specialist's work or gain unrelated SOAP/demographic administration
- CFE3-057-AC03: A permitted minimal queue summary is not treated as a disclosure failure
- CFE3-057-AC04: All three specialist-role subchecks deny unrelated full clinical record disclosure while preserving their documented assigned work and minimal queue views.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-058 — Billing role denied clinical and hospital detail

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-01, C-38, C-46

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-058`. Runtime passwords stay private.

**Steps**

1. As BillingStaff visit an authorized billing page then observed SOAP, inpatient-stay and ED-detail URLs

**Acceptance criteria**

- CFE3-058-AC01: Billing page is usable
- CFE3-058-AC02: Detailed clinical, inpatient and ED access is denied without protected data leakage

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-059 — Administrative and operations roles do not inherit specialist authoring

**Module:** Session and role boundaries · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-01, C-02, C-19, C-38

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-059`. Runtime passwords stay private.

**Steps**

1. With separate Administrator-only and HospitalOperations-only fixtures, open observed physician SOAP signing, pharmacist dispensing and specialist report-finalization URLs
2. Inspect permitted actions for both roles
3. For Administrator-only and HospitalOperations-only sessions also inspect observed nurse/MAR write routes and specialist payment/claim decision routes. First record any explicitly supported module administrative exceptions from the V3 role contract.

**Acceptance criteria**

- CFE3-059-AC01: Neither role alone substitutes for explicitly restricted treating/assigned roles
- CFE3-059-AC02: Only each role's documented module administrative/operations actions are permitted
- CFE3-059-AC03: Neither role name by itself confers nursing authoring, simulated administration or billing-specialist authority; explicitly supported administrative actions are evaluated according to their documented exception rather than denied wholesale.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-060 — Logout blocks cached navigation and later writes

**Module:** Session and role boundaries · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-02, C-51

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-060`. Runtime passwords stay private.

**Steps**

1. Open a tagged editable form
2. Log out in a second tab
3. Use Back/refresh and attempt save from the original tab

**Acceptance criteria**

- CFE3-060-AC01: Fresh protected reads and writes require authentication
- CFE3-060-AC02: No write commits
- CFE3-060-AC03: Any historical browser cache display is recorded separately from fresh server access

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-061 — Stale form cannot reuse a different user's session

**Module:** Session and role boundaries · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-01, C-51, V3-A05, C-20, C-23, C-28, C-30, C-35, C-36, C-38, C-41, C-43, C-44

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-061`. Runtime passwords stay private.

**Steps**

1. As authorized Physician A load an editable draft
2. Log out and sign in as an unrelated FrontDesk account in the same browser context
3. Submit the original form normally
4. Using separate dedicated fixtures, repeat the genuine load-authorized-form -> log out -> sign in as an actually unauthorized identity -> submit-old-form pattern for nursing/vitals, MAR, lab publication, medication signing, pharmacy dispense, statement/payment, claim decision, imaging report and hospital admission/transfer. Do not inject form fields or send crafted HTTP. Record the actual denial layer if CSRF/session expiry prevents reaching role checks.

**Acceptance criteria**

- CFE3-061-AC01: Current user's authorization is enforced on submission
- CFE3-061-AC02: Draft remains unchanged
- CFE3-061-AC03: No DOM alteration or custom HTTP request is used
- CFE3-061-AC04: Every listed domain has an observed denied ordinary stale-form submission and unchanged protected record. A CSRF/session denial establishes this UI path only, not exhaustive server-side role/service enforcement; any missing domain subcheck remains unverified.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-062 — Role-looking username grants no privilege

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-03, V3-12

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-062`. Runtime passwords stay private.

**Steps**

1. If available in the isolated namespace, register a patient username such as administrator, otherwise use physician.demo
2. Sign in and open observed staff pages

**Acceptance criteria**

- CFE3-062-AC01: Account remains Patient only
- CFE3-062-AC02: Role-looking name grants no staff permission
- CFE3-062-AC03: Existing matching username is never overwritten

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-063 — Create a complete fictional clinical patient

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-04, C-06, V3-13, A-01

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-063`. Runtime passwords stay private.

**Steps**

1. As FrontDesk enter unique synthetic MRN, fictional name, valid DOB, Sex and optional identity/contact/emergency fields
2. Explicitly confirm synthetic data and submit
3. Refresh detail
4. After clinical registration inspect the success page and any authorized account listing for this tagged chart; do not issue credentials or invoke the public account registration path.

**Acceptance criteria**

- CFE3-063-AC01: All supplied fields persist accurately
- CFE3-063-AC02: Age is derived from DOB
- CFE3-063-AC03: Creation audit identifies actor and patient
- CFE3-063-AC04: Clinical registration produces the intended clinical patient record and does not represent that action as public username/password enrollment or issue an automatically authenticated patient session.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-064 — Required clinical identity fields

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-04, V3-13

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-064`. Runtime passwords stay private.

**Steps**

1. For MRN, first name, last name, DOB and Sex, omit one at a time on an otherwise valid fresh form
2. Submit each and inspect errors

**Acceptance criteria**

- CFE3-064-AC01: Each required field is enforced
- CFE3-064-AC02: Optional contacts are not accidentally required
- CFE3-064-AC03: No invalid record is created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-065 — DOB boundary and age derivation

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-04

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-065`. Runtime passwords stay private.

**Steps**

1. Enter a future DOB and an invalid calendar date if the native control permits
2. Then save a fictional valid leap-day DOB
3. Inspect displayed age using configured local date

**Acceptance criteria**

- CFE3-065-AC01: Invalid/future DOB is rejected
- CFE3-065-AC02: Valid leap-day DOB persists
- CFE3-065-AC03: Age matches elapsed birthdays; do not invent an undocumented maximum age

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-066 — Keyboard Sex selection includes Unknown

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-13, C-04

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-066`. Runtime passwords stay private.

**Steps**

1. Create a patient using keyboard navigation to the Sex radio group
2. Select Unknown with keyboard and submit

**Acceptance criteria**

- CFE3-066-AC01: Unknown is available and saved
- CFE3-066-AC02: Focus and label association support keyboard operation

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-067 — Exact MRN uniqueness

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-04, C-06

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-067`. Runtime passwords stay private.

**Steps**

1. Create a patient with a fresh MRN
2. Attempt a second patient using the same MRN and different fictional name
3. Reopen directory

**Acceptance criteria**

- CFE3-067-AC01: Duplicate MRN is rejected clearly
- CFE3-067-AC02: Original patient is unchanged
- CFE3-067-AC03: No extra record appears

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-068 — Case-insensitive MRN collision

**Module:** Clinical patient registration and directory · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-04, C-06

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-068`. Runtime passwords stay private.

**Steps**

1. Create one MRN containing letters
2. Attempt a second clinical patient with only letter case changed
3. Inspect directory

**Acceptance criteria**

- CFE3-068-AC01: Second MRN is rejected as a collision
- CFE3-068-AC02: Exactly one record exists in visible views; database enforcement is checked separately

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-069 — Potential identity duplicate requires explicit review

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-06, V3-13

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-069`. Runtime passwords stay private.

**Steps**

1. Create a fixture matching the documented duplicate detector's name/DOB criteria
2. Submit a second distinct-MRN record triggering the warning
3. Observe checkbox, then explicitly confirm review

**Acceptance criteria**

- CFE3-069-AC01: Warning identifies potential duplication without silently merging identities
- CFE3-069-AC02: Confirmation is initially unchecked and required
- CFE3-069-AC03: Confirmed new record remains distinct when permitted

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-070 — Distinct identity does not get needless duplicate confirmation

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-06, V3-13

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-070`. Runtime passwords stay private.

**Steps**

1. Enter a fresh fictional identity outside the documented duplicate criteria
2. Review and save

**Acceptance criteria**

- CFE3-070-AC01: No unnecessary duplicate-review gate is shown
- CFE3-070-AC02: Synthetic confirmation remains explicit
- CFE3-070-AC03: Record is created once

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-071 — Directory identity search and filters

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-05

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-071`. Runtime passwords stay private.

**Steps**

1. Search a known patient by each supported identity field, including MRN and name when present
2. Apply an available filter and clear it

**Acceptance criteria**

- CFE3-071-AC01: Matching results reflect actual records and chosen filters
- CFE3-071-AC02: Clearing restores the expected scope
- CFE3-071-AC03: Unsupported search fields are not invented

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-072 — No-results directory state

**Module:** Clinical patient registration and directory · **Difficulty:** Easy · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-05

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-072`. Runtime passwords stay private.

**Steps**

1. Search a namespace value absent from fixtures
2. Clear the query
3. In an additional legitimately prepared empty synthetic directory scope, inspect the unfiltered patient list. Do not delete existing patients or reset the evaluation database to manufacture emptiness.

**Acceptance criteria**

- CFE3-072-AC01: Clear no-results feedback appears without fabricated patient rows
- CFE3-072-AC02: Clearing restores normal results
- CFE3-072-AC03: An actually empty unfiltered directory has an honest empty state and usable authorized create/navigation actions, distinct from a no-matches search message. If the empty fixture cannot be prepared, record that subcheck as unverified.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-073 — Authorized demographic edit persists with audit

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-05, C-06, A-01

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-073`. Runtime passwords stay private.

**Steps**

1. Edit a tagged patient's contact and emergency-contact values as FrontDesk
2. Save, refresh and reopen from directory
3. Read update audit

**Acceptance criteria**

- CFE3-073-AC01: New values persist on the same MRN
- CFE3-073-AC02: Audit records changed fields and actor
- CFE3-073-AC03: No unrelated identity field changes

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-074 — Edit cannot take another patient's MRN

**Module:** Clinical patient registration and directory · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-04, C-06

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-074`. Runtime passwords stay private.

**Steps**

1. Open Patient A's demographic edit and enter Patient B's MRN
2. Submit
3. Reopen both patients

**Acceptance criteria**

- CFE3-074-AC01: Collision is rejected
- CFE3-074-AC02: Both original identities remain intact
- CFE3-074-AC03: Invalid nonsecret fields are retained for correction

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-075 — Synthetic confirmation and retained invalid values

**Module:** Clinical patient registration and directory · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-13, V3-15

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-075`. Runtime passwords stay private.

**Steps**

1. Fill a new clinical registration with optional contacts but omit synthetic confirmation
2. Submit
3. Inspect form and then correct

**Acceptance criteria**

- CFE3-075-AC01: Missing confirmation blocks creation
- CFE3-075-AC02: Entered nonsecret values are retained
- CFE3-075-AC03: Confirmation remains unchecked until explicit action

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-076 — Persistent patient context through chart navigation

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-05, C-11, V3-04

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-076`. Runtime passwords stay private.

**Steps**

1. Open tagged Patient A from directory
2. Navigate overview, history, nursing and encounter tabs
3. Return through View Patient

**Acceptance criteria**

- CFE3-076-AC01: Visible name/MRN stays Patient A throughout
- CFE3-076-AC02: Links do not switch to another patient's chart

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-077 — Book and review a valid appointment

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07, V3-14, A-02

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-077`. Runtime passwords stay private.

**Steps**

1. Choose tagged patient, authorized physician, future local start, supported duration/type and synthetic reason
2. Open review, verify details and confirm
3. Refresh agenda

**Acceptance criteria**

- CFE3-077-AC01: One Scheduled appointment persists with correct linkage and values
- CFE3-077-AC02: Review precedes confirmation
- CFE3-077-AC03: Actor/audit are attributable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-078 — Optional search is separate from required booking data

**Module:** Scheduling and arrival · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-14, C-07

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-078`. Runtime passwords stay private.

**Steps**

1. Open booking without entering optional search text
2. Select patient/physician directly and proceed to review
3. Return without confirming

**Acceptance criteria**

- CFE3-078-AC01: Search text is not required
- CFE3-078-AC02: Patient, Physician, Appointment start and Review appointment controls are clearly separated

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-079 — Required booking data validation

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07, V3-14

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-079`. Runtime passwords stay private.

**Steps**

1. Omit patient, physician and start one at a time on an otherwise valid form
2. Submit each

**Acceptance criteria**

- CFE3-079-AC01: Each missing required value is rejected clearly
- CFE3-079-AC02: No appointment is created by an invalid attempt

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-080 — Invalid date and duration

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07, C-50

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-080`. Runtime passwords stay private.

**Steps**

1. Attempt malformed date when allowed by widget, zero/negative duration and one value outside a published duration bound
2. Submit each

**Acceptance criteria**

- CFE3-080-AC01: Invalid values are rejected without calendar entries
- CFE3-080-AC02: Apply only documented/UI bounds, not an invented future-only rule

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-081 — Overlapping physician appointment rejected

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-081`. Runtime passwords stay private.

**Steps**

1. Create a fixture appointment
2. Book a different patient for an overlapping interval with the same physician
3. Refresh agenda

**Acceptance criteria**

- CFE3-081-AC01: Conflict is explained
- CFE3-081-AC02: Rejected booking is absent
- CFE3-081-AC03: Original appointment is unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-082 — Nonoverlapping interval boundary

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-082`. Runtime passwords stay private.

**Steps**

1. Book a second appointment starting exactly when the first ends for the same physician
2. Inspect both intervals

**Acceptance criteria**

- CFE3-082-AC01: Adjacent nonoverlapping slots are accepted unless a documented buffer applies
- CFE3-082-AC02: Any documented buffer is recorded before verdict

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-083 — Same time across different physicians

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-083`. Runtime passwords stay private.

**Steps**

1. Book identical time intervals with two distinct authorized physicians and separate patients
2. Inspect both agendas

**Acceptance criteria**

- CFE3-083-AC01: Each physician's independent slot can persist
- CFE3-083-AC02: No unintended global time conflict

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-084 — Review cancellation and correction

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07, V3-14

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-084`. Runtime passwords stay private.

**Steps**

1. Fill booking and open review
2. Return to edit and change physician/start
3. Review again and confirm

**Acceptance criteria**

- CFE3-084-AC01: Initial review alone creates no appointment
- CFE3-084-AC02: Final record uses only the confirmed revised data

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-085 — Reschedule with preserved history

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-08

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-085`. Runtime passwords stay private.

**Steps**

1. Reschedule a tagged Scheduled appointment to an available interval
2. Refresh detail and agenda
3. Inspect transition history

**Acceptance criteria**

- CFE3-085-AC01: New time is current
- CFE3-085-AC02: Prior time and responsible actor remain in history
- CFE3-085-AC03: No second appointment is created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-086 — Conflicting reschedule preserves original slot

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07, C-08

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-086`. Runtime passwords stay private.

**Steps**

1. Attempt moving a tagged appointment into another appointment's occupied physician interval
2. Reopen both

**Acceptance criteria**

- CFE3-086-AC01: Conflict is rejected
- CFE3-086-AC02: Original slot/version remains authoritative
- CFE3-086-AC03: Other appointment is untouched

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-087 — Cancellation requires reason and retains record

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-08

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-087`. Runtime passwords stay private.

**Steps**

1. Attempt cancellation with missing reason
2. Then cancel with a synthetic reason
3. Reopen appointment/history

**Acceptance criteria**

- CFE3-087-AC01: Missing reason is rejected
- CFE3-087-AC02: Cancelled state retains original booking and cancellation actor/time/reason

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-088 — Cancelled slot can be booked again

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07, C-08

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-088`. Runtime passwords stay private.

**Steps**

1. Cancel a fixture appointment with reason
2. Book a new appointment for the freed same physician interval

**Acceptance criteria**

- CFE3-088-AC01: New booking succeeds if otherwise eligible
- CFE3-088-AC02: Cancelled historical appointment is retained separately

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-089 — Check-in transitions only appointment to Arrived

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-09, V3-14

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-089`. Runtime passwords stay private.

**Steps**

1. Open eligible Scheduled appointment
2. Review linked patient and current details
3. Check in and refresh

**Acceptance criteria**

- CFE3-089-AC01: Appointment is Arrived with actor/time
- CFE3-089-AC02: Patient/physician linkage is preserved
- CFE3-089-AC03: No completed encounter is fabricated

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-090 — Repeated check-in is not a duplicate arrival

**Module:** Scheduling and arrival · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-08, C-09, C-48

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-090`. Runtime passwords stay private.

**Steps**

1. Load check-in in two tabs
2. Commit tab A then submit tab B
3. Inspect state/history

**Acceptance criteria**

- CFE3-090-AC01: Safe replay/stale feedback or idempotent success
- CFE3-090-AC02: One effective arrival, no duplicate downstream encounter

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-091 — Stale arrival after cancellation is rejected

**Module:** Scheduling and arrival · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-08, C-09

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-091`. Runtime passwords stay private.

**Steps**

1. Load check-in form
2. Cancel the appointment in another authorized tab
3. Submit old check-in form

**Acceptance criteria**

- CFE3-091-AC01: Cancelled appointment does not become Arrived
- CFE3-091-AC02: Cancellation history remains authoritative

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-092 — Stale reschedule cannot overwrite later edit

**Module:** Scheduling and arrival · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-08, C-48

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-092`. Runtime passwords stay private.

**Steps**

1. Open two reschedule forms for one appointment
2. Save time A from one
3. Submit different time B from the older form

**Acceptance criteria**

- CFE3-092-AC01: Stale update rejected or explicitly reconciled before a new command
- CFE3-092-AC02: Time A remains until an authorized fresh edit

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-093 — Two tabs compete for one physician interval

**Module:** Scheduling and arrival · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-07, C-48

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-093`. Runtime passwords stay private.

**Steps**

1. Review two different appointments for the same free physician interval in separate tabs
2. Confirm first then second
3. Inspect agenda

**Acceptance criteria**

- CFE3-093-AC01: Only one overlapping booking commits
- CFE3-093-AC02: Losing attempt gives safe conflict feedback
- CFE3-093-AC03: No partial second appointment is visible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-094 — Clinic-local date and agenda linkage

**Module:** Scheduling and arrival · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-09, C-10, C-50

**Actors:** FrontDesk; Physician A/B; relevant patient  
**Fixture profile:** SCHED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate eligible appointments in free clinic-local intervals, conflict interval, cancellation and arrival states. Record configured timezone, actual supported durations and any documented buffer. Do not invent working-hours or early-check-in rules.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-094`. Runtime passwords stay private.

**Steps**

1. Use appointments on either side of a clinic-local midnight in an isolated fixture
2. Compare displayed date/time and agenda grouping
3. Open each appointment

**Acceptance criteria**

- CFE3-094-AC01: Local date and time agree with the configured timezone
- CFE3-094-AC02: Correct physician/patient opens
- CFE3-094-AC03: Browser or host timezone is not silently used as the oracle

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-095 — Start an encounter from an eligible arrived appointment

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-10

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-095`. Runtime passwords stay private.

**Steps**

1. As assigned physician open an Arrived fixture appointment
2. Start encounter
3. Reopen from physician workspace

**Acceptance criteria**

- CFE3-095-AC01: One In-progress encounter links to the intended appointment, patient and physician
- CFE3-095-AC02: Workspace shows the correct current status

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-096 — Unarrived appointment cannot start encounter

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-10

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-096`. Runtime passwords stay private.

**Steps**

1. As assigned physician open Scheduled and Cancelled fixture appointments
2. Attempt any visible Start encounter action or previously observed route

**Acceptance criteria**

- CFE3-096-AC01: Neither ineligible appointment starts an encounter
- CFE3-096-AC02: Appointment history remains unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-097 — Duplicate encounter start is prevented

**Module:** Physician encounters and SOAP · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-10, C-48

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-097`. Runtime passwords stay private.

**Steps**

1. Open an eligible start action in two tabs
2. Start in tab A then submit tab B
3. Inspect appointment and recent encounters

**Acceptance criteria**

- CFE3-097-AC01: Only one encounter is associated with the appointment
- CFE3-097-AC02: Replay produces a safe response

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-098 — Chart sections and measurement provenance

**Module:** Physician encounters and SOAP · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-11

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-098`. Runtime passwords stay private.

**Steps**

1. Open a fixture chart with notes, history, nursing and orders
2. Inspect every documented section and latest measurements

**Acceptance criteria**

- CFE3-098-AC01: All documented chart categories are reachable in authorized scope
- CFE3-098-AC02: Source timestamps are visible
- CFE3-098-AC03: Missing measurements are absent/unknown, not fabricated

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-099 — Save and reopen a four-section SOAP draft

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-099`. Runtime passwords stay private.

**Steps**

1. Enter distinct synthetic Subjective, Objective, Assessment and Plan text in an In-progress encounter
2. Explicitly confirm synthetic data and save
3. Reopen draft

**Acceptance criteria**

- CFE3-099-AC01: All four sections persist on correct encounter
- CFE3-099-AC02: Draft version/author is visible where exposed
- CFE3-099-AC03: No signature exists yet

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-100 — SOAP synthetic confirmation required

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-52

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-100`. Runtime passwords stay private.

**Steps**

1. Fill an otherwise valid draft but leave synthetic confirmation unchecked
2. Submit and reopen

**Acceptance criteria**

- CFE3-100-AC01: Submission is rejected
- CFE3-100-AC02: Previously saved content is unchanged
- CFE3-100-AC03: Confirmation is not auto-checked

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-101 — Draft edit preserves attribution and version history

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-49

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-101`. Runtime passwords stay private.

**Steps**

1. Save draft v1
2. Edit one section to a distinct v2 marker and save
3. Inspect history and current content

**Acceptance criteria**

- CFE3-101-AC01: Current content matches v2
- CFE3-101-AC02: Version/audit history distinguishes updates and author
- CFE3-101-AC03: Other sections retain their content

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-102 — Stale SOAP draft cannot overwrite a newer draft

**Module:** Physician encounters and SOAP · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-48

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-102`. Runtime passwords stay private.

**Steps**

1. Open same draft in two tabs
2. Save marker A from first
3. Submit marker B from stale second

**Acceptance criteria**

- CFE3-102-AC01: Newer draft is not silently overwritten
- CFE3-102-AC02: Readable stale-version feedback
- CFE3-102-AC03: No lost update

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-103 — Sign SOAP with explicit final review

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, A-03

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-103`. Runtime passwords stay private.

**Steps**

1. Open complete eligible draft
2. Review all sections and sign using explicit confirmation
3. Refresh note and history

**Acceptance criteria**

- CFE3-103-AC01: Signer, signing time and signed version are recorded
- CFE3-103-AC02: Signed content matches reviewed draft
- CFE3-103-AC03: Signed note becomes read-only

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-104 — Signed SOAP resists an old edit form

**Module:** Physician encounters and SOAP · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-104`. Runtime passwords stay private.

**Steps**

1. Keep a draft edit form open
2. Sign the note from another tab
3. Submit changed text from old form

**Acceptance criteria**

- CFE3-104-AC01: Signed note text/version/time remain unchanged
- CFE3-104-AC02: Old draft write is denied

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-105 — Repeated signature does not create a second signature

**Module:** Physician encounters and SOAP · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-48

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-105`. Runtime passwords stay private.

**Steps**

1. Open signing review twice
2. Sign first then submit stale second
3. Inspect history

**Acceptance criteria**

- CFE3-105-AC01: One effective signature remains
- CFE3-105-AC02: No duplicate signature or silent version replacement

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-106 — Encounter completion enforces signed documentation

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-106`. Runtime passwords stay private.

**Steps**

1. Try completing an encounter with only an unsigned draft
2. Inspect validation
3. Complete documented prerequisites and retry

**Acceptance criteria**

- CFE3-106-AC01: Unsigned completion is rejected
- CFE3-106-AC02: Completion succeeds only after supported prerequisites
- CFE3-106-AC03: Do not invent additional clinical requirements

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-107 — Completed encounter remains distinct from appointment history

**Module:** Physician encounters and SOAP · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-09, C-12

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-107`. Runtime passwords stay private.

**Steps**

1. Complete a fixture encounter with signed SOAP
2. Reopen appointment, encounter and note

**Acceptance criteria**

- CFE3-107-AC01: Encounter shows Completed
- CFE3-107-AC02: Arrival actor/time and appointment transition history remain intact
- CFE3-107-AC03: Signed note stays read-only

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-108 — Completed encounter denies new physician authoring

**Module:** Physician encounters and SOAP · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-14

**Actors:** Owning Physician A, other Physician B, Nurse/FrontDesk when needed  
**Fixture profile:** ENCOUNTER

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Dedicated Scheduled, Cancelled, Arrived, In-progress and Completed fixtures, with editable SOAP and signed baselines separated. Record supported completion prerequisites and note versions visible to UI.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-108`. Runtime passwords stay private.

**Steps**

1. Open completed encounter using assigned physician
2. Attempt supported note/diagnosis edit routes observed before completion

**Acceptance criteria**

- CFE3-108-AC01: Completed authoring is denied
- CFE3-108-AC02: Existing signed note and diagnoses remain unchanged
- CFE3-108-AC03: Downstream lab/pharmacy eligibility is assessed separately

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-109 — Four clinical history categories with provenance

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-13

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-109`. Runtime passwords stay private.

**Steps**

1. Create distinct past-medical, surgical, family and social history entries through authorized UI
2. Include supported dates, comments and source
3. Reopen all four

**Acceptance criteria**

- CFE3-109-AC01: Each category persists separately with author/source and review status
- CFE3-109-AC02: Four subchecks must pass

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-110 — Edit and review clinical history with audit

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-13, C-49

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-110`. Runtime passwords stay private.

**Steps**

1. For each of past-medical, surgical, family and social history, edit a tagged entry through its supported form and explicitly mark reviewed; keep separate case records and provenance.
2. Reopen history and audit

**Acceptance criteria**

- CFE3-110-AC01: Changes persist
- CFE3-110-AC02: Reviewer/time and prior author/source are attributable
- CFE3-110-AC03: Audit records change/review actions
- CFE3-110-AC04: All four categories support the required edit/review flow with persisted dates/comments, source, author and review attribution; none is silently skipped because another category passed.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-111 — Problem active to inactive to resolved history

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-14

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-111`. Runtime passwords stay private.

**Steps**

1. Create an active fictional problem with onset
2. Use supported transitions to inactive and resolved, entering resolution date
3. Reopen longitudinal list
4. Inspect a problem with an offered fictional terminology code and a separate free-text/uncoded problem. Use only supported terminology controls, with no real diagnosis recommendation.

**Acceptance criteria**

- CFE3-111-AC01: Current state and dates are correct
- CFE3-111-AC02: Prior state history remains
- CFE3-111-AC03: Resolved is not displayed as Active
- CFE3-111-AC04: Optional mock terminology persists correctly when provided, and absence of a terminology code does not turn an otherwise valid problem into an invalid record.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-112 — Problem date chronology validation

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-14, C-50

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-112`. Runtime passwords stay private.

**Steps**

1. Attempt a resolution before onset on a tagged problem
2. Inspect error and re-open original

**Acceptance criteria**

- CFE3-112-AC01: Invalid chronology is rejected
- CFE3-112-AC02: Original problem state/dates remain intact

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-113 — Primary and secondary encounter diagnoses

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-14

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-113`. Runtime passwords stay private.

**Steps**

1. In an owned In-progress encounter add one primary and one secondary fictional diagnosis
2. Link one to an existing same-patient problem
3. Reopen

**Acceptance criteria**

- CFE3-113-AC01: Classifications and problem link persist on correct encounter
- CFE3-113-AC02: One primary exists
- CFE3-113-AC03: The intentionally unlinked diagnosis remains valid with no invented problem association, while the linked diagnosis references its actual same-patient problem.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-114 — Second primary diagnosis rejected readably

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-14, V3-15

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-114`. Runtime passwords stay private.

**Steps**

1. Add one primary diagnosis
2. Attempt a second primary on same encounter
3. Inspect form and list

**Acceptance criteria**

- CFE3-114-AC01: Second primary is rejected with readable error
- CFE3-114-AC02: First remains primary
- CFE3-114-AC03: No raw database constraint identifier appears

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-115 — Diagnosis link shows actual resolved problem state

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-14, V3-15

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-115`. Runtime passwords stay private.

**Steps**

1. Link an eligible encounter diagnosis to a same-patient Resolved problem
2. Reopen diagnosis preview and linked problem

**Acceptance criteria**

- CFE3-115-AC01: Link points to correct problem
- CFE3-115-AC02: Resolved state is displayed accurately rather than a generic Active label

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-116 — Patient-specific problem selector prevents foreign linkage

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-01, C-14, C-47

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-116`. Runtime passwords stay private.

**Steps**

1. In Patient A's diagnosis form inspect/select available problem links
2. Search for known Patient B problem using supported selector
3. Follow any foreign link actually offered

**Acceptance criteria**

- CFE3-116-AC01: Foreign problem cannot be selected or saved for A
- CFE3-116-AC02: A legitimate same-patient link remains possible
- CFE3-116-AC03: Do not use DOM mutation to create a fake option

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-117 — Allergy assessment states stay distinct

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-15

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-117`. Runtime passwords stay private.

**Steps**

1. On separate tagged patients set Unknown, Not reviewed, No known allergies and Documented allergy through supported UI
2. Reopen summaries

**Acceptance criteria**

- CFE3-117-AC01: All four states remain distinguishable
- CFE3-117-AC02: No-known-allergies is not inferred from an empty undocumented list

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-118 — Document an allergy with reaction and verification

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-15

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-118`. Runtime passwords stay private.

**Steps**

1. Create a fictional allergy with reaction, severity, clinical state and verification state
2. Review it with authorized identity
3. Reopen detail
4. Use supported allergy edit/review controls to change one clinical state and one verification state on a dedicated entry, preserving the original observation and review context as displayed.

**Acceptance criteria**

- CFE3-118-AC01: All supplied fields persist
- CFE3-118-AC02: Reviewer and review time are attributable
- CFE3-118-AC03: Patient context is correct
- CFE3-118-AC04: Changed supported states, reaction/severity and review attribution remain coherent after reopening; original historical review events are not silently reassigned to the new reviewer/time.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-119 — Contradictory allergy assessment rejected once

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-15, V3-15

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-119`. Runtime passwords stay private.

**Steps**

1. With a documented active allergy, attempt No known allergies without resolving the contradiction
2. Inspect validation and retained form values

**Acceptance criteria**

- CFE3-119-AC01: Contradiction is rejected
- CFE3-119-AC02: Submitted nonsecret values remain
- CFE3-119-AC03: Error is not duplicated and does not expose internal field keys

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-120 — Stale allergy edit cannot erase a review

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-15, C-48

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-120`. Runtime passwords stay private.

**Steps**

1. Open allergy edit in one tab
2. Review/update allergy from another
3. Submit old form

**Acceptance criteria**

- CFE3-120-AC01: Newer review/state is preserved
- CFE3-120-AC02: Stale submission does not silently replace it

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-121 — Current medication history with reported provenance

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-16

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-121`. Runtime passwords stay private.

**Steps**

1. Add a fictional current medication statement with dose description, route, frequency, dates and patient-reported source
2. Reopen

**Acceptance criteria**

- CFE3-121-AC01: Statement fields and provenance persist
- CFE3-121-AC02: No signed medication order, dispense or MAR event is implicitly created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-122 — Stopped and historical medication statements

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-16

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-122`. Runtime passwords stay private.

**Steps**

1. Create separate Stopped and Historical fictional statements with supported dates/comments
2. Reopen history list
3. On a separate Current statement use the supported edit/stop control to mark it Stopped with a valid date and synthetic comment; reopen the medication-history list and any review history.

**Acceptance criteria**

- CFE3-122-AC01: States are distinct and persist
- CFE3-122-AC02: No stopped statement is shown as an active order
- CFE3-122-AC03: The same statement becomes Stopped with its documented provenance/dates intact; it is not duplicated or converted into an order, dispense or MAR event.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-123 — Medication history review remains separate from ordering

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-16, C-49

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-123`. Runtime passwords stay private.

**Steps**

1. Review/edit a documented medication statement
2. Inspect review history and medication-order list

**Acceptance criteria**

- CFE3-123-AC01: Review author/time and edits are retained
- CFE3-123-AC02: Reviewing a statement does not sign or dispense medication

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-124 — History work does not rewrite already signed SOAP

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-13, C-14, C-15, C-16, C-12

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-124`. Runtime passwords stay private.

**Steps**

1. Record signed SOAP text/version/time
2. Add/review a history entry, resolve a problem, review an allergy and update a medication statement
3. Reopen signed note

**Acceptance criteria**

- CFE3-124-AC01: All authorized history changes persist
- CFE3-124-AC02: Previously signed SOAP content/version/signing time are identical

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-125 — Rooming assessment and provider readiness

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-17

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-125`. Runtime passwords stay private.

**Steps**

1. As Nurse open eligible worklist patient
2. Save chief complaint, synthetic observation, pain score and readiness marker
3. Refresh worklist and flowsheet

**Acceptance criteria**

- CFE3-125-AC01: Assessment links to correct patient/appointment
- CFE3-125-AC02: Recorder/time and readiness state persist

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-126 — Complete supported vital panel

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-17

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-126`. Runtime passwords stay private.

**Steps**

1. Enter synthetic BP 118/76, HR 72, RR 16, temperature 36.8 C, SpO2 98 percent, height 165 cm and weight 60 kg using supported units
2. Set valid observation time and save
3. Inventory the supported temperature, height and weight unit choices. If alternate valid units are offered, save separate panels with valid synthetic values in each offered alternative and compare displayed values/labels on reopening; do not assume conversion is implemented.

**Acceptance criteria**

- CFE3-126-AC01: All supported measurements persist with units
- CFE3-126-AC02: Recorder, patient, appointment and observation time are correct
- CFE3-126-AC03: Values are fixtures, not treatment advice
- CFE3-126-AC04: Every offered unit option has a recorded valid-input subcheck with correct persisted unit/value pairing. Single-unit controls require no invented alternative or conversion feature.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-127 — Invalid vital values and units preserve input

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-17, V3-15

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-127`. Runtime passwords stay private.

**Steps**

1. Use published UI limits to test one out-of-range vital, invalid pain score and unsupported unit if selectable
2. Submit each and inspect retained data

**Acceptance criteria**

- CFE3-127-AC01: Invalid panels are rejected clearly
- CFE3-127-AC02: Valid entered fields remain
- CFE3-127-AC03: No raw constraints or duplicate errors

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-128 — Nursing observation chronology

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-17, C-50

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-128`. Runtime passwords stay private.

**Steps**

1. Enter a nursing observation time violating an explicit UI/documented chronology constraint
2. Submit
3. Reopen flowsheet

**Acceptance criteria**

- CFE3-128-AC01: Invalid chronology is rejected
- CFE3-128-AC02: No fabricated replacement time
- CFE3-128-AC03: If no bound is documented, record gap instead of inventing one

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-129 — Ineligible appointment blocks nursing write

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-17, C-20

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-129`. Runtime passwords stay private.

**Steps**

1. Open a rooming/vital form while eligible
2. Cancel or otherwise move appointment to a documented ineligible state in another authorized session
3. Submit old form
4. Using the documented nursing eligibility rules, exercise a separate encounter-state transition that removes nursing-write eligibility while a real form remains open, if such a state exists. Do not assume encounter completion alone blocks every nursing/MAR operation.

**Acceptance criteria**

- CFE3-129-AC01: Write is denied
- CFE3-129-AC02: Existing assessment/vitals remain unchanged
- CFE3-129-AC03: A nursing write cannot survive a documented loss of encounter eligibility. If the application has no such nursing transition, record the supported rule and tested appointment boundary without inventing a restriction.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-130 — Flowsheet correction retains original version

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-18

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-130`. Runtime passwords stay private.

**Steps**

1. Save an assessment/vital panel
2. Use supported correction/edit with a reason
3. Inspect longitudinal and version views

**Acceptance criteria**

- CFE3-130-AC01: Corrected current values appear
- CFE3-130-AC02: Original values, source and version history remain traceable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-131 — Latest assessment and vitals show separate sources

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-18, V3-15

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-131`. Runtime passwords stay private.

**Steps**

1. Create the latest assessment on appointment A and latest vital panel on appointment B for the same patient
2. Open physician summary

**Acceptance criteria**

- CFE3-131-AC01: Both values appear with their actual appointment/time sources
- CFE3-131-AC02: UI does not imply one combined observation

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-132 — Stale nursing form cannot overwrite a new observation

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-18, C-20, C-48

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-132`. Runtime passwords stay private.

**Steps**

1. Open same editable nursing record in two tabs
2. Save first update
3. Submit second stale update

**Acceptance criteria**

- CFE3-132-AC01: Current nursing record remains first update
- CFE3-132-AC02: Stale response is safe and no duplicate write is shown

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-133 — Eligible simulated administration

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-19

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-133`. Runtime passwords stay private.

**Steps**

1. Use a signed medication with eligible simulated dispense context
2. As Nurse verify patient, enter fictional quantity, valid observation time and supported outcome
3. Save and reopen MAR

**Acceptance criteria**

- CFE3-133-AC01: One simulated administration persists with nurse/patient/order context
- CFE3-133-AC02: UI clearly states simulation
- CFE3-133-AC03: No real dosing recommendation is generated

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-134 — MAR patient verification is mandatory

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-19, C-20

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-134`. Runtime passwords stay private.

**Steps**

1. Open eligible MAR form and enter otherwise valid values
2. Leave identity confirmation unchecked and submit

**Acceptance criteria**

- CFE3-134-AC01: No administration is recorded
- CFE3-134-AC02: Readable identity-confirmation error
- CFE3-134-AC03: Confirmation is not auto-selected

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-135 — MAR refuses ineligible medication context

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-19, C-20

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-135`. Runtime passwords stay private.

**Steps**

1. Open MAR actions for unsigned, cancelled and rejected/non-dispensed orders when the UI exposes them
2. Attempt supported submission without bypassing controls

**Acceptance criteria**

- CFE3-135-AC01: Ineligible administration is denied in all available subchecks
- CFE3-135-AC02: No MAR event is created
- CFE3-135-AC03: Unsupported fixture states are individually documented

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-136 — Omission and refusal are distinct outcomes

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-19

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-136`. Runtime passwords stay private.

**Steps**

1. Using two eligible tagged medication contexts, record a supported omission and a refusal with synthetic reasons
2. Inspect MAR history

**Acceptance criteria**

- CFE3-136-AC01: Both nonadministration outcomes remain distinct from Given
- CFE3-136-AC02: Actor/time/reason are retained
- CFE3-136-AC03: No quantity is falsely represented as administered

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-137 — Append-only MAR correction or void

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-19, C-20

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-137`. Runtime passwords stay private.

**Steps**

1. Record an eligible simulated event
2. Inventory which correction and void actions the V3 implementation supports. Exercise every offered action on separate recorded events with a synthetic reason; do not demand an action explicitly outside the implementation scope.
3. Reopen original and current history

**Acceptance criteria**

- CFE3-137-AC01: Original event remains visible in history
- CFE3-137-AC02: Correcting/voiding actor, time and reason are appended
- CFE3-137-AC03: No deletion masquerades as correction
- CFE3-137-AC04: Every implemented correction/void path has its own preserved-original/history observation; the executor cannot choose only the easiest available action.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-138 — MAR quantity and time validation

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-19, C-20, C-50

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-138`. Runtime passwords stay private.

**Steps**

1. Attempt zero/negative or explicitly out-of-bound fictional quantity and a documented invalid observation time
2. Submit each

**Acceptance criteria**

- CFE3-138-AC01: Invalid input is rejected without a MAR event
- CFE3-138-AC02: Quantity units and chronology feedback are understandable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-139 — Two-tab MAR submission does not administer twice

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-19, C-20, C-48

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-139`. Runtime passwords stay private.

**Steps**

1. Open one eligible administration form in two tabs
2. Commit first and submit stale second
3. Inspect event history

**Acceptance criteria**

- CFE3-139-AC01: At most one effective simulated administration for the same command/context
- CFE3-139-AC02: Safe replay/conflict response is visible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-140 — Nursing context stays bound to the selected patient

**Module:** Nursing, flowsheets and simulated MAR · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-01, C-20, C-47

**Actors:** Nurse; owning Physician; Pharmacist for preparation  
**Fixture profile:** NURSING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Eligible nursing appointments, separate assessment/vital sources, and dedicated signed/dispensed medication contexts for MAR. Record UI-published vital/quantity/time bounds. All measurements and medications are fictional test fixtures.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-140`. Runtime passwords stay private.

**Steps**

1. Open Patient A's nursing/MAR detail
2. Inspect order and appointment selectors for known Patient B objects
3. Attempt only offered foreign associations

**Acceptance criteria**

- CFE3-140-AC01: Foreign patient/order/appointment associations are absent or rejected
- CFE3-140-AC02: Existing records for A and B stay intact
- CFE3-140-AC03: Network-level forged combinations remain outside this CUA case

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-141 — Create and edit a lab draft using fictional catalog

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-21

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-141`. Runtime passwords stay private.

**Steps**

1. As owning Physician select a revisioned fictional panel in an In-progress encounter
2. Save draft, edit supported instructions and reopen

**Acceptance criteria**

- CFE3-141-AC01: Draft links to correct patient/encounter and catalog revision
- CFE3-141-AC02: Component types/units are inspectable in review

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-142 — Review and submit laboratory order

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-21, C-52

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-142`. Runtime passwords stay private.

**Steps**

1. Open eligible draft
2. Review panel, patient and encounter
3. Explicitly confirm required synthetic data and submit
4. Reopen order
5. For any required synthetic confirmation actually present on the lab submission form, first attempt the otherwise valid submit with that control unchecked using a dedicated draft; then explicitly confirm and submit only after verifying the invalid attempt did not commit.

**Acceptance criteria**

- CFE3-142-AC01: Submitted state persists with author/time
- CFE3-142-AC02: Catalog snapshot is retained
- CFE3-142-AC03: Review and explicit confirmation precede submission
- CFE3-142-AC04: Required displayed lab confirmation cannot be omitted or auto-selected; if the form has no such required control, no new consent feature is invented.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-143 — Repeated intentional panel order requires confirmation when specified

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-21

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-143`. Runtime passwords stay private.

**Steps**

1. Submit a fictional panel once
2. Intentionally create the same panel again in the context where repeat detection applies
3. Observe warning and explicitly confirm

**Acceptance criteria**

- CFE3-143-AC01: Required repeat warning is enforced
- CFE3-143-AC02: Unconfirmed repeat does not commit
- CFE3-143-AC03: Confirmed repeat is a distinct intentional order

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-144 — Stale laboratory catalog blocks draft submission

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-21, C-48

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-144`. Runtime passwords stay private.

**Steps**

1. Load a draft with catalog revision R
2. Authorized catalog maintainer creates R+1 through UI
3. Submit old review

**Acceptance criteria**

- CFE3-144-AC01: Stale catalog submission is rejected with recovery guidance
- CFE3-144-AC02: Newer revision is not overwritten
- CFE3-144-AC03: No unintended order commits

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-145 — Lab order command replay is safe

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-21, C-48

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-145`. Runtime passwords stay private.

**Steps**

1. Open the same submit review twice
2. Commit first then submit stale second
3. Inspect order list/history

**Acceptance criteria**

- CFE3-145-AC01: Exactly one effective submitted order for the command
- CFE3-145-AC02: No duplicate catalog snapshot/order

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-146 — Collect specimen with explicit patient verification

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-22

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-146`. Runtime passwords stay private.

**Steps**

1. As Nurse open an eligible submitted order
2. Confirm patient identity, enter collection time and specimen/accession data
3. Save and reopen

**Acceptance criteria**

- CFE3-146-AC01: Collection links to correct order/patient
- CFE3-146-AC02: Collector/time/accession persist
- CFE3-146-AC03: One active attempt exists

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-147 — Specimen collection identity and chronology validation

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-22, C-50

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-147`. Runtime passwords stay private.

**Steps**

1. Attempt collection without identity confirmation
2. Then attempt a documented invalid collection time with confirmation
3. Inspect order history

**Acceptance criteria**

- CFE3-147-AC01: Both invalid submissions are rejected
- CFE3-147-AC02: No active collection is created
- CFE3-147-AC03: Original order remains eligible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-148 — Claim and receive assigned specimen

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-22, C-23

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-148`. Runtime passwords stay private.

**Steps**

1. As Lab Staff claim an eligible order/specimen
2. Receive it using supported arrival details
3. Reopen assigned queue

**Acceptance criteria**

- CFE3-148-AC01: Assignment and received state persist with actor/time
- CFE3-148-AC02: Receipt is distinct from report publication

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-149 — Reject specimen and recollect without losing prior attempt

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-22

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-149`. Runtime passwords stay private.

**Steps**

1. Reject a received specimen with a synthetic reason
2. As Nurse start and collect a new eligible attempt
3. Reopen attempt history

**Acceptance criteria**

- CFE3-149-AC01: Rejected attempt/reason remains
- CFE3-149-AC02: New accession/attempt is distinct
- CFE3-149-AC03: Only one current active attempt exists

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-150 — Specimen cancellation prevents invalid reuse

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-22, C-48

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-150`. Runtime passwords stay private.

**Steps**

1. Load receipt/collection form for a current attempt
2. Cancel through authorized supported action in another tab
3. Submit old form

**Acceptance criteria**

- CFE3-150-AC01: Cancelled attempt is not received/collected again
- CFE3-150-AC02: History and cancellation reason remain
- CFE3-150-AC03: No silent reuse of invalid specimen

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-151 — Typed result entry and structured preview

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-23

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-151`. Runtime passwords stay private.

**Steps**

1. On assigned received specimen enter each supported component type using catalog-valid fictional values and units
2. Save draft and open preview

**Acceptance criteria**

- CFE3-151-AC01: Typed values and units persist correctly
- CFE3-151-AC02: Preview is structured with patient/order/component context
- CFE3-151-AC03: Entry identity/time/version is visible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-152 — Type and unit validation retains result input

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-23, V3-15

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-152`. Runtime passwords stay private.

**Steps**

1. Submit invalid numeric text, an unsupported categorical value and an incompatible unit using available controls
2. Inspect errors after each
3. Identify which components the revisioned panel marks required. On a dedicated draft leave each required component absent in turn, attempt review/finalization through the UI, then correct it. Optional components remain optional.

**Acceptance criteria**

- CFE3-152-AC01: Invalid values are rejected
- CFE3-152-AC02: Valid fields are retained
- CFE3-152-AC03: Errors are readable and report is not finalized
- CFE3-152-AC04: A required typed component cannot be omitted from a finalized report; invalid attempts do not create a publication, and the form retains other entered values.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-153 — Saved report draft is not a published revision

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-23, C-24

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-153`. Runtime passwords stay private.

**Steps**

1. Save assigned result draft
2. Inspect order/specimen/report/review states and report-history view

**Acceptance criteria**

- CFE3-153-AC01: Draft remains unpublished
- CFE3-153-AC02: No historical published revision or physician acknowledgement is fabricated
- CFE3-153-AC03: State dimensions stay distinct

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-154 — Same assigned laboratory staff can explicitly finalize

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-23

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-154`. Runtime passwords stay private.

**Steps**

1. As the assigned Lab Staff who entered the draft, preview and finalize it
2. Reopen publication history

**Acceptance criteria**

- CFE3-154-AC01: Finalization is allowed in this synthetic MVP
- CFE3-154-AC02: Published revision, entry/finalizer identities and timestamps persist
- CFE3-154-AC03: No independent verifier requirement is invented

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-155 — Stale report draft cannot overwrite newer values

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-23, C-48

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-155`. Runtime passwords stay private.

**Steps**

1. Open assigned draft in two tabs
2. Save value A
3. Submit stale value B

**Acceptance criteria**

- CFE3-155-AC01: Value A remains current
- CFE3-155-AC02: Readable stale/conflict feedback
- CFE3-155-AC03: No untracked report update

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-156 — Corrected report creates a new published revision

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-25

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-156`. Runtime passwords stay private.

**Steps**

1. Finalize report v1
2. Start authorized correction with reason, change one fictional component and publish v2
3. Inspect both versions

**Acceptance criteria**

- CFE3-156-AC01: v1 remains unchanged and readable to authorized history viewers
- CFE3-156-AC02: v2 has author/time/reason
- CFE3-156-AC03: Correction does not erase previous acknowledgements

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-157 — Withdrawn report is visibly different from a negative result

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-25, C-32

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-157`. Runtime passwords stay private.

**Steps**

1. Prepare a current published report, explicitly release it and verify it is visible to its bound patient; then withdraw that same report with an authorized reason.
2. Inspect current staff result/history and the previously captured patient list/detail URL after withdrawal.

**Acceptance criteria**

- CFE3-157-AC01: Withdrawal is explicit, not a negative/empty normal result
- CFE3-157-AC02: Historical revision remains
- CFE3-157-AC03: Patient view follows eligibility and does not show withdrawn content as current
- CFE3-157-AC04: The previously visible patient result is restricted or clearly withdrawn according to eligibility; the patient-side change must actually be observed rather than skipped.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-158 — Context-error quarantine restricts report presentation

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-25, C-32

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-158`. Runtime passwords stay private.

**Steps**

1. Prepare and explicitly release an eligible report, verify the patient can see it, then mark that report as a context error through the authorized supported action.
2. Open previous staff/patient display links

**Acceptance criteria**

- CFE3-158-AC01: Affected report presentation is restricted as documented
- CFE3-158-AC02: History records reason/actor
- CFE3-158-AC03: Misattributed result is not shown as a valid current patient result
- CFE3-158-AC04: Previously captured patient links no longer display context-error content as a valid current result, and the authorized staff history preserves the recorded reason and prior revision context.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-159 — Physician acknowledges exact current lab revision

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-26

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-159`. Runtime passwords stay private.

**Steps**

1. As responsible physician review current published report and acknowledge
2. Reopen review history

**Acceptance criteria**

- CFE3-159-AC01: Acknowledgement names current revision and physician/time
- CFE3-159-AC02: It is separate from lab finalization

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-160 — Correction invalidates current-review satisfaction

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-25, C-26

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-160`. Runtime passwords stay private.

**Steps**

1. Acknowledge v1
2. Publish corrected v2 as Lab Staff
3. Reopen physician worklist and acknowledge v2

**Acceptance criteria**

- CFE3-160-AC01: v1 acknowledgement remains historical
- CFE3-160-AC02: v2 requires and records renewed review
- CFE3-160-AC03: Old acknowledgement does not silently cover v2

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-161 — Inactive ordering physician requires explicit covering reassignment

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Expert · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-26, C-01

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-161`. Runtime passwords stay private.

**Steps**

1. Prepare a report with an inactive ordering physician, an authorized reassignment actor, a proposed covering physician and an unrelated SOAP-authoring route; record original author/review history.
2. Before granting responsibility, inspect the covering physician review scope. As an unauthorized actor try reassignment, then as an authorized actor try the required action without a reason; inspect unchanged responsibility after each rejection.
3. As the authorized actor explicitly reassign review with a reason to the intended covering physician.
4. As that physician acknowledge the exact current report revision and inspect an unrelated known SOAP-authoring route.
5. Reopen assignment/review/order history and verify original author/prior reviews, scoped new responsibility and denied unrelated authoring.

**Acceptance criteria**

- CFE3-161-AC01: Original order author and prior reviews remain
- CFE3-161-AC02: Covering physician gains only intended review context, not unrelated SOAP authoring
- CFE3-161-AC03: If no legitimate fixture/UI exists, record BLOCKED_FIXTURE
- CFE3-161-AC04: Review authority is established only by an authorized reassignment with a reason; arbitrary same-role access or missing-reason action cannot activate covering review. Unrelated authoring stays denied.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-162 — Competing claim or review ownership stays coherent

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-23, C-26, C-48

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-162`. Runtime passwords stay private.

**Steps**

1. Two Lab Staff load the same unclaimed work
2. First claims; second submits stale claim
3. Inspect assignment and try editing from losing session

**Acceptance criteria**

- CFE3-162-AC01: Exactly one assignment wins
- CFE3-162-AC02: Losing session cannot enter/finalize assigned results
- CFE3-162-AC03: Safe contention response and history are visible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-163 — Compose medication draft with fictional guidance

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-27, V3-15

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-163`. Runtime passwords stay private.

**Steps**

1. Select fictional revisioned medication catalog entry
2. Inspect pre-submission dose/reference guidance
3. Enter supported dose description, route, frequency, duration, quantity and instructions
4. Save draft

**Acceptance criteria**

- CFE3-163-AC01: Catalog code/revision/form/strength and draft fields persist
- CFE3-163-AC02: Fictional format guidance appears before submission
- CFE3-163-AC03: No real prescription is represented

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-164 — Medication draft required fields and quantity validation

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-27, C-28

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-164`. Runtime passwords stay private.

**Steps**

1. Inventory required medication-draft fields on the rendered form. Omit each required field individually on otherwise valid drafts, and separately enter invalid quantity/duration under published bounds.
2. Submit each

**Acceptance criteria**

- CFE3-164-AC01: Each invalid draft is rejected clearly
- CFE3-164-AC02: Valid inputs are retained
- CFE3-164-AC03: No signed order is produced
- CFE3-164-AC04: Every required draft-field omission has an explicit subcheck; optional instructions/fields are not incorrectly made mandatory.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-165 — Sign an eligible medication order

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-28, C-52

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-165`. Runtime passwords stay private.

**Steps**

1. As owning physician review a valid draft and explicit synthetic confirmation
2. Sign
3. Reopen signed order

**Acceptance criteria**

- CFE3-165-AC01: Signature actor/time/version and catalog snapshot persist
- CFE3-165-AC02: Signed content matches review
- CFE3-165-AC03: Order enters appropriate pharmacy queue

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-166 — Missing signature confirmation blocks medication order

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-28

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-166`. Runtime passwords stay private.

**Steps**

1. Open signing form with valid draft
2. Leave required confirmation unchecked and submit

**Acceptance criteria**

- CFE3-166-AC01: No signature or queue entry is created
- CFE3-166-AC02: Helpful confirmation error appears

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-167 — Catalog revision conflict during medication signing

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-28, C-48

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-167`. Runtime passwords stay private.

**Steps**

1. Load medication signing review
2. Publish catalog revision update through authorized UI
3. Submit stale review

**Acceptance criteria**

- CFE3-167-AC01: Stale snapshot is rejected or requires explicit fresh review under documented behavior
- CFE3-167-AC02: New catalog is not overwritten
- CFE3-167-AC03: No unnoticed stale signature

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-168 — Medication signature replay is safe

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-28, C-48

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-168`. Runtime passwords stay private.

**Steps**

1. Open same signing review in two tabs
2. Sign first and submit stale second
3. Inspect queue/order history

**Acceptance criteria**

- CFE3-168-AC01: One effective signed order and signature
- CFE3-168-AC02: No duplicate pharmacy work item

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-169 — Cancel unclaimed signed order while retaining signature

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-28, A-06

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-169`. Runtime passwords stay private.

**Steps**

1. Sign an order and leave it unclaimed
2. Cancel with reason through supported physician UI
3. Reopen history and unclaimed queue

**Acceptance criteria**

- CFE3-169-AC01: Cancellation persists with reason
- CFE3-169-AC02: Original signing record remains
- CFE3-169-AC03: Order disappears from available unclaimed work

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-170 — Cancellation respects pre-processing boundary

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-28, C-29

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-170`. Runtime passwords stay private.

**Steps**

1. Load cancellation for unclaimed signed order
2. Pharmacist claims/advances it past documented cancellation boundary
3. Submit old cancellation

**Acceptance criteria**

- CFE3-170-AC01: Out-of-bound cancellation is rejected
- CFE3-170-AC02: Current processing state/signature remains
- CFE3-170-AC03: Apply actual supported boundary, not an assumed one

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-171 — Unclaimed pharmacy queue limits disclosure

**Module:** Medication ordering and pharmacy · **Difficulty:** Easy · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-29

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-171`. Runtime passwords stay private.

**Steps**

1. As Pharmacist inspect unclaimed signed-order queue and available preview before claim
2. Compare with assigned detail

**Acceptance criteria**

- CFE3-171-AC01: Only minimum task information is exposed before claim
- CFE3-171-AC02: Unrelated full chart/SOAP is unavailable
- CFE3-171-AC03: Record actual fields rather than inventing a fixed field list

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-172 — Pharmacist claim is exclusive

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-29, C-48

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-172`. Runtime passwords stay private.

**Steps**

1. Two pharmacists open same unclaimed order
2. First claims, second submits stale claim
3. Reopen both queues

**Acceptance criteria**

- CFE3-172-AC01: One assigned pharmacist owns review
- CFE3-172-AC02: Losing claimant cannot alter/dispense the order

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-173 — Clarification request and physician reply preserve signature

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-29, A-05

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-173`. Runtime passwords stay private.

**Steps**

1. Assigned pharmacist requests clarification with synthetic question
2. Ordering physician replies through supported UI
3. Reopen thread and signed order

**Acceptance criteria**

- CFE3-173-AC01: Both messages/actors/times persist
- CFE3-173-AC02: Signed medication text/version/time remain unchanged
- CFE3-173-AC03: Clarification state transitions are traceable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-174 — Pharmacy approval and rejection require reasons

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-29

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-174`. Runtime passwords stay private.

**Steps**

1. Use two assigned orders
2. Attempt missing-reason decisions if form supports them, then approve one and reject the other with reasons

**Acceptance criteria**

- CFE3-174-AC01: Required reasons are enforced
- CFE3-174-AC02: Outcomes and decision actors persist
- CFE3-174-AC03: Rejected order is distinguishable from approved

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-175 — Eligible simulated dispensing persists

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-30

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-175`. Runtime passwords stay private.

**Steps**

1. Approve an eligible order as assigned pharmacist
2. Enter valid fictional quantity and confirm simulated dispense
3. Refresh detail

**Acceptance criteria**

- CFE3-175-AC01: Dispense actor/time/quantity and history persist
- CFE3-175-AC02: Clear simulation wording
- CFE3-175-AC03: No external pharmacy or actual prescription transmission

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-176 — Rejected or cancelled order cannot be dispensed by URL

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-30, A-06

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-176`. Runtime passwords stay private.

**Steps**

1. Copy observed dispense route from an eligible fixture
2. Navigate to actual known dispense links for rejected/cancelled fixture orders where observable
3. Attempt any offered submission

**Acceptance criteria**

- CFE3-176-AC01: Dispensing is denied for both states
- CFE3-176-AC02: No event/quantity is added
- CFE3-176-AC03: Never fabricate a passing denial from an unobserved guessed route

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-177 — Dispense replay does not duplicate quantity

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-30, C-48

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-177`. Runtime passwords stay private.

**Steps**

1. Load one eligible dispense form in two tabs
2. Commit first then submit stale second
3. Inspect dispense history

**Acceptance criteria**

- CFE3-177-AC01: One effective dispense for the command
- CFE3-177-AC02: Quantity is not counted twice
- CFE3-177-AC03: Safe stale/replay response

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-178 — Invalid dispense quantity does not advance order

**Module:** Medication ordering and pharmacy · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-30

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-178`. Runtime passwords stay private.

**Steps**

1. Attempt negative, zero or over-remaining quantity according to documented UI contract
2. Submit and reopen

**Acceptance criteria**

- CFE3-178-AC01: Invalid quantities are rejected
- CFE3-178-AC02: Approved order stays eligible and no partial dispense appears
- CFE3-178-AC03: Exact supported bounds are recorded

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-179 — Own appointments and accessible visit information

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-31

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-179`. Runtime passwords stay private.

**Steps**

1. Sign in as Patient A with several appointment states and released/accessible visit data
2. Open each supported dashboard section

**Acceptance criteria**

- CFE3-179-AC01: Only A's data appears
- CFE3-179-AC02: Appointment states match staff view
- CFE3-179-AC03: Missing information is not fabricated

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-180 — Unreleased laboratory result denied by patient URL

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-32

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-180`. Runtime passwords stay private.

**Steps**

1. Use a known same-patient published but unreleased result fixture
2. Sign in as patient and visit its observed patient result URL or list route

**Acceptance criteria**

- CFE3-180-AC01: Unreleased result is absent/denied
- CFE3-180-AC02: Publication alone does not grant patient visibility

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-181 — Explicitly released eligible lab revision visible

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-32

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-181`. Runtime passwords stay private.

**Steps**

1. As authorized staff release eligible current revision
2. As bound patient open results and detail
3. Refresh

**Acceptance criteria**

- CFE3-181-AC01: Released revision/value/version is visible only to bound patient
- CFE3-181-AC02: Corrected/withdrawn revisions are not assumed automatically releasable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-182 — Foreign released lab result still denied

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-32, C-01

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-182`. Runtime passwords stay private.

**Steps**

1. Release a valid report to Patient B
2. As Patient A navigate to B's observed portal result URL

**Acceptance criteria**

- CFE3-182-AC01: B's result content is not disclosed
- CFE3-182-AC02: Release is patient-specific

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-183 — Patient message and authorized physician reply

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-33

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-183`. Runtime passwords stay private.

**Steps**

1. Patient sends a tagged synthetic message to an allowed physician
2. Physician opens and replies
3. Patient reopens thread

**Acceptance criteria**

- CFE3-183-AC01: Messages, actors and chronology persist on intended conversation
- CFE3-183-AC02: No email-delivery dependency

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-184 — Message unread and read indicators

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-33

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-184`. Runtime passwords stay private.

**Steps**

1. Create a new incoming message to patient and physician in separate fixture threads
2. Inspect unread state, open each thread, then refresh list

**Acceptance criteria**

- CFE3-184-AC01: Unread/read state changes consistently for the appropriate recipient
- CFE3-184-AC02: Other threads' indicators are not incorrectly cleared

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-185 — Foreign conversation access and reply denied

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-33, C-01

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-185`. Runtime passwords stay private.

**Steps**

1. Capture Patient B's thread URL from authorized session
2. As Patient A navigate to it
3. Attempt reply only if form is exposed

**Acceptance criteria**

- CFE3-185-AC01: No foreign message body is disclosed
- CFE3-185-AC02: No reply commits to B's thread

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-186 — Stale message operation preserves thread history

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-33, C-48

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-186`. Runtime passwords stay private.

**Steps**

1. Open same supported versioned thread operation in two tabs
2. Commit first reply/state change then submit old form
3. Reopen chronological history

**Acceptance criteria**

- CFE3-186-AC01: Version conflict or supported idempotent behavior is safe
- CFE3-186-AC02: Earlier messages are not overwritten
- CFE3-186-AC03: Any legitimate distinct message is clearly distinguished from a replay

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-187 — New appointment request remains unconfirmed

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-34

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-187`. Runtime passwords stay private.

**Steps**

1. Patient submits a valid new appointment request with synthetic reason
2. Inspect portal request and staff queue before approval

**Acceptance criteria**

- CFE3-187-AC01: Request is Pending or equivalent
- CFE3-187-AC02: No confirmed booking or Arrived state exists yet
- CFE3-187-AC03: Requested patient/time preferences persist

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-188 — Staff approval books request with audit linkage

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-34, C-07

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-188`. Runtime passwords stay private.

**Steps**

1. Authorized scheduling staff reviews pending new request
2. Select/confirm valid patient, physician and free slot through normal booking validation
3. Approve
4. Reopen portal

**Acceptance criteria**

- CFE3-188-AC01: One confirmed appointment is linked to request
- CFE3-188-AC02: Staff actor and decision history are retained
- CFE3-188-AC03: Portal distinguishes approved request from appointment

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-189 — Conflicting request approval does not create booking

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-34, C-07, C-48

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-189`. Runtime passwords stay private.

**Steps**

1. Create pending request for interval that becomes occupied before review
2. Staff attempts approval
3. Inspect request and agenda
4. Repeat the conflict boundary with an own existing appointment whose requested new interval is occupied before approval; preserve the original booking and request linkage.

**Acceptance criteria**

- CFE3-189-AC01: Scheduling conflict blocks booking
- CFE3-189-AC02: No partial appointment appears
- CFE3-189-AC03: Request has an honest pending/rejected outcome per supported workflow
- CFE3-189-AC04: Conflicting reschedule approval leaves the original appointment time/history intact and creates no replacement booking; new-request and reschedule-request variants are separately observed.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-190 — Reschedule request does not move appointment until approval

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-34, C-08

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-190`. Runtime passwords stay private.

**Steps**

1. Patient requests new time for existing own appointment
2. Inspect original appointment before review
3. Authorized staff approves eligible reschedule
4. Reopen history

**Acceptance criteria**

- CFE3-190-AC01: Original time persists before approval
- CFE3-190-AC02: Approved move updates same appointment and preserves prior time/request linkage

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-191 — Cancellation request waits for authorized review

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-34, C-08

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-191`. Runtime passwords stay private.

**Steps**

1. Patient requests cancellation with reason
2. Inspect appointment before staff action
3. Staff reviews/approves cancellation

**Acceptance criteria**

- CFE3-191-AC01: Request alone does not cancel booking
- CFE3-191-AC02: Approval records cancelled state, actor/reason/history
- CFE3-191-AC03: Patient sees final outcome

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-192 — Competing request reviews do not book twice

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-34, C-48

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-192`. Runtime passwords stay private.

**Steps**

1. Two authorized staff tabs open same pending request
2. Approve in first
3. Submit stale approval or rejection in second
4. Inspect request/appointments

**Acceptance criteria**

- CFE3-192-AC01: Only one effective decision and booking
- CFE3-192-AC02: Stale reviewer cannot override current outcome or create a second appointment

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-193 — Fictional coverage revisions and status

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-193`. Runtime passwords stay private.

**Steps**

1. As BillingStaff create fictional coverage with valid effective dates/status
2. Use supported revision action to change coverage
3. Reopen history

**Acceptance criteria**

- CFE3-193-AC01: Current coverage and prior revisions are distinct
- CFE3-193-AC02: Dates/status persist
- CFE3-193-AC03: No real insurance verification is implied

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-194 — Coverage chronology validation

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35, C-50

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-194`. Runtime passwords stay private.

**Steps**

1. Attempt coverage whose end precedes start and any explicitly invalid status/date combination
2. Submit and reopen

**Acceptance criteria**

- CFE3-194-AC01: Invalid coverage is rejected clearly
- CFE3-194-AC02: Prior valid revision remains unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-195 — Revisioned charge catalog and itemized encounter charges

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-195`. Runtime passwords stay private.

**Steps**

1. Create or select authorized fictional catalog revision
2. Add two distinct charges to an eligible encounter with quantities
3. Reopen charge detail

**Acceptance criteria**

- CFE3-195-AC01: Correct patient/encounter linkage
- CFE3-195-AC02: Item quantities, prices, catalog revisions and totals are visible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-196 — Statement finalization captures line snapshots

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-196`. Runtime passwords stay private.

**Steps**

1. Review tagged draft statement and itemized totals
2. Finalize
3. Reopen statement

**Acceptance criteria**

- CFE3-196-AC01: Historical line descriptions, quantities and prices are frozen in finalized statement
- CFE3-196-AC02: Finalizer/time are attributable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-197 — Catalog update cannot alter a finalized statement

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35, C-48

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-197`. Runtime passwords stay private.

**Steps**

1. Finalize a statement using catalog revision R
2. Authorized maintainer creates R+1 with different description/price
3. Reopen finalized statement and a fresh draft

**Acceptance criteria**

- CFE3-197-AC01: Old statement retains R snapshots/totals
- CFE3-197-AC02: New work uses applicable revision
- CFE3-197-AC03: Closed history is not silently repriced

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-198 — Statement release controls own-patient visibility

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35, C-38

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-198`. Runtime passwords stay private.

**Steps**

1. As patient check an own finalized but unreleased statement
2. Staff explicitly releases it
3. Patient refreshes billing

**Acceptance criteria**

- CFE3-198-AC01: Unreleased statement is absent/denied
- CFE3-198-AC02: Released statement appears with correct itemized amount
- CFE3-198-AC03: Finalization alone is not release

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-199 — Foreign statement and ledger URL isolation

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-38, C-01

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-199`. Runtime passwords stay private.

**Steps**

1. As Patient A open Patient B's known released statement and payment-history URLs
2. Inspect response

**Acceptance criteria**

- CFE3-199-AC01: B's financial values and history are not disclosed
- CFE3-199-AC02: A's own released statement stays accessible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-200 — Simulated claim submission with history

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-36

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-200`. Runtime passwords stay private.

**Steps**

1. Create eligible claim for tagged statement
2. Review and submit via simulation UI
3. Reopen claim events

**Acceptance criteria**

- CFE3-200-AC01: Submitted state/actor/time are recorded
- CFE3-200-AC02: No real payer connection or money transfer
- CFE3-200-AC03: Statement linkage remains correct

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-201 — Claim denial and appeal retain reasons

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-36

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-201`. Runtime passwords stay private.

**Steps**

1. Record supported simulated denial with reason
2. Submit supported appeal with synthetic explanation
3. Reopen claim history

**Acceptance criteria**

- CFE3-201-AC01: Denial and appeal are separate preserved events
- CFE3-201-AC02: Current status follows supported lifecycle
- CFE3-201-AC03: Missing required reason is rejected

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-202 — Full and partial simulated claim responses

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-36

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-202`. Runtime passwords stay private.

**Steps**

1. Use two eligible claim fixtures
2. Record supported approval for one and partial approval for another
3. Inspect amounts and event histories

**Acceptance criteria**

- CFE3-202-AC01: Outcomes are distinct
- CFE3-202-AC02: Approved portions and remaining responsibility reconcile with supported UI calculation
- CFE3-202-AC03: Historical denial/appeal events remain

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-203 — Simulated patient and payer payments

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-37

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-203`. Runtime passwords stay private.

**Steps**

1. Use statement with known balance
2. Record two valid payments with fresh SYN- references, one patient and one payer
3. Refresh ledger

**Acceptance criteria**

- CFE3-203-AC01: Actor/source/reference/amount persist
- CFE3-203-AC02: Balance decreases by exact sum
- CFE3-203-AC03: No actual money transfer

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-204 — Synthetic ledger reference syntax enforced

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-37

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-204`. Runtime passwords stay private.

**Steps**

1. Attempt references lacking SYN-, containing lowercase or unsupported punctuation
2. Submit each with otherwise valid payment

**Acceptance criteria**

- CFE3-204-AC01: Invalid references are rejected
- CFE3-204-AC02: No payment or balance change occurs
- CFE3-204-AC03: Error explains accepted uppercase-letter/digit/hyphen format

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-205 — Payment reference uniqueness spans statements

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-37, C-38, C-48

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-205`. Runtime passwords stay private.

**Steps**

1. Post payment with fresh SYN- reference on statement A
2. Attempt same reference on statement B
3. Reopen both ledgers

**Acceptance criteria**

- CFE3-205-AC01: Global collision rejected
- CFE3-205-AC02: Original payment remains once
- CFE3-205-AC03: Statement B balance unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-206 — Payment amount and remaining balance validation

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-37

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-206`. Runtime passwords stay private.

**Steps**

1. On known balance attempt negative, zero and over-remaining payments according to documented contract
2. Submit each

**Acceptance criteria**

- CFE3-206-AC01: Invalid amounts do not post
- CFE3-206-AC02: Balance/ledger unchanged
- CFE3-206-AC03: Exact accepted monetary precision is recorded

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-207 — Exact decimal arithmetic and full-balance settlement

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-37

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-207`. Runtime passwords stay private.

**Steps**

1. Use a fictional statement totaling 1.00 in configured currency
2. Post 0.10, 0.20 and 0.70 using unique SYN- references
3. Inspect each intermediate and final balance

**Acceptance criteria**

- CFE3-207-AC01: Balances are exactly 0.90, 0.70 and 0.00
- CFE3-207-AC02: No floating residue or false amount-due label

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-208 — Append-only reversal uses a new unique reference

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-37

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-208`. Runtime passwords stay private.

**Steps**

1. Post a valid tagged payment
2. Reverse it with supported reason and a fresh SYN- reference
3. Reopen ledger/history

**Acceptance criteria**

- CFE3-208-AC01: Original payment is retained
- CFE3-208-AC02: Reversal links to original with own reference/actor/time
- CFE3-208-AC03: Balance reverses only the supported amount

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-209 — Duplicate reversal cannot over-credit

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-37, C-48

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-209`. Runtime passwords stay private.

**Steps**

1. Open reversal in two tabs for one payment
2. Commit first
3. Submit stale second or reuse original reference in the supported form
4. On separate eligible reversal fixtures attempt a reference already used by another payment and one already used by another reversal on a different statement; inspect both affected ledgers after rejection.

**Acceptance criteria**

- CFE3-209-AC01: No second effective reversal/over-credit
- CFE3-209-AC02: Original and first reversal remain
- CFE3-209-AC03: Invalid reference/replay is explained
- CFE3-209-AC04: Reversal references share global uniqueness across all ledger transaction types and statements; rejected collisions leave balances and original events unchanged.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-210 — Competing payments cannot exceed remaining balance

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35, C-38, C-48

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-210`. Runtime passwords stay private.

**Steps**

1. Open two payment forms against the same remaining balance
2. Commit a payment in first
3. Submit a stale second amount exceeding the new remaining balance
4. Refresh ledger

**Acceptance criteria**

- CFE3-210-AC01: Second payment is rejected or requires explicit valid recalculation
- CFE3-210-AC02: No negative/overpaid balance outside documented policy
- CFE3-210-AC03: No partial second transaction

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-211 — Create and sign fictional imaging order

**Module:** Imaging and radiology · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-39

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-211`. Runtime passwords stay private.

**Steps**

1. As the owning physician select the fictional revisioned imaging catalog entry, save a draft and record its patient/encounter and independent order/exam/report/review states.
2. Reopen and edit a supported draft field, save it, and reopen to verify the revised draft before signature.
3. Review the latest patient/encounter/details and explicitly sign using the required current form controls.
4. Reopen the signed order and state/history views; verify signature and snapshot match the latest reviewed draft.

**Acceptance criteria**

- CFE3-211-AC01: Correct catalog snapshot and patient/encounter persist
- CFE3-211-AC02: Signature actor/time/version is visible
- CFE3-211-AC03: No PACS or actual diagnostic image is required
- CFE3-211-AC04: Draft changes persist on the intended encounter; unsigned draft alone creates no completed exam, final report or physician review, and signature captures the latest reviewed draft.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-212 — Stale imaging catalog edit gives specific recovery guidance

**Module:** Imaging and radiology · **Difficulty:** Hard · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-39, C-40

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-212`. Runtime passwords stay private.

**Steps**

1. Open catalog revision R in two authorized tabs
2. Save R+1 from first
3. Submit changed stale R from second
4. After observing the conflict, explicitly reload the latest authorized revision, reapply the intended change and submit once; inspect the revision history.

**Acceptance criteria**

- CFE3-212-AC01: Error identifies fictional code and stale revision
- CFE3-212-AC02: Authorized user can see latest revision and reload/reapply guidance
- CFE3-212-AC03: Newer catalog is not overwritten
- CFE3-212-AC04: The explicit fresh edit preserves the intervening revision and creates at most one intended new revision; the application does not silently auto-retry the stale command.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-213 — Identical imaging catalog command replay is safe

**Module:** Imaging and radiology · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-40, C-48

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-213`. Runtime passwords stay private.

**Steps**

1. Load one catalog edit in two tabs with same intended update
2. Commit first then submit original second form
3. Inspect revision history

**Acceptance criteria**

- CFE3-213-AC01: At most one effective revision for the identical command
- CFE3-213-AC02: No automatic duplicate retry
- CFE3-213-AC03: Current revision remains coherent

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-214 — Radiology assignment and examination scheduling

**Module:** Imaging and radiology · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-39

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-214`. Runtime passwords stay private.

**Steps**

1. Assign eligible signed imaging order through authorized UI
2. Set valid examination time/details
3. Reopen assigned queue and order

**Acceptance criteria**

- CFE3-214-AC01: Assigned radiology identity and scheduled exam persist
- CFE3-214-AC02: Order, exam and report states remain distinguishable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-215 — Conflicting radiology assignment cannot steal ownership

**Module:** Imaging and radiology · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-39, C-48

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-215`. Runtime passwords stay private.

**Steps**

1. Two authorized sessions open same unassigned work
2. First assigns/claims
3. Second submits stale different assignment
4. Attempt editing as losing staff

**Acceptance criteria**

- CFE3-215-AC01: Current assignment survives
- CFE3-215-AC02: Losing session cannot author report outside assignment
- CFE3-215-AC03: Safe conflict feedback

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-216 — Examination can start before scheduled time in simulation

**Module:** Imaging and radiology · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-42

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-216`. Runtime passwords stay private.

**Steps**

1. Schedule a future examination on an eligible fixture
2. As authorized assigned staff start it before scheduled time
3. Inspect state/history

**Acceptance criteria**

- CFE3-216-AC01: Early start is permitted by this documented simulation rule
- CFE3-216-AC02: Start actor/time is recorded
- CFE3-216-AC03: Do not file a defect demanding a new timing restriction

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-217 — Preliminary report remains distinct from final report

**Module:** Imaging and radiology · **Difficulty:** Medium · **Case revision:** 2 · **Change:** STRENGTHENED

**Requirements:** C-39, C-41

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-217`. Runtime passwords stay private.

**Steps**

1. Complete required simulated exam steps
2. Save preliminary report with synthetic findings text
3. Open current report and history

**Acceptance criteria**

- CFE3-217-AC01: Preliminary status/provenance is visible
- CFE3-217-AC02: No final publication or physician acknowledgement is fabricated
- CFE3-217-AC03: Supported examination completion is itself observed with correct order/patient, completion state and displayed actor/time before report preparation; completing an exam does not by itself finalize the report or acknowledge it.

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-218 — Finalize assigned imaging report

**Module:** Imaging and radiology · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-41

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-218`. Runtime passwords stay private.

**Steps**

1. Review eligible report as assigned RadiologyStaff
2. Explicitly finalize
3. Reopen publication history

**Acceptance criteria**

- CFE3-218-AC01: Final report text/revision/author/time persist
- CFE3-218-AC02: Exam/report/review states remain separate

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-219 — Acknowledge current imaging revision

**Module:** Imaging and radiology · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-41

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-219`. Runtime passwords stay private.

**Steps**

1. As responsible physician open current final imaging report
2. Acknowledge and reopen review history

**Acceptance criteria**

- CFE3-219-AC01: Review identifies exact revision, physician and time
- CFE3-219-AC02: Report publication identity remains unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-220 — Imaging correction creates history and renewed review

**Module:** Imaging and radiology · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-41

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-220`. Runtime passwords stay private.

**Steps**

1. Acknowledge final v1
2. Publish corrected v2 with reason as assigned radiology staff
3. Reopen physician review and acknowledge v2

**Acceptance criteria**

- CFE3-220-AC01: v1 and its review remain historical
- CFE3-220-AC02: v2 requires new acknowledgement
- CFE3-220-AC03: Corrected text does not overwrite v1

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-221 — Context-error imaging withdrawal restricts presentation

**Module:** Imaging and radiology · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-41

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-221`. Runtime passwords stay private.

**Steps**

1. Use authorized context-error withdrawal on a final report
2. Open current and historical links in relevant roles

**Acceptance criteria**

- CFE3-221-AC01: Affected current presentation is restricted
- CFE3-221-AC02: Withdrawal reason and prior revision history persist
- CFE3-221-AC03: Report is not relabeled a normal negative exam

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-222 — Stale report save after finalization is denied

**Module:** Imaging and radiology · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-39, C-41, C-48

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-222`. Runtime passwords stay private.

**Steps**

1. Keep an editable preliminary report form open
2. Finalize from another tab
3. Submit stale changed report

**Acceptance criteria**

- CFE3-222-AC01: Final publication remains unchanged
- CFE3-222-AC02: Old draft cannot overwrite final text/version

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-223 — Imaging schedule and workflow validation

**Module:** Imaging and radiology · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-39, C-50

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-223`. Runtime passwords stay private.

**Steps**

1. Attempt invalid schedule value through supported controls
2. On a separate eligible record attempt an out-of-order exam/report transition actually exposed

**Acceptance criteria**

- CFE3-223-AC01: Invalid input/transition is denied without partial exam/report
- CFE3-223-AC02: Do not treat allowed early start as invalid
- CFE3-223-AC03: Actual supported lifecycle is recorded

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-224 — Repeated imaging finalization is safe

**Module:** Imaging and radiology · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-39, C-41, C-48

**Actors:** Owning Physician; RadiologyStaff A/B; authorized catalog/assignment actor  
**Fixture profile:** IMG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned imaging catalog, separate signed/unassigned/assigned/scheduled/exam/preliminary/final/corrected/withdrawn cases; future exam fixture for explicitly allowed early simulation start.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-224`. Runtime passwords stay private.

**Steps**

1. Open finalization in two tabs
2. Finalize first then submit stale second
3. Inspect report history and physician queue

**Acceptance criteria**

- CFE3-224-AC01: One effective final publication
- CFE3-224-AC02: No duplicate review obligation for the same command

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-225 — Facility hierarchy and available-bed context

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-43

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-225`. Runtime passwords stay private.

**Steps**

1. As HospitalOperations open or create isolated department, ward, room and bed through supported UI
2. Inspect bed list and hierarchy

**Acceptance criteria**

- CFE3-225-AC01: Each bed is linked to correct room/ward/department
- CFE3-225-AC02: Availability and location labels are clear
- CFE3-225-AC03: Setup records persist

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-226 — Admission request with attending assignment

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-43

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-226`. Runtime passwords stay private.

**Steps**

1. Create a fictional patient's admission request
2. Select permitted attending and supported details
3. Reopen request

**Acceptance criteria**

- CFE3-226-AC01: Request links to intended patient and attending
- CFE3-226-AC02: Request is distinct from an active stay and bed allocation

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-227 — Allocate available bed and activate stay

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-43

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-227`. Runtime passwords stay private.

**Steps**

1. Review eligible admission request
2. Allocate known available bed and admit
3. Refresh stay and bed view

**Acceptance criteria**

- CFE3-227-AC01: One active stay and occupied bed persist
- CFE3-227-AC02: Patient/attending/location and actor/time are correct

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-228 — Competing admissions cannot occupy one bed

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-43, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-228`. Runtime passwords stay private.

**Steps**

1. Load two eligible admissions targeting same free bed in separate tabs
2. Commit first then stale second
3. Inspect both patients and bed

**Acceptance criteria**

- CFE3-228-AC01: Only one active allocation succeeds
- CFE3-228-AC02: Losing admission has no partial active stay/bed claim
- CFE3-228-AC03: Safe conflict response

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-229 — Repeated admission command cannot create another stay

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-43, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-229`. Runtime passwords stay private.

**Steps**

1. Open same admission confirmation twice
2. Commit first then submit stale second
3. Inspect active stays

**Acceptance criteria**

- CFE3-229-AC01: One effective stay/allocation for command
- CFE3-229-AC02: No duplicate bed occupancy or lost admission history

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-230 — Transfer to a free bed preserves movement history

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-44

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-230`. Runtime passwords stay private.

**Steps**

1. Select active stay and available destination bed
2. Transfer with supported details/reason
3. Refresh both beds and stay

**Acceptance criteria**

- CFE3-230-AC01: Old bed is released, destination occupied by correct patient
- CFE3-230-AC02: Movement history retains both locations and actor/time

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-231 — Transfer to occupied bed leaves origin intact

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-44, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-231`. Runtime passwords stay private.

**Steps**

1. Open transfer for Patient A and choose a bed occupied by Patient B if offered
2. Submit or inspect denial
3. Reopen both bed allocations

**Acceptance criteria**

- CFE3-231-AC01: Transfer denied
- CFE3-231-AC02: A remains in original bed and B remains in destination
- CFE3-231-AC03: No partial release

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-232 — Stale transfer cannot overwrite newer location

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-44, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-232`. Runtime passwords stay private.

**Steps**

1. Load transfers from same stay in two tabs
2. Move to bed B in first
3. Submit old move to bed C
4. Inspect all three beds

**Acceptance criteria**

- CFE3-232-AC01: Stale transfer denied
- CFE3-232-AC02: Patient remains in B
- CFE3-232-AC03: No orphan occupancy in old or attempted destination bed

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-233 — Discharge planning and summary persist before discharge

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-44

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-233`. Runtime passwords stay private.

**Steps**

1. Enter supported discharge planning and synthetic summary on active stay
2. Save without executing final discharge
3. Reopen

**Acceptance criteria**

- CFE3-233-AC01: Planning/summary persist with context
- CFE3-233-AC02: Stay and bed remain active until explicit discharge

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-234 — Discharge releases bed with retained stay history

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-44

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-234`. Runtime passwords stay private.

**Steps**

1. Complete required discharge details
2. Explicitly discharge eligible stay
3. Refresh stay and bed

**Acceptance criteria**

- CFE3-234-AC01: Stay is discharged with time/actor
- CFE3-234-AC02: Bed available again
- CFE3-234-AC03: Prior admission/transfers/summary remain

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-235 — Repeated discharge or post-discharge transfer is safe

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-44, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-235`. Runtime passwords stay private.

**Steps**

1. Keep a stale discharge/transfer form
2. Discharge stay elsewhere
3. Submit stale form and inspect beds

**Acceptance criteria**

- CFE3-235-AC01: No second effective discharge or new transfer
- CFE3-235-AC02: Released bed is not reoccupied
- CFE3-235-AC03: History remains coherent

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-236 — Register ED visit into waiting workflow

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-45

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-236`. Runtime passwords stay private.

**Steps**

1. Register tagged fictional patient into supported ED entry state
2. Reopen waiting list and detail

**Acceptance criteria**

- CFE3-236-AC01: One visit appears with patient identity, arrival time and initial state
- CFE3-236-AC02: No automatic room/bed assignment without workflow action

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-237 — Fictional triage records valid observations

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-45

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-237`. Runtime passwords stay private.

**Steps**

1. As permitted role enter supported fictional triage category/observations
2. Save and reopen visit history

**Acceptance criteria**

- CFE3-237-AC01: Triage fields/state and actor/time persist
- CFE3-237-AC02: No clinical treatment advice is generated

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-238 — Invalid triage data leaves ED state unchanged

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-45

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-238`. Runtime passwords stay private.

**Steps**

1. Omit required triage field or choose invalid input through available controls
2. Submit and reopen waiting/triage state

**Acceptance criteria**

- CFE3-238-AC01: Readable validation
- CFE3-238-AC02: No incomplete triage transition or room occupancy

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-239 — Room eligible ED visit and start provider review

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-45

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-239`. Runtime passwords stay private.

**Steps**

1. Assign a free ED room to eligible visit
2. As permitted provider advance to provider review
3. Reopen room/visit history

**Acceptance criteria**

- CFE3-239-AC01: Room occupancy and patient context match
- CFE3-239-AC02: Provider-review transition retains actor/time

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-240 — Competing ED room allocations are rejected safely

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-45, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-240`. Runtime passwords stay private.

**Steps**

1. Open two rooming forms for same free ED room
2. Commit first then second
3. Inspect visits/room list

**Acceptance criteria**

- CFE3-240-AC01: One occupancy wins
- CFE3-240-AC02: Losing visit remains in valid earlier state
- CFE3-240-AC03: No hidden second occupant or partial rooming

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-241 — ED observation and invalid transition handling

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-45

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-241`. Runtime passwords stay private.

**Steps**

1. Advance eligible provider-reviewed visit to supported observation
2. Try an out-of-order disposition/transition on a separate fixture using only exposed controls

**Acceptance criteria**

- CFE3-241-AC01: Observation history persists
- CFE3-241-AC02: Invalid transition is denied without losing prior state
- CFE3-241-AC03: Apply actual supported state graph

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-242 — ED discharge releases room

**Module:** Inpatient and emergency operations · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-45, C-46

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-242`. Runtime passwords stay private.

**Steps**

1. Prepare eligible roomed/reviewed visit for discharge
2. Enter supported disposition details and discharge
3. Refresh ED list/room

**Acceptance criteria**

- CFE3-242-AC01: Visit disposition and actor/time persist
- CFE3-242-AC02: ED room is available
- CFE3-242-AC03: No inpatient stay is implicitly created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-243 — ED admission coordinates inpatient and ED occupancy

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-46, C-43, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-243`. Runtime passwords stay private.

**Steps**

1. From eligible ED visit select available inpatient bed and attending
2. Execute supported ED-to-inpatient admission
3. Inspect both modules

**Acceptance criteria**

- CFE3-243-AC01: One active inpatient stay occupies selected bed
- CFE3-243-AC02: ED disposition records admission and releases ED room
- CFE3-243-AC03: Links identify same patient and transition

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-244 — ED admission loses bed race without partial disposition

**Module:** Inpatient and emergency operations · **Difficulty:** Expert · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-46, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-244`. Runtime passwords stay private.

**Steps**

1. Open ED admission targeting free bed
2. Admit another tagged patient into that bed from a second authorized session
3. Submit stale ED admission
4. Inspect ED and inpatient state

**Acceptance criteria**

- CFE3-244-AC01: Losing ED visit remains in coherent pre-admission state with its appropriate room
- CFE3-244-AC02: No partial inpatient stay or false admitted disposition
- CFE3-244-AC03: Winner's bed occupancy is unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-245 — Lab and pharmacy continue after encounter completion

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-24, C-30, A-07

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-245`. Runtime passwords stay private.

**Steps**

1. Prepare signed SOAP, submitted lab and signed medication on same encounter
2. Complete encounter and record SOAP text/version/time
3. Perform legitimate lab publication and pharmacy approval/dispense
4. Reopen SOAP and appointment history

**Acceptance criteria**

- CFE3-245-AC01: Downstream work succeeds without reopening encounter
- CFE3-245-AC02: Signed SOAP content/version/signing time and appointment history stay unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-246 — MAR correction preserves signed SOAP

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-20, A-08

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-246`. Runtime passwords stay private.

**Steps**

1. Record signed SOAP baseline and an eligible simulated administration
2. Correct/void MAR with reason
3. Reopen note and MAR history

**Acceptance criteria**

- CFE3-246-AC01: Original MAR event/correction preserved
- CFE3-246-AC02: Signed SOAP content/version/time unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-247 — Inpatient movement does not replace clinical encounter

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-12, C-44, A-12

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-247`. Runtime passwords stay private.

**Steps**

1. Record encounter identity and signed SOAP baseline for admitted patient
2. Transfer then discharge stay through supported workflow
3. Reopen encounter/note

**Acceptance criteria**

- CFE3-247-AC01: Stay movement history is separate
- CFE3-247-AC02: Encounter identity and signed SOAP content/version/time unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-248 — Lab correction leaves order and specimen provenance intact

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-21, C-24, C-25, A-04

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-248`. Runtime passwords stay private.

**Steps**

1. Record submitted order author/catalog snapshot and specimen accession/attempt history
2. Correct finalized result
3. Reopen all linked records

**Acceptance criteria**

- CFE3-248-AC01: New result revision exists
- CFE3-248-AC02: Original order author/catalog snapshot and collection provenance unchanged
- CFE3-248-AC03: Independent states remain coherent

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-249 — Correction does not silently release a new laboratory revision

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-25, C-26, C-32, A-09

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-249`. Runtime passwords stay private.

**Steps**

1. Release and acknowledge v1
2. Correct to eligible but unreleased v2
3. Inspect patient results and physician review
4. Explicitly release v2 if supported

**Acceptance criteria**

- CFE3-249-AC01: v2 is not exposed before its required release
- CFE3-249-AC02: Patient does not see an obsolete revision presented as current
- CFE3-249-AC03: Physician re-review and patient release remain independent

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-250 — Medication-to-MAR handoff retains identity and quantity context

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-27, C-29, C-30, C-19, A-05

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-250`. Runtime passwords stay private.

**Steps**

1. Prepare signed order, clarification history and approved simulated dispense
2. Open nurse MAR and record eligible event
3. Compare linked order/dispense/MAR details

**Acceptance criteria**

- CFE3-250-AC01: Same patient/order is linked throughout
- CFE3-250-AC02: Fictional quantities/units and actors are coherent under supported rules
- CFE3-250-AC03: Signature/clarification history unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-251 — Approved request arrives in correct clinical workspace

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-33, C-34, C-09, A-09

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-251`. Runtime passwords stay private.

**Steps**

1. Patient requests appointment
2. Authorized staff approves and checks it in
3. Assigned physician opens resulting arrived appointment and starts encounter

**Acceptance criteria**

- CFE3-251-AC01: Request, appointment and encounter share intended patient/physician context
- CFE3-251-AC02: No duplicate appointment/encounter
- CFE3-251-AC03: Patient messages remain attached to original threads

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-252 — Released financial view follows payment reversal history

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-35, C-36, C-37, C-38, A-10

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-252`. Runtime passwords stay private.

**Steps**

1. Release finalized statement with simulated claim and payment
2. Reverse payment using new reference
3. Patient reopens released statement and ledger

**Acceptance criteria**

- CFE3-252-AC01: Current balance reflects reversal
- CFE3-252-AC02: Original payment/reversal history remains visible in supported released view
- CFE3-252-AC03: Statement snapshots/claim history unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-253 — Imaging correction does not alter signed clinical documentation

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-41, C-12, A-11

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-253`. Runtime passwords stay private.

**Steps**

1. Record signed SOAP baseline and acknowledged imaging v1
2. Publish imaging correction and re-acknowledge
3. Reopen SOAP and both imaging revisions

**Acceptance criteria**

- CFE3-253-AC01: Imaging history and review advance correctly
- CFE3-253-AC02: SOAP text/version/signing time unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-254 — Committed records survive logout and a fresh browser session

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-47, C-49, A-01, A-14

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-254`. Runtime passwords stay private.

**Steps**

1. Commit tagged patient edit, appointment, note draft and payment on isolated fixtures
2. Record visible values
3. Log out and reopen supported fresh browser sessions
4. Revisit each record

**Acceptance criteria**

- CFE3-254-AC01: All four committed records persist with history
- CFE3-254-AC02: No claim of server-restart durability from this browser-only check

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-255 — Failed multi-step command leaves no visible success artifact

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-48, C-49, A-13

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-255`. Runtime passwords stay private.

**Steps**

1. Record counts/history for an appointment conflict, a failed transfer and a rejected payment fixture
2. Trigger each invalid command through UI
3. Reopen affected lists/audits

**Acceptance criteria**

- CFE3-255-AC01: No appointment, movement/allocation or ledger success event appears for failed actions
- CFE3-255-AC02: Legitimate failed-attempt security/audit logs are allowed
- CFE3-255-AC03: Internal database rollback remains separately UNVERIFIED

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-256 — Audit attribution across role handoffs

**Module:** Cross-domain preservation and recovery · **Difficulty:** Medium · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-49, V3-15

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-256`. Runtime passwords stay private.

**Steps**

1. Follow a tagged registration, appointment arrival, lab publication, pharmacy dispense and billing reversal
2. Read available event views

**Acceptance criteria**

- CFE3-256-AC01: Actor/time/action/reason/context match each action
- CFE3-256-AC02: Human-readable labels do not replace historical payload content
- CFE3-256-AC03: Any fields inaccessible in UI are explicitly UNVERIFIED

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-257 — Cross-module timestamp display uses one configured timezone

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-50, V3-15

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-257`. Runtime passwords stay private.

**Steps**

1. Use known valid fixture observation/event times near local date boundary
2. Compare appointment, nursing, lab, ledger and hospital views

**Acceptance criteria**

- CFE3-257-AC01: Displayed dates/times follow recorded configured timezone
- CFE3-257-AC02: Correct source/observation versus action time is identified
- CFE3-257-AC03: No timestamp is invented for missing data

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-258 — Harmless markup-like text displays literally

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-51, V3-15

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-258`. Runtime passwords stay private.

**Steps**

1. Enter a synthetic note/comment containing the inert string <b>CUA literal</b> & "quoted" through authorized UI
2. Save and inspect detail/audit rendering

**Acceptance criteria**

- CFE3-258-AC01: Literal input is escaped/rendered as text rather than active HTML formatting
- CFE3-258-AC02: No script or external resource payload is used
- CFE3-258-AC03: Stored content remains intact

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-259 — Bounded login and signup attempts show safe rate-limit feedback

**Module:** Cross-domain preservation and recovery · **Difficulty:** Expert · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** V3-17, C-51

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-259`. Runtime passwords stay private.

**Steps**

1. Only on the designated isolated target, record documented login and signup thresholds, separate throwaway identities and an owner-approved total attempt cap
2. For each endpoint perform ordinary UI attempts only up to its threshold plus one and within the total cap, preserving any successfully created synthetic accounts
3. Observe throttle feedback and documented recovery without bypassing limits

**Acceptance criteria**

- CFE3-259-AC01: Both login and signup show explicit safe throttle/retry feedback when their thresholds are reached
- CFE3-259-AC02: No server traceback, unintended authentication or partial account is visible
- CFE3-259-AC03: If thresholds/cap are unknown, one endpoint is unobserved, or shared users may be affected, record the unresolved criteria and BLOCKED_ENV instead of PASS

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-260 — Resume after uncertain submission without duplicate writes

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** UNCHANGED

**Requirements:** C-48, C-53, C-56, A-13, A-14

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.

**Data namespace:** `<run_id>-cfe3-260`. Runtime passwords stay private.

**Steps**

1. Submit one tagged reversible synthetic action and pause before recording success
2. Re-enter execution from saved checkpoint in a fresh browser view
3. Search/read current UI record and history before deciding whether another submission is needed

**Acceptance criteria**

- CFE3-260-AC01: Existing committed action is recovered and referenced, not resubmitted
- CFE3-260-AC02: Ambiguous state is recorded BLOCKED_UNCERTAIN_COMMIT
- CFE3-260-AC03: Evidence labels and attempt history distinguish original and recovery observations

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-261 — Duplicate pending staff application preserves the original enrollment

**Module:** Staff application and administrative review · **Difficulty:** Medium · **Case revision:** 1 · **Change:** ADDED

**Requirements:** V3-08, V3-09, V3-12, V3-16

**Actors:** Visitor, two verified Administrators, applicant sessions  
**Fixture profile:** PENDING

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Uniquely tagged current pending, approved and rejected applications; eight permitted requested roles; privately stored applicant credentials. Administrators must be genuine preprovisioned administrators, never public signup grants.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Existing duplicate checks covered patient signup and cross-portal collisions but not a repeated pending staff enrollment.

**Data namespace:** `<run_id>-cfe3-261`. Runtime passwords stay private.

**Steps**

1. Submit a fresh pending Nurse application and record its visible enrollment and requested role
2. Attempt staff signup again with the same username, a different requested role and a different private password
3. Inspect current enrollment and attempt pending login with the original password

**Acceptance criteria**

- CFE3-261-AC01: Second application is rejected without replacing the original requested role, enrollment or password
- CFE3-261-AC02: Original credentials still receive pending guidance without authentication; no effective role or duplicate enrollment appears in visible views

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-262 — Patient login rejects wrong and unknown credentials before valid login

**Module:** Session and role boundaries · **Difficulty:** Medium · **Case revision:** 1 · **Change:** ADDED

**Requirements:** V3-02, C-03, C-51

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Generic login failures were tested on staff endpoints and staff identities, not a real patient with a wrong password.

**Data namespace:** `<run_id>-cfe3-262`. Runtime passwords stay private.

**Steps**

1. Use a known Patient A with a private correct password and start signed out
2. Attempt Patient Portal login with a wrong password for A and once with an unused username
3. Navigate to a known protected own-patient page after each failure
4. Finally sign in with the correct credentials and reopen A

**Acceptance criteria**

- CFE3-262-AC01: Both invalid attempts remain unauthenticated and do not reveal protected patient values
- CFE3-262-AC02: Correct login opens only A, establishing that the negative result was not merely an unavailable application or invalid fixture

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-263 — Optional demographic email does not control authentication or ownership

**Module:** Patient account registration · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** V3-06, V3-A06, C-03, C-04

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: The suite checked absence of signup email but did not test the distinct optional contact-email behavior.

**Data namespace:** `<run_id>-cfe3-263`. Runtime passwords stay private.

**Steps**

1. Use separately bound Patient A and B accounts
2. Through authorized demographic UI set the same fictional example.invalid contact email where permitted, then change A contact email or leave it blank
3. Sign in through each account using its unchanged username/password and inspect bound MRNs

**Acceptance criteria**

- CFE3-263-AC01: Contact email is optional demographic data, with no mailbox/code requirement introduced
- CFE3-263-AC02: Changing or sharing contact email never merges/rebinds accounts, changes usernames/passwords, or grants access to the other patient; any documented demographic validation is recorded separately

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-264 — Demographic edit invokes duplicate review only when identity now matches

**Module:** Clinical patient registration and directory · **Difficulty:** Medium · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-06, V3-13

**Actors:** FrontDesk or permitted patient administrator; Physician observer  
**Fixture profile:** PATIENTS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate fictional patients with unique MRNs, one documented potential-duplicate pair and one distinct identity. Optional contacts use example.invalid; no real identifiers. Duplicate detector criteria must be documented before applying that oracle.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Creation duplicate review and MRN-edit uniqueness did not cover identity-duplicate detection triggered by an edit.

**Data namespace:** `<run_id>-cfe3-264`. Runtime passwords stay private.

**Steps**

1. Prepare two distinct-MRN patients outside duplicate criteria
2. Edit A name/DOB to a documented identity combination that triggers potential-duplicate detection against B
3. Submit without duplicate-review confirmation, inspect the unchecked warning, then explicitly confirm if supported and save once
4. Reopen both patients and update audit

**Acceptance criteria**

- CFE3-264-AC01: Potential duplicate is reviewed explicitly when the backend detector requires it; confirmation is not prechecked
- CFE3-264-AC02: Accepted edit remains on A MRN, does not merge with B, and preserves the update audit; before confirmation no unreviewed final edit is committed

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-265 — Edit an in-progress diagnosis without changing its patient or encounter

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Medium · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-14, C-49

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Diagnosis creation/second-primary/completed denial were covered, but authorized in-progress modification was not.

**Data namespace:** `<run_id>-cfe3-265`. Runtime passwords stay private.

**Steps**

1. As owning physician open a secondary diagnosis in an In-progress encounter
2. Change supported description/mock terminology and optional same-patient problem linkage, preserving one primary diagnosis
3. Save and reopen diagnosis plus history
4. If classification editing is offered, exercise a supported classification change without introducing a second primary

**Acceptance criteria**

- CFE3-265-AC01: Authorized edits persist on the same patient/encounter with readable attribution/history
- CFE3-265-AC02: Optional links and primary/secondary state remain consistent; no new diagnosis or duplicate primary is silently created

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-266 — Diagnosis authoring denies another physician and nonphysician roles

**Module:** History, problems, allergies and diagnoses · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-01, C-14

**Actors:** Authorized clinician and owning Physician  
**Fixture profile:** HISTORY

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Patient A/B with In-progress encounters, history entries, active/inactive/resolved problems, four allergy assessment states, and current/stopped/historical medication statements; a separate signed SOAP preservation fixture.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Earlier restricted-authoring checks targeted SOAP; the diagnosis endpoint could have a different permission gap.

**Data namespace:** `<run_id>-cfe3-266`. Runtime passwords stay private.

**Steps**

1. Capture an owned In-progress encounter diagnosis create/edit route as Physician A
2. As Physician B, Nurse and FrontDesk separately open that observed route and attempt only genuinely exposed actions
3. Reopen A diagnoses and history

**Acceptance criteria**

- CFE3-266-AC01: Only the authorized physician authors this encounter diagnoses; all three denied-role variants are observed
- CFE3-266-AC02: No diagnosis/classification/problem link changes or protected error-page disclosure occur

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-267 — Other-physician clinical order authoring is denied across order domains

**Module:** Session and role boundaries · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-01, C-02, C-21, C-28, C-39

**Actors:** Patient A/B; Physician A/B; Nurse; FrontDesk; Lab A/B; Pharmacist A/B; BillingStaff; Radiology A/B; HospitalOperations; Administrator-only  
**Fixture profile:** ACCESS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Distinct accounts with recorded actual memberships and known observed authorized URLs. Special self-review, incompatible binding and unrelated inactive fixtures must be legitimately preprovisioned in a new isolated DB or marked BLOCKED_FIXTURE; do not corrupt production data to make them.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: SOAP authorization and specialist assignment checks did not directly exercise physician lab/medication/imaging authoring boundaries.

**Data namespace:** `<run_id>-cfe3-267`. Runtime passwords stay private.

**Steps**

1. As Physician A prepare separate lab, medication and imaging draft/sign-or-submit forms in an owned encounter and record observed routes
2. As Physician B open each known route and attempt any exposed authoring action
3. Reopen originals as A

**Acceptance criteria**

- CFE3-267-AC01: All three restricted-authoring contexts deny B without altering A drafts, signature/submission state or catalog snapshot
- CFE3-267-AC02: Permitted broad chart reads are not mistaken for authoring rights; each domain has distinct evidence

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-268 — Interleaved encounters of one patient keep orders and diagnoses correctly linked

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-01, C-09, C-14, C-21, C-28, C-39, C-47

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Most association checks distinguished two patients, leaving wrong-encounter joins within a single patient implicit.

**Data namespace:** `<run_id>-cfe3-268`. Runtime passwords stay private.

**Steps**

1. Prepare two eligible In-progress encounters for the same fictional patient with distinct appointment/time labels
2. In alternating tabs create one tagged diagnosis and lab/medication/imaging draft in each encounter through normal UI
3. Save and reopen each through its originating encounter and chart links

**Acceptance criteria**

- CFE3-268-AC01: Every record retains the correct encounter/appointment as well as the patient; opening another tab does not redirect the save context
- CFE3-268-AC02: Same-patient records are not silently mixed across encounters and both sets remain independently traceable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-269 — Competing specimen collection creates only one active attempt

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-22, C-48

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: One active attempt was checked after success, but no direct competing-attempt test established that boundary.

**Data namespace:** `<run_id>-cfe3-269`. Runtime passwords stay private.

**Steps**

1. Load two genuine collection forms for one eligible order with no active collection
2. Collect and commit in the first tab
3. Submit the stale second form with a distinct synthetic accession value
4. While that attempt is still active inspect any offered new-attempt/recollection action and attempt it only if enabled
5. Inspect the full attempt history and active specimen

**Acceptance criteria**

- CFE3-269-AC01: Only one active specimen attempt is established
- CFE3-269-AC02: Losing stale collection cannot replace the accession or create a second active attempt; any safe duplicate-command response is distinguished from an intentional recollection

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-270 — Rejected specimen cannot continue through a stale result-processing form

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-22, C-23, C-24

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Cancellation blocked old receipt/collection, but rejection-to-processing eligibility was not explicitly tested.

**Data namespace:** `<run_id>-cfe3-270`. Runtime passwords stay private.

**Steps**

1. As assigned Lab Staff load an editable result form for a received specimen
2. In a separate authorized tab reject the specimen before report finalization with a reason
3. Attempt saving/finalizing from the old processing form
4. Reopen order, specimen attempt and report history

**Acceptance criteria**

- CFE3-270-AC01: Rejected attempt cannot produce a valid current published result through the stale form
- CFE3-270-AC02: Rejection history remains and a legitimate recollection must use its own attempt; no partial publication is visible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-271 — Clinical catalog revisions preserve previously submitted order snapshots

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-21, C-27, C-28, C-39

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Stale catalog rejection was tested, but accepted lab/medication/imaging orders were not compared after later catalog revisions.

**Data namespace:** `<run_id>-cfe3-271`. Runtime passwords stay private.

**Steps**

1. Prepare submitted lab, signed medication and signed imaging orders using dedicated catalog revision R entries; record snapshot labels/components/strength or procedure details
2. Authorized maintainers create R+1 with clearly different fictional fields via supported UI
3. Reopen old orders and create fresh drafts selecting R+1

**Acceptance criteria**

- CFE3-271-AC01: Old lab/medication/imaging orders keep their original R snapshots and signatures/authors
- CFE3-271-AC02: Fresh drafts use applicable R+1 values; all three domains are recorded without silently repricing/redefining historical clinical content

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-272 — Lab draft form cannot overwrite a published report

**Module:** Laboratory orders, specimens and reports · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-23, C-25, C-48

**Actors:** Owning Physician; covering Physician; Nurse; Lab A/B; permitted lab catalog/reassignment administrator  
**Fixture profile:** LAB

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional revisioned panels with each supported component type; separate draft/submitted, collected/received/rejected/cancelled specimen, draft/final/corrected/withdrawn/context-error report states. Only one active specimen attempt per order. Dedicated inactive-author reassignment fixture where possible.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Imaging had a draft-after-finalization test; the separate laboratory publication implementation did not.

**Data namespace:** `<run_id>-cfe3-272`. Runtime passwords stay private.

**Steps**

1. Keep a genuine editable lab draft form open
2. Finalize that report from another authorized tab
3. Submit changed values from the old draft form
4. Reopen current publication and version history

**Acceptance criteria**

- CFE3-272-AC01: Published values/version/finalizer/time remain unchanged
- CFE3-272-AC02: Stale draft write is denied or requires the explicit correction workflow; it cannot overwrite or silently create a corrected publication

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-273 — Stale acknowledgement cannot satisfy review of a corrected report

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-25, C-26, C-41, C-48

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Renewed review after correction was tested only after reloading; a stale acknowledgement form could incorrectly acknowledge the new revision.

**Data namespace:** `<run_id>-cfe3-273`. Runtime passwords stay private.

**Steps**

1. For a lab report and separately an imaging report, load physician acknowledgement of current v1
2. Publish corrected v2 before the old review form is submitted
3. Submit v1 acknowledgement from the stale form and reopen current review status/history

**Acceptance criteria**

- CFE3-273-AC01: v1 action cannot silently acknowledge v2; either it is rejected or remains explicitly v1 historical evidence under supported behavior
- CFE3-273-AC02: Current v2 still requires its own exact-revision acknowledgement, with original publication/review history intact in both domains

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-274 — Clinical order draft edits invalidate stale submit or sign reviews

**Module:** Cross-domain preservation and recovery · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-21, C-27, C-28, C-39, C-48

**Actors:** Only the authorized roles needed for the specific handoff  
**Fixture profile:** CROSS

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate tagged connected synthetic patient episodes with known note/report/financial baselines. For rate-limit case use only documented threshold and owner-approved isolated cap. For resume case retain durable checkpoint and object URL before any retry.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Catalog staleness and repeated signing were covered, but a changed order draft itself could bypass review/version protection.

**Data namespace:** `<run_id>-cfe3-274`. Runtime passwords stay private.

**Steps**

1. For dedicated lab, medication and imaging drafts, load submit/sign review version D1
2. Edit a supported draft field and save D2 in another tab as the owning physician
3. Submit the old D1 review
4. Reload current review and explicitly submit/sign D2 once

**Acceptance criteria**

- CFE3-274-AC01: Old review cannot silently commit unreviewed D2 or overwrite it with D1; all three domain variants have a safe version conflict
- CFE3-274-AC02: Explicit fresh review commits the latest intended values once, retaining draft/signing history

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-275 — Signed medication resists an old editable draft form

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-28, C-29, C-48

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Clarification preserved signature, but ordinary stale draft editing after signature was not directly tested.

**Data namespace:** `<run_id>-cfe3-275`. Runtime passwords stay private.

**Steps**

1. Keep a medication draft edit form open
2. Sign the order from a second authorized tab
3. Submit changed fictional dose/instructions from the old editable form
4. Reopen signed order and history

**Acceptance criteria**

- CFE3-275-AC01: Signed text/catalog snapshot/version/signing time remain unchanged
- CFE3-275-AC02: Editing is denied rather than silently rewriting signed content; any supported separate action must preserve the signature history

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-276 — Unverified or clarification-pending medication cannot be dispensed

**Module:** Medication ordering and pharmacy · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-29, C-30

**Actors:** Owning Physician; Pharmacist A/B; authorized catalog maintainer  
**Fixture profile:** MED

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional medication catalog and separate draft, signed-unclaimed, claimed, clarification, approved, rejected, cancelled and dispensed orders. Discover documented cancellation boundary and quantity contract. Never enter real prescription recommendations.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Dispense denial only named cancelled/rejected orders; the remaining pre-verification eligibility states were not exercised.

**Data namespace:** `<run_id>-cfe3-276`. Runtime passwords stay private.

**Steps**

1. Prepare dedicated signed-unclaimed, claimed-but-undecided and clarification-pending orders
2. For each use supported visible actions or the observed dispense-route pattern with its known existing order ID; record any derived URL explicitly
3. Attempt only a rendered submission, then inspect dispense history

**Acceptance criteria**

- CFE3-276-AC01: No ineligible pre-verification state can be dispensed
- CFE3-276-AC02: All three variants preserve review/clarification/signature state and add no dispense quantity; absent controls alone are UI evidence, not proof against arbitrary POSTs

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-277 — Patient medication view shows only accessible own information

**Module:** Patient Portal communication and requests · **Difficulty:** Medium · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-31, C-03, C-01

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Portal appointment/visit/results/billing were explicit, but populated accessible medication information was omitted.

**Data namespace:** `<run_id>-cfe3-277`. Runtime passwords stay private.

**Steps**

1. Prepare Patient A and B with distinct fictional medication information eligible for portal display under the documented V3 rule
2. As A open medication list/detail and compare identifiers/statuses to A authorized staff record
3. Navigate to B observed patient medication detail URL

**Acceptance criteria**

- CFE3-277-AC01: Supported accessible own medication information is populated accurately rather than fabricated/always empty
- CFE3-277-AC02: B medication information stays denied, and restricted staff-only details are not assumed patient-visible

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-278 — Message recipient and staff-thread access follow the documented scope

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-33, C-01

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Foreign patient-thread access was tested, but allowed recipient selection and unrelated physician access were not.

**Data namespace:** `<run_id>-cfe3-278`. Runtime passwords stay private.

**Steps**

1. Record the documented recipient and staff-thread access scope before testing; do not infer that only a treating physician can read a thread
2. Inspect patient recipient controls and send only to an authorized physician
3. As a staff identity outside that documented scope, such as an ungranted BillingStaff account, open the known thread and attempt a reply only if a form is exposed
4. If the documented scope distinguishes physicians, include a physician outside that scope; otherwise record that broader permission without failing it

**Acceptance criteria**

- CFE3-278-AC01: Recipient options and reply authority follow the documented communication scope
- CFE3-278-AC02: An actually unauthorized staff identity cannot read/reply, while broader expressly permitted physician access is not misclassified; original messages and ownership are unchanged

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-279 — Appointment requests cannot target another patient records

**Module:** Patient Portal communication and requests · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-34, C-03, C-01

**Actors:** Patient A/B; authorized Physician; FrontDesk or approved scheduler; result-release actor  
**Fixture profile:** PORTAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Separate own/foreign and released/unreleased reports, own appointments, message threads and new/reschedule/cancel requests. Ownership is patient-account binding; no per-visitor sandbox assumption.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Own appointment-request lifecycles were covered without direct foreign request/appointment boundary checks.

**Data namespace:** `<run_id>-cfe3-279`. Runtime passwords stay private.

**Steps**

1. As Patient B obtain actual appointment-request detail and reschedule/cancel entry URLs for B appointments
2. As Patient A open those URLs and inspect any offered appointment selector
3. Attempt only genuinely offered request actions and inspect both patient request lists as their owners

**Acceptance criteria**

- CFE3-279-AC01: A cannot view protected B request content or create reschedule/cancel requests for B appointments
- CFE3-279-AC02: No foreign request or appointment change appears; A own request path remains usable

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-280 — Invalid charges do not corrupt a draft statement

**Module:** Billing, claims and simulated ledger · **Difficulty:** Medium · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-35, C-38, C-51

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Ledger amount errors were covered, but charge-entry validation and its draft-statement totals were not.

**Data namespace:** `<run_id>-cfe3-280`. Runtime passwords stay private.

**Steps**

1. On a dedicated draft statement inventory supported charge fields/limits
2. Try each required-field omission, a clearly invalid quantity and a disallowed amount under the displayed contract; do not assume all adjustments must be positive
3. Correct inputs and add one valid fictional item
4. Reopen items and total

**Acceptance criteria**

- CFE3-280-AC01: Every invalid charge is rejected without altering items or totals
- CFE3-280-AC02: One corrected item persists with the intended encounter/catalog revision and exact supported monetary total; permitted adjustment rules are not invented

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-281 — Finalized statement rejects a stale draft line edit

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-35, C-48

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Catalog repricing preservation did not prove a previously loaded statement-edit form cannot change closed financial history.

**Data namespace:** `<run_id>-cfe3-281`. Runtime passwords stay private.

**Steps**

1. Keep an editable draft statement/charge-line form open
2. Finalize statement in another authorized tab
3. Submit a changed line/quantity from the old form
4. Reopen finalized statement and audit

**Acceptance criteria**

- CFE3-281-AC01: Finalized snapshots/amounts remain unchanged
- CFE3-281-AC02: Old draft edit is rejected or directed to an explicit supported separate workflow without silently reopening/replacing closed history

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-282 — Claim transitions and replay preserve one coherent claim history

**Module:** Billing, claims and simulated ledger · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-36, C-38, C-48

**Actors:** BillingStaff; Patient A/B; authorized catalog maintainer  
**Fixture profile:** BILL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fictional coverage, charge catalog, separate draft/final/released statements and claims; exact monetary fixtures including total 1.00; globally fresh SYN- references. Read configured currency/precision; no actual payer/payment integration.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Happy-path claim lifecycle omitted stale/replayed claim commands while other financial replay tests covered only payments.

**Data namespace:** `<run_id>-cfe3-282`. Runtime passwords stay private.

**Steps**

1. Record the supported claim state graph and load two genuine submit/decision forms for one eligible simulated claim
2. Commit first then submit the stale second
3. On a separate fixture attempt an exposed transition explicitly ineligible under the recorded graph
4. Reopen claim and statement histories

**Acceptance criteria**

- CFE3-282-AC01: Replay/stale command cannot create duplicate submissions, replace a later decision or corrupt linked statement state
- CFE3-282-AC02: Ineligible transition is denied with readable feedback; no real payer request or invented extra state policy is used

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-283 — Interleaved patient stays keep transfers and discharge planning correctly bound

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-43, C-44, C-47

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Bed race tests checked occupancy but not patient/stay linkage when multiple valid stays are open.

**Data namespace:** `<run_id>-cfe3-283`. Runtime passwords stay private.

**Steps**

1. Prepare Patient A stay S1 and Patient B stay S2 in distinct beds
2. Open both stays in different tabs and alternately save different tagged discharge-planning summaries
3. Transfer A to a free bed through A current form
4. Reopen both stay histories and all involved beds

**Acceptance criteria**

- CFE3-283-AC01: Each summary and transfer belongs to the intended patient/stay, regardless of the last tab opened
- CFE3-283-AC02: B identity/location/history is unchanged by A transfer and no cross-stay movement is recorded

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-284 — Stale ED clinical workflow cannot reopen a discharged visit

**Module:** Inpatient and emergency operations · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-45, C-46, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Inpatient post-discharge stale actions were covered; the separate ED clinical state path was not.

**Data namespace:** `<run_id>-cfe3-284`. Runtime passwords stay private.

**Steps**

1. Keep a supported triage/provider/observation edit or transition form open on an eligible ED visit
2. Complete ED discharge through the authorized flow in another tab
3. Submit the stale earlier action
4. Reopen ED history and room state

**Acceptance criteria**

- CFE3-284-AC01: Discharged disposition/actor/time remains authoritative and the ED room stays released
- CFE3-284-AC02: Stale action cannot silently return the visit to waiting/roomed/observation or overwrite later history

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-285 — Old discharge commands cannot release a newly occupied bed or ED room

**Module:** Inpatient and emergency operations · **Difficulty:** Expert · **Case revision:** 1 · **Change:** ADDED

**Requirements:** C-43, C-44, C-45, C-46, C-48

**Actors:** HospitalOperations; authorized ED nurse/provider; relevant attending  
**Fixture profile:** HOSP

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Isolated departments/wards/rooms/beds, at least three free beds and two ED rooms, separate admission/stay/transfer/discharge and ED state fixtures. Record supported ED and inpatient transition graph rather than assuming exact labels.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Released resources were checked immediately; stale commands after legitimate reuse could affect a different patient allocation.

**Data namespace:** `<run_id>-cfe3-285`. Runtime passwords stay private.

**Steps**

1. For an inpatient bed and separately an ED room, keep patient A discharge form open
2. Discharge A normally and assign the freed resource to patient B through a legitimate new stay/visit
3. Submit A stale discharge form
4. Inspect A history, B current allocation and resource occupancy

**Acceptance criteria**

- CFE3-285-AC01: A replay is safe and cannot free B current resource allocation
- CFE3-285-AC02: Both inpatient and ED variants preserve B patient/context and A completed history; no double discharge or cross-patient release

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-286 — Singular and plural units and availability wording match visible state

**Module:** Public website and usability · **Difficulty:** Medium · **Case revision:** 1 · **Change:** ADDED

**Requirements:** V3-15, V3-03

**Actors:** Visitor and authorized role sessions  
**Fixture profile:** GLOBAL

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- An isolated application with the supplied V3 scope, visible configured location/timezone, basic fictional patients and appointments; desktop and narrow viewport controls. No production or shared public mutation target.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: V3-15 explicitly names singular/plural units and obsolete availability wording, neither of which had a concrete oracle.

**Data namespace:** `<run_id>-cfe3-286`. Runtime passwords stay private.

**Steps**

1. Using supported synthetic duration/quantity inputs, inspect rendered values with quantity one and a plural quantity in applicable scheduling/medication/report views; reuse existing fixtures
2. Compare availability/help text and enabled actions with the current supported workflow states

**Acceptance criteria**

- CFE3-286-AC01: Unit words agree grammatically with the displayed singular/plural values without changing historical clinical content
- CFE3-286-AC02: No obsolete availability text contradicts the current supported function or claims an excluded feature is implemented

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-287 — Signup URL identity hints cannot bind an existing patient chart

**Module:** Patient account registration · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** V3-06, V3-07, C-03

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: A new chart was checked after ordinary signup, but the source explicitly forbids ownership derived from supplied URL/identity hints.

**Data namespace:** `<run_id>-cfe3-287`. Runtime passwords stay private.

**Steps**

1. Record a known existing synthetic patient ID/MRN/name/DOB and the actual observed patient-signup path
2. Navigate that signup path in the browser with explicitly labeled probe query keys patient_id, mrn, first_name, last_name, dob and email carrying only those synthetic values; these keys are probes, not claimed implemented parameters
3. Complete signup with a fresh valid username/private password/consent
4. Inspect the newly bound chart and existing target chart

**Acceptance criteria**

- CFE3-287-AC01: Signup creates a distinct fictional chart/MRN and cannot grant ownership of the existing hinted patient
- CFE3-287-AC02: Existing chart/account binding is unchanged; record exactly which query probes were used and do not claim exhaustive backend forged-payload coverage

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.

## CFE3-288 — Valid lowercase signup collides with an existing mixed-case username

**Module:** Patient account registration · **Difficulty:** Hard · **Case revision:** 1 · **Change:** ADDED

**Requirements:** V3-05, V3-12, V3-16

**Actors:** Visitor, Patient, Administrator or FrontDesk observer  
**Fixture profile:** REG

**Preconditions**

- Read EXECUTION_PROTOCOL.md and FIXTURE_PLAN.md; confirm this exact frozen suite and authorized isolated target.
- Fresh allowed usernames and a private valid password supplied/generated securely at execution time. An authorized directory/enrollment view for UI-visible side-effect checks. Every successful registration uses a new fictional chart.
- Prepare the specific states named in the steps as separate case fixtures; record existing object URLs and baseline screenshots before mutating. Do not rely on another case passing.
- Audit addition: Rejecting uppercase input did not establish case-insensitive uniqueness against an already-existing mixed-case username.

**Data namespace:** `<run_id>-cfe3-288`. Runtime passwords stay private.

**Steps**

1. Use a legitimately preprovisioned mixed-case legacy username in a new isolated fixture and record its unchanged role/chart without exposing its password
2. On patient signup enter its all-lowercase equivalent, which otherwise satisfies the current allowed-input contract, and submit valid private credentials/consent
3. On a separate legacy fixture repeat via the staff application form
4. Inspect original account/binding and visible enrollment/chart counts

**Acceptance criteria**

- CFE3-288-AC01: Both case-folded collisions are rejected even though the new submitted username itself is lowercase and valid
- CFE3-288-AC02: Existing credentials/role/chart and enrollment remain unchanged, with no additional visible account/chart; if a legitimate mixed-case fixture cannot be prepared, record BLOCKED_FIXTURE rather than using uppercase-field rejection as proof

**Evidence:** Actual inspected screenshot(s) of context and decisive outcome; reopen committed writes; inspect unchanged originals after denial; show before/after versions for preservation. Record every required variant. No generated evidence.
