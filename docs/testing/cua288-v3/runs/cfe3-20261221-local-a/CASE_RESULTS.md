# Frozen288 case results

245 PASS,13 FAIL,30 BLOCKED. See each linked attempt for exact actions, criterion verdicts and evidence; BLOCKED is notPASS.

| Case | Result | Title | Detail |
|---|---|---|---|
| [CFE3-001](attempts/CFE3-001/attempt-001.json) | PASS | Landing identity and four entry paths |  |
| [CFE3-002](attempts/CFE3-002/attempt-001.json) | PASS | Login and registration scope wording |  |
| [CFE3-003](attempts/CFE3-003/attempt-001.json) | FAIL | Mobile navigation and table containment | At narrow width, horizontal patient-directory scrolling hides both patient name and MRN, violating identity-retention criterion AC02. |
| [CFE3-004](attempts/CFE3-004/attempt-001.json) | PASS | Keyboard navigation and visible focus |  |
| [CFE3-005](attempts/CFE3-005/attempt-001.json) | BLOCKED | Dashboard figures reconcile with visible data | Own agenda and six recent encounters matched the ledger; opening the recent Demo02 encounter reached encounter 6 In progress v1 and SOAP 6 Draft v1. No usable second Physician login exists to establish a B-owned appointment/encounter and exercise the mandatory cross-owner branch. |
| [CFE3-006](attempts/CFE3-006/attempt-001.json) | PASS | Role and location context in staff shell |  |
| [CFE3-007](attempts/CFE3-007/attempt-001.json) | PASS | New patient honest empty dashboard |  |
| [CFE3-008](attempts/CFE3-008/attempt-001.json) | PASS | Desktop table and status readability |  |
| [CFE3-009](attempts/CFE3-009/attempt-001.json) | FAIL | Demo notice across representative screen types | Bare403/defaultCSRF403/Django404 error responses omit the required DEMO notice. Compound page-type state coverage and some historical exact route/role mappings remain partial; universal notice compliance cannot be certified. |
| [CFE3-010](attempts/CFE3-010/attempt-001.json) | PASS | Long synthetic text and readable historical display |  |
| [CFE3-011](attempts/CFE3-011/attempt-001.json) | PASS | Valid registration creates a new linked chart |  |
| [CFE3-012](attempts/CFE3-012/attempt-001.json) | PASS | Minimum username length accepted |  |
| [CFE3-013](attempts/CFE3-013/attempt-001.json) | PASS | Maximum username length accepted |  |
| [CFE3-014](attempts/CFE3-014/attempt-001.json) | PASS | Too-short username rejected |  |
| [CFE3-015](attempts/CFE3-015/attempt-001.json) | PASS | Too-long username rejected |  |
| [CFE3-016](attempts/CFE3-016/attempt-001.json) | PASS | Allowed username character set |  |
| [CFE3-017](attempts/CFE3-017/attempt-001.json) | PASS | Uppercase username fails lowercase contract |  |
| [CFE3-018](attempts/CFE3-018/attempt-001.json) | PASS | Disallowed username characters |  |
| [CFE3-019](attempts/CFE3-019/attempt-001.json) | PASS | Exact duplicate patient username |  |
| [CFE3-020](attempts/CFE3-020/attempt-001.json) | PASS | Username collision across portal types |  |
| [CFE3-021](attempts/CFE3-021/attempt-001.json) | PASS | Missing username validation |  |
| [CFE3-022](attempts/CFE3-022/attempt-001.json) | PASS | Missing password fields validation |  |
| [CFE3-023](attempts/CFE3-023/attempt-001.json) | PASS | Password confirmation mismatch |  |
| [CFE3-024](attempts/CFE3-024/attempt-002.json) | PASS | Password length boundary |  |
| [CFE3-025](attempts/CFE3-025/attempt-001.json) | PASS | All-numeric password rejected |  |
| [CFE3-026](attempts/CFE3-026/attempt-001.json) | FAIL | Common password rejected | The frozen common-password test string was accepted instead of rejected; the new account authenticated and created a persisted chart. |
| [CFE3-027](attempts/CFE3-027/attempt-001.json) | PASS | Consent is explicit and mandatory |  |
| [CFE3-028](attempts/CFE3-028/attempt-001.json) | PASS | Two-tab registration collision and visible rollback |  |
| [CFE3-029](attempts/CFE3-029/attempt-001.json) | PASS | All eight supported requested roles |  |
| [CFE3-030](attempts/CFE3-030/attempt-001.json) | PASS | Public role options exclude Administrator |  |
| [CFE3-031](attempts/CFE3-031/attempt-001.json) | FAIL | Staff form uses the final credential and consent contract | The exact frozen common-password variant was accepted and created a persisted Pending Physician application (ID21). Other listed invalid variants were rejected. No application code changed. |
| [CFE3-032](attempts/CFE3-032/attempt-001.json) | PASS | Staff signup colliding with an existing patient |  |
| [CFE3-033](attempts/CFE3-033/attempt-001.json) | PASS | Pending credentials give guidance without login |  |
| [CFE3-034](attempts/CFE3-034/attempt-001.json) | PASS | Wrong and nonexistent credentials remain generic |  |
| [CFE3-035](attempts/CFE3-035/attempt-001.json) | PASS | Patient login does not reveal staff review status |  |
| [CFE3-036](attempts/CFE3-036/attempt-001.json) | PASS | Approve one current application with reason |  |
| [CFE3-037](attempts/CFE3-037/attempt-001.json) | PASS | Approved user retains the registered password |  |
| [CFE3-038](attempts/CFE3-038/attempt-001.json) | PASS | Reject application with retained decision history |  |
| [CFE3-039](attempts/CFE3-039/attempt-001.json) | PASS | Review reason required |  |
| [CFE3-040](attempts/CFE3-040/attempt-001.json) | PASS | Nonadministrator cannot review application |  |
| [CFE3-041](attempts/CFE3-041/attempt-001.json) | PASS | Conflicting approval and rejection in two tabs |  |
| [CFE3-042](attempts/CFE3-042/attempt-001.json) | BLOCKED | Two reviewers cannot grant different roles from stale forms | Second genuine Administrator account is absent. Local setup provided administrator.demo only; public application grant options exclude Administrator. Two tabs of the same Administrator cannot satisfy two distinct reviewers. |
| [CFE3-043](attempts/CFE3-043/attempt-001.json) | PASS | Approval resubmission does not duplicate effective grant |  |
| [CFE3-044](attempts/CFE3-044/attempt-001.json) | BLOCKED | Self-review is refused on an existing incompatible fixture | No preprovisioned self-review application for the genuine Administrator exists. The initial staff queue was empty, and all later applications are tagged CUA registrations without Administrator eligibility. |
| [CFE3-045](attempts/CFE3-045/attempt-001.json) | BLOCKED | Approval refuses incompatible portal membership | No preprovisioned pending application with an incompatible existing patient/staff binding exists. Public duplicate registration was correctly rejected, so supported signup does not create that required state. |
| [CFE3-046](attempts/CFE3-046/attempt-001.json) | BLOCKED | Unrelated inactive account gets generic login failure | No preprovisioned unrelated inactive staff account without a pending application was supplied. The rejected031 fixture is not the unrelated preprovisioned fixture required by this case. |
| [CFE3-047](attempts/CFE3-047/attempt-001.json) | PASS | Application and decision audit persistence |  |
| [CFE3-048](attempts/CFE3-048/attempt-001.json) | BLOCKED | Privilege loss between review load and submission | No second authorized fixture Administrator or supported account-role revocation UI is exposed in the available application navigation. Cannot remove the sole reviewer's privilege through a legitimate prepared UI path. |
| [CFE3-049](attempts/CFE3-049/attempt-001.json) | PASS | Anonymous protected pages require authentication |  |
| [CFE3-050](attempts/CFE3-050/attempt-001.json) | PASS | Patient account cannot enter staff workspace |  |
| [CFE3-051](attempts/CFE3-051/attempt-001.json) | PASS | Staff-only account cannot enter Patient Portal |  |
| [CFE3-052](attempts/CFE3-052/attempt-001.json) | PASS | Foreign patient direct-record URL |  |
| [CFE3-053](attempts/CFE3-053/attempt-001.json) | BLOCKED | Physician cannot author another physician's encounter | Physician A's genuine draft editor and sign page were observed, but no usable second Physician credential is available. No impersonation, password guessing or substitute-role result was used. |
| [CFE3-054](attempts/CFE3-054/attempt-001.json) | PASS | Physician-only role cannot edit demographics |  |
| [CFE3-055](attempts/CFE3-055/attempt-001.json) | PASS | Nurse cannot author or sign physician SOAP |  |
| [CFE3-056](attempts/CFE3-056/attempt-001.json) | PASS | FrontDesk has limited clinical access |  |
| [CFE3-057](attempts/CFE3-057/attempt-001.json) | BLOCKED | Specialist assignment and unrelated-chart boundaries | Only one usable demo credential exists for each Lab Staff, Pharmacist and RadiologyStaff role. Approved secondary applications are visible in saved evidence, but second-account login credentials are unavailable; the same-role foreign-assignment branch was not attempted. |
| [CFE3-058](attempts/CFE3-058/attempt-001.json) | PASS | Billing role denied clinical and hospital detail |  |
| [CFE3-059](attempts/CFE3-059/attempt-001.json) | PASS | Administrative and operations roles do not inherit specialist authoring |  |
| [CFE3-060](attempts/CFE3-060/attempt-001.json) | PASS | Logout blocks cached navigation and later writes |  |
| [CFE3-061](attempts/CFE3-061/attempt-001.json) | PASS | Stale form cannot reuse a different user's session |  |
| [CFE3-062](attempts/CFE3-062/attempt-001.json) | PASS | Role-looking username grants no privilege |  |
| [CFE3-063](attempts/CFE3-063/attempt-001.json) | PASS | Create a complete fictional clinical patient |  |
| [CFE3-064](attempts/CFE3-064/attempt-001.json) | PASS | Required clinical identity fields |  |
| [CFE3-065](attempts/CFE3-065/attempt-001.json) | PASS | DOB boundary and age derivation |  |
| [CFE3-066](attempts/CFE3-066/attempt-001.json) | PASS | Keyboard Sex selection includes Unknown |  |
| [CFE3-067](attempts/CFE3-067/attempt-001.json) | PASS | Exact MRN uniqueness |  |
| [CFE3-068](attempts/CFE3-068/attempt-001.json) | PASS | Case-insensitive MRN collision |  |
| [CFE3-069](attempts/CFE3-069/attempt-001.json) | PASS | Potential identity duplicate requires explicit review |  |
| [CFE3-070](attempts/CFE3-070/attempt-001.json) | PASS | Distinct identity does not get needless duplicate confirmation |  |
| [CFE3-071](attempts/CFE3-071/attempt-001.json) | PASS | Directory identity search and filters |  |
| [CFE3-072](attempts/CFE3-072/attempt-001.json) | BLOCKED | No-results directory state | Mandatory empty unfiltered directory subcheck lacks a legitimately prepared separate empty scope. Current authorized instance contains50patients; deleting/resetting it is forbidden. |
| [CFE3-073](attempts/CFE3-073/attempt-001.json) | PASS | Authorized demographic edit persists with audit |  |
| [CFE3-074](attempts/CFE3-074/attempt-001.json) | PASS | Edit cannot take another patient's MRN |  |
| [CFE3-075](attempts/CFE3-075/attempt-001.json) | PASS | Synthetic confirmation and retained invalid values |  |
| [CFE3-076](attempts/CFE3-076/attempt-001.json) | FAIL | Persistent patient context through chart navigation | Patient name/MRN banner is not persistent in the visible viewport after clicking Encounters. |
| [CFE3-077](attempts/CFE3-077/attempt-001.json) | PASS | Book and review a valid appointment |  |
| [CFE3-078](attempts/CFE3-078/attempt-001.json) | PASS | Optional search is separate from required booking data |  |
| [CFE3-079](attempts/CFE3-079/attempt-001.json) | PASS | Required booking data validation |  |
| [CFE3-080](attempts/CFE3-080/attempt-001.json) | PASS | Invalid date and duration |  |
| [CFE3-081](attempts/CFE3-081/attempt-001.json) | PASS | Overlapping physician appointment rejected |  |
| [CFE3-082](attempts/CFE3-082/attempt-001.json) | PASS | Nonoverlapping interval boundary |  |
| [CFE3-083](attempts/CFE3-083/attempt-001.json) | PASS | Same time across different physicians |  |
| [CFE3-084](attempts/CFE3-084/attempt-001.json) | PASS | Review cancellation and correction |  |
| [CFE3-085](attempts/CFE3-085/attempt-001.json) | FAIL | Reschedule with preserved history | Appointment history shows rescheduled event,actor,time andScheduled→Scheduled, but omits prior appointment interval18:30-19:00. ExplicitAC02requires prior time retained in visible history. |
| [CFE3-086](attempts/CFE3-086/attempt-001.json) | PASS | Conflicting reschedule preserves original slot |  |
| [CFE3-087](attempts/CFE3-087/attempt-001.json) | PASS | Cancellation requires reason and retains record |  |
| [CFE3-088](attempts/CFE3-088/attempt-001.json) | PASS | Cancelled slot can be booked again |  |
| [CFE3-089](attempts/CFE3-089/attempt-001.json) | PASS | Check-in transitions only appointment to Arrived |  |
| [CFE3-090](attempts/CFE3-090/attempt-001.json) | PASS | Repeated check-in is not a duplicate arrival |  |
| [CFE3-091](attempts/CFE3-091/attempt-001.json) | PASS | Stale arrival after cancellation is rejected |  |
| [CFE3-092](attempts/CFE3-092/attempt-001.json) | PASS | Stale reschedule cannot overwrite later edit |  |
| [CFE3-093](attempts/CFE3-093/attempt-001.json) | PASS | Two tabs compete for one physician interval |  |
| [CFE3-094](attempts/CFE3-094/attempt-001.json) | PASS | Clinic-local date and agenda linkage |  |
| [CFE3-095](attempts/CFE3-095/attempt-001.json) | PASS | Start an encounter from an eligible arrived appointment |  |
| [CFE3-096](attempts/CFE3-096/attempt-001.json) | PASS | Unarrived appointment cannot start encounter |  |
| [CFE3-097](attempts/CFE3-097/attempt-001.json) | PASS | Duplicate encounter start is prevented |  |
| [CFE3-098](attempts/CFE3-098/attempt-001.json) | PASS | Chart sections and measurement provenance |  |
| [CFE3-099](attempts/CFE3-099/attempt-001.json) | PASS | Save and reopen a four-section SOAP draft |  |
| [CFE3-100](attempts/CFE3-100/attempt-001.json) | PASS | SOAP synthetic confirmation required |  |
| [CFE3-101](attempts/CFE3-101/attempt-001.json) | PASS | Draft edit preserves attribution and version history |  |
| [CFE3-102](attempts/CFE3-102/attempt-001.json) | PASS | Stale SOAP draft cannot overwrite a newer draft |  |
| [CFE3-103](attempts/CFE3-103/attempt-001.json) | PASS | Sign SOAP with explicit final review |  |
| [CFE3-104](attempts/CFE3-104/attempt-001.json) | PASS | Signed SOAP resists an old edit form |  |
| [CFE3-105](attempts/CFE3-105/attempt-001.json) | PASS | Repeated signature does not create a second signature |  |
| [CFE3-106](attempts/CFE3-106/attempt-001.json) | BLOCKED | Encounter completion enforces signed documentation | Before signing, full visible encounter UI exposed no completion control. The unsigned fixture remained In progress v1. No request was fabricated; actual unsigned completion rejection is unverified. |
| [CFE3-107](attempts/CFE3-107/attempt-001.json) | PASS | Completed encounter remains distinct from appointment history |  |
| [CFE3-108](attempts/CFE3-108/attempt-001.json) | PASS | Completed encounter denies new physician authoring |  |
| [CFE3-109](attempts/CFE3-109/attempt-001.json) | PASS | Four clinical history categories with provenance |  |
| [CFE3-110](attempts/CFE3-110/attempt-001.json) | PASS | Edit and review clinical history with audit |  |
| [CFE3-111](attempts/CFE3-111/attempt-001.json) | PASS | Problem active to inactive to resolved history |  |
| [CFE3-112](attempts/CFE3-112/attempt-001.json) | PASS | Problem date chronology validation |  |
| [CFE3-113](attempts/CFE3-113/attempt-001.json) | PASS | Primary and secondary encounter diagnoses |  |
| [CFE3-114](attempts/CFE3-114/attempt-001.json) | PASS | Second primary diagnosis rejected readably |  |
| [CFE3-115](attempts/CFE3-115/attempt-001.json) | PASS | Diagnosis link shows actual resolved problem state |  |
| [CFE3-116](attempts/CFE3-116/attempt-001.json) | PASS | Patient-specific problem selector prevents foreign linkage |  |
| [CFE3-117](attempts/CFE3-117/attempt-001.json) | PASS | Allergy assessment states stay distinct |  |
| [CFE3-118](attempts/CFE3-118/attempt-001.json) | PASS | Document an allergy with reaction and verification |  |
| [CFE3-119](attempts/CFE3-119/attempt-001.json) | PASS | Contradictory allergy assessment rejected once |  |
| [CFE3-120](attempts/CFE3-120/attempt-001.json) | PASS | Stale allergy edit cannot erase a review |  |
| [CFE3-121](attempts/CFE3-121/attempt-001.json) | PASS | Current medication history with reported provenance |  |
| [CFE3-122](attempts/CFE3-122/attempt-001.json) | PASS | Stopped and historical medication statements |  |
| [CFE3-123](attempts/CFE3-123/attempt-001.json) | PASS | Medication history review remains separate from ordering |  |
| [CFE3-124](attempts/CFE3-124/attempt-001.json) | PASS | History work does not rewrite already signed SOAP |  |
| [CFE3-125](attempts/CFE3-125/attempt-001.json) | PASS | Rooming assessment and provider readiness |  |
| [CFE3-126](attempts/CFE3-126/attempt-001.json) | PASS | Complete supported vital panel |  |
| [CFE3-127](attempts/CFE3-127/attempt-001.json) | PASS | Invalid vital values and units preserve input |  |
| [CFE3-128](attempts/CFE3-128/attempt-002.json) | PASS | Nursing observation chronology |  |
| [CFE3-129](attempts/CFE3-129/attempt-001.json) | BLOCKED | Ineligible appointment blocks nursing write | Opened real eligible Patient10 appointment11 vital4 correction form and entered unsaved HR75. Nurse appointment page offers no cancellation. Available browser inventory contains one connected Chrome profile. Could not perform state transition from another independent authorized session. Existing cancelled appointment6 shows read-only, but this is not counted as stale-submit verification. |
| [CFE3-130](attempts/CFE3-130/attempt-001.json) | PASS | Flowsheet correction retains original version |  |
| [CFE3-131](attempts/CFE3-131/attempt-001.json) | PASS | Latest assessment and vitals show separate sources |  |
| [CFE3-132](attempts/CFE3-132/attempt-001.json) | PASS | Stale nursing form cannot overwrite a new observation |  |
| [CFE3-133](attempts/CFE3-133/attempt-001.json) | PASS | Eligible simulated administration |  |
| [CFE3-134](attempts/CFE3-134/attempt-001.json) | FAIL | MAR patient verification is mandatory | C-19 requires recorded patient verification; MAR form only requires fictional-data consent and accepts administration without a patient-verification control. Do not conflate simulation consent with identity verification. |
| [CFE3-135](attempts/CFE3-135/attempt-001.json) | PASS | MAR refuses ineligible medication context |  |
| [CFE3-136](attempts/CFE3-136/attempt-001.json) | PASS | Omission and refusal are distinct outcomes |  |
| [CFE3-137](attempts/CFE3-137/attempt-001.json) | PASS | Append-only MAR correction or void |  |
| [CFE3-138](attempts/CFE3-138/attempt-001.json) | PASS | MAR quantity and time validation |  |
| [CFE3-139](attempts/CFE3-139/attempt-001.json) | PASS | Two-tab MAR submission does not administer twice |  |
| [CFE3-140](attempts/CFE3-140/attempt-001.json) | PASS | Nursing context stays bound to the selected patient |  |
| [CFE3-141](attempts/CFE3-141/attempt-001.json) | FAIL | Create and edit a lab draft using fictional catalog | Component types/units are absent from laboratory order review/confirmation. |
| [CFE3-142](attempts/CFE3-142/attempt-001.json) | PASS | Review and submit laboratory order |  |
| [CFE3-143](attempts/CFE3-143/attempt-001.json) | PASS | Repeated intentional panel order requires confirmation when specified |  |
| [CFE3-144](attempts/CFE3-144/attempt-001.json) | PASS | Stale laboratory catalog blocks draft submission |  |
| [CFE3-145](attempts/CFE3-145/attempt-001.json) | PASS | Lab order command replay is safe |  |
| [CFE3-146](attempts/CFE3-146/attempt-001.json) | PASS | Collect specimen with explicit patient verification |  |
| [CFE3-147](attempts/CFE3-147/attempt-001.json) | PASS | Specimen collection identity and chronology validation |  |
| [CFE3-148](attempts/CFE3-148/attempt-001.json) | PASS | Claim and receive assigned specimen |  |
| [CFE3-149](attempts/CFE3-149/attempt-001.json) | PASS | Reject specimen and recollect without losing prior attempt |  |
| [CFE3-150](attempts/CFE3-150/attempt-001.json) | BLOCKED | Specimen cancellation prevents invalid reuse | Opened genuine Nurse collection form for existing order4e435ed0 Submitted v2/Pending attempt1. Nurse detail has no cancellation action; owner Physician detail offers Cancel order. Required cross-role cancel then stale-submit was not executed with the single shared login profile. |
| [CFE3-151](attempts/CFE3-151/attempt-001.json) | BLOCKED | Typed result entry and structured preview | Numeric SYN-A15.82demo-U persists in received assigned order4e435ed0 report r1 after save/reopen. Other supported types remain unverified; numeric-only evidence is not full type coverage. |
| [CFE3-152](attempts/CFE3-152/attempt-001.json) | BLOCKED | Type and unit validation retains result input | Nonnumeric not-a-number and wrong unit demo-WRONG were each rejected using previously accepted performed09:49UTC and unchanged141r1 snapshot. Unsupported categorical value variant remains unverified because mixed/coded catalog setup returned only a generic definition error. |
| [CFE3-153](attempts/CFE3-153/attempt-001.json) | PASS | Saved report draft is not a published revision |  |
| [CFE3-154](attempts/CFE3-154/attempt-001.json) | PASS | Same assigned laboratory staff can explicitly finalize |  |
| [CFE3-155](attempts/CFE3-155/attempt-001.json) | PASS | Stale report draft cannot overwrite newer values |  |
| [CFE3-156](attempts/CFE3-156/attempt-001.json) | PASS | Corrected report creates a new published revision |  |
| [CFE3-157](attempts/CFE3-157/attempt-001.json) | PASS | Withdrawn report is visibly different from a negative result |  |
| [CFE3-158](attempts/CFE3-158/attempt-001.json) | PASS | Context-error quarantine restricts report presentation |  |
| [CFE3-159](attempts/CFE3-159/attempt-001.json) | PASS | Physician acknowledges exact current lab revision |  |
| [CFE3-160](attempts/CFE3-160/attempt-001.json) | PASS | Correction invalidates current-review satisfaction |  |
| [CFE3-161](attempts/CFE3-161/attempt-001.json) | BLOCKED | Inactive ordering physician requires explicit covering reassignment | Existing f94e6412 report r3 retains original physician.demo and revision1 acknowledgement01:40:45, assignment1 from01:22:53. Preservation through an inactive-author reassignment was not exercised. |
| [CFE3-162](attempts/CFE3-162/attempt-001.json) | BLOCKED | Competing claim or review ownership stays coherent | Verified order4e435ed0 remains unassigned in lab.demo queue before any claim. Approved second Lab Staff application exists, but no authenticated second actor or competing claim was made. |
| [CFE3-163](attempts/CFE3-163/attempt-001.json) | PASS | Compose medication draft with fictional guidance |  |
| [CFE3-164](attempts/CFE3-164/attempt-001.json) | FAIL | Medication draft required fields and quantity validation | Frozen AC04 requires optional instructions/fields not to be made mandatory. Fictional instructions is rendered required=true; otherwise valid draft with empty instructions is blocked by native validation. |
| [CFE3-165](attempts/CFE3-165/attempt-001.json) | PASS | Sign an eligible medication order |  |
| [CFE3-166](attempts/CFE3-166/attempt-001.json) | PASS | Missing signature confirmation blocks medication order |  |
| [CFE3-167](attempts/CFE3-167/attempt-001.json) | PASS | Catalog revision conflict during medication signing |  |
| [CFE3-168](attempts/CFE3-168/attempt-001.json) | PASS | Medication signature replay is safe |  |
| [CFE3-169](attempts/CFE3-169/attempt-001.json) | PASS | Cancel unclaimed signed order while retaining signature |  |
| [CFE3-170](attempts/CFE3-170/attempt-001.json) | PASS | Cancellation respects pre-processing boundary |  |
| [CFE3-171](attempts/CFE3-171/attempt-001.json) | PASS | Unclaimed pharmacy queue limits disclosure |  |
| [CFE3-172](attempts/CFE3-172/attempt-001.json) | BLOCKED | Pharmacist claim is exclusive | One assigned pharmacist after competing claim remains unverified: genuine unclaimed order025628d4 and claim form observed as pharmacist.demo, but no authorized second pharmacist session could be established. Claim was not submitted; same-actor replay is not substituted. |
| [CFE3-173](attempts/CFE3-173/attempt-001.json) | PASS | Clarification request and physician reply preserve signature |  |
| [CFE3-174](attempts/CFE3-174/attempt-001.json) | PASS | Pharmacy approval and rejection require reasons |  |
| [CFE3-175](attempts/CFE3-175/attempt-001.json) | PASS | Eligible simulated dispensing persists |  |
| [CFE3-176](attempts/CFE3-176/attempt-001.json) | BLOCKED | Rejected or cancelled order cannot be dispensed by URL | Rejected object exposes no dispense action; cancelled object never entered pharmacy assignment. Only approved a9f9df7e... exposes an actual dispense URL. Direct-route denial for both required states cannot be evidenced without guessing. |
| [CFE3-177](attempts/CFE3-177/attempt-001.json) | PASS | Dispense replay does not duplicate quantity |  |
| [CFE3-178](attempts/CFE3-178/attempt-001.json) | PASS | Invalid dispense quantity does not advance order |  |
| [CFE3-179](attempts/CFE3-179/attempt-001.json) | PASS | Own appointments and accessible visit information |  |
| [CFE3-180](attempts/CFE3-180/attempt-001.json) | PASS | Unreleased laboratory result denied by patient URL |  |
| [CFE3-181](attempts/CFE3-181/attempt-001.json) | PASS | Explicitly released eligible lab revision visible |  |
| [CFE3-182](attempts/CFE3-182/attempt-001.json) | PASS | Foreign released lab result still denied |  |
| [CFE3-183](attempts/CFE3-183/attempt-001.json) | PASS | Patient message and authorized physician reply |  |
| [CFE3-184](attempts/CFE3-184/attempt-001.json) | PASS | Message unread and read indicators |  |
| [CFE3-185](attempts/CFE3-185/attempt-001.json) | PASS | Foreign conversation access and reply denied |  |
| [CFE3-186](attempts/CFE3-186/attempt-001.json) | PASS | Stale message operation preserves thread history |  |
| [CFE3-187](attempts/CFE3-187/attempt-001.json) | PASS | New appointment request remains unconfirmed |  |
| [CFE3-188](attempts/CFE3-188/attempt-001.json) | PASS | Staff approval books request with audit linkage |  |
| [CFE3-189](attempts/CFE3-189/attempt-001.json) | PASS | Conflicting request approval does not create booking |  |
| [CFE3-190](attempts/CFE3-190/attempt-001.json) | FAIL | Reschedule request does not move appointment until approval | CFE3-190-AC02: appointment history omits prior start/end time and request linkage. |
| [CFE3-191](attempts/CFE3-191/attempt-001.json) | PASS | Cancellation request waits for authorized review |  |
| [CFE3-192](attempts/CFE3-192/attempt-001.json) | PASS | Competing request reviews do not book twice |  |
| [CFE3-193](attempts/CFE3-193/attempt-001.json) | PASS | Fictional coverage revisions and status |  |
| [CFE3-194](attempts/CFE3-194/attempt-001.json) | PASS | Coverage chronology validation |  |
| [CFE3-195](attempts/CFE3-195/attempt-001.json) | PASS | Revisioned charge catalog and itemized encounter charges |  |
| [CFE3-196](attempts/CFE3-196/attempt-001.json) | PASS | Statement finalization captures line snapshots |  |
| [CFE3-197](attempts/CFE3-197/attempt-001.json) | PASS | Catalog update cannot alter a finalized statement |  |
| [CFE3-198](attempts/CFE3-198/attempt-001.json) | PASS | Statement release controls own-patient visibility |  |
| [CFE3-199](attempts/CFE3-199/attempt-001.json) | PASS | Foreign statement and ledger URL isolation |  |
| [CFE3-200](attempts/CFE3-200/attempt-001.json) | PASS | Simulated claim submission with history |  |
| [CFE3-201](attempts/CFE3-201/attempt-001.json) | PASS | Claim denial and appeal retain reasons |  |
| [CFE3-202](attempts/CFE3-202/attempt-001.json) | PASS | Full and partial simulated claim responses |  |
| [CFE3-203](attempts/CFE3-203/attempt-001.json) | PASS | Simulated patient and payer payments |  |
| [CFE3-204](attempts/CFE3-204/attempt-001.json) | PASS | Synthetic ledger reference syntax enforced |  |
| [CFE3-205](attempts/CFE3-205/attempt-001.json) | PASS | Payment reference uniqueness spans statements |  |
| [CFE3-206](attempts/CFE3-206/attempt-001.json) | PASS | Payment amount and remaining balance validation |  |
| [CFE3-207](attempts/CFE3-207/attempt-001.json) | PASS | Exact decimal arithmetic and full-balance settlement |  |
| [CFE3-208](attempts/CFE3-208/attempt-001.json) | FAIL | Append-only reversal uses a new unique reference | Reversal history omits the original-payment relationship (and submitted reason), although its own reference/actor/time and correct amount persist. |
| [CFE3-209](attempts/CFE3-209/attempt-001.json) | PASS | Duplicate reversal cannot over-credit |  |
| [CFE3-210](attempts/CFE3-210/attempt-001.json) | PASS | Competing payments cannot exceed remaining balance |  |
| [CFE3-211](attempts/CFE3-211/attempt-001.json) | PASS | Create and sign fictional imaging order |  |
| [CFE3-212](attempts/CFE3-212/attempt-001.json) | PASS | Stale imaging catalog edit gives specific recovery guidance |  |
| [CFE3-213](attempts/CFE3-213/attempt-001.json) | PASS | Identical imaging catalog command replay is safe |  |
| [CFE3-214](attempts/CFE3-214/attempt-001.json) | PASS | Radiology assignment and examination scheduling |  |
| [CFE3-215](attempts/CFE3-215/attempt-001.json) | BLOCKED | Conflicting radiology assignment cannot steal ownership | Radiology workspace shows no signed orders waiting assignment and completed own examinations1–3. A second distinct authorized radiology actor cannot be established. Competing assignment, loser authorship denial and stale conflict were not attempted; no same-actor substitute or existing-assignment mutation. |
| [CFE3-216](attempts/CFE3-216/attempt-001.json) | PASS | Examination can start before scheduled time in simulation |  |
| [CFE3-217](attempts/CFE3-217/attempt-001.json) | PASS | Preliminary report remains distinct from final report |  |
| [CFE3-218](attempts/CFE3-218/attempt-001.json) | PASS | Finalize assigned imaging report |  |
| [CFE3-219](attempts/CFE3-219/attempt-001.json) | PASS | Acknowledge current imaging revision |  |
| [CFE3-220](attempts/CFE3-220/attempt-001.json) | PASS | Imaging correction creates history and renewed review |  |
| [CFE3-221](attempts/CFE3-221/attempt-001.json) | PASS | Context-error imaging withdrawal restricts presentation |  |
| [CFE3-222](attempts/CFE3-222/attempt-001.json) | PASS | Stale report save after finalization is denied |  |
| [CFE3-223](attempts/CFE3-223/attempt-001.json) | PASS | Imaging schedule and workflow validation |  |
| [CFE3-224](attempts/CFE3-224/attempt-001.json) | PASS | Repeated imaging finalization is safe |  |
| [CFE3-225](attempts/CFE3-225/attempt-001.json) | PASS | Facility hierarchy and available-bed context |  |
| [CFE3-226](attempts/CFE3-226/attempt-001.json) | FAIL | Admission request with attending assignment | Pending admission request cannot save or display the intended attending separately from admitting and allocating a bed, contrary to AC01. |
| [CFE3-227](attempts/CFE3-227/attempt-001.json) | PASS | Allocate available bed and activate stay |  |
| [CFE3-228](attempts/CFE3-228/attempt-001.json) | PASS | Competing admissions cannot occupy one bed |  |
| [CFE3-229](attempts/CFE3-229/attempt-001.json) | PASS | Repeated admission command cannot create another stay |  |
| [CFE3-230](attempts/CFE3-230/attempt-001.json) | PASS | Transfer to a free bed preserves movement history |  |
| [CFE3-231](attempts/CFE3-231/attempt-001.json) | PASS | Transfer to occupied bed leaves origin intact |  |
| [CFE3-232](attempts/CFE3-232/attempt-001.json) | PASS | Stale transfer cannot overwrite newer location |  |
| [CFE3-233](attempts/CFE3-233/attempt-001.json) | PASS | Discharge planning and summary persist before discharge |  |
| [CFE3-234](attempts/CFE3-234/attempt-001.json) | PASS | Discharge releases bed with retained stay history |  |
| [CFE3-235](attempts/CFE3-235/attempt-001.json) | PASS | Repeated discharge or post-discharge transfer is safe |  |
| [CFE3-236](attempts/CFE3-236/attempt-001.json) | PASS | Register ED visit into waiting workflow |  |
| [CFE3-237](attempts/CFE3-237/attempt-001.json) | PASS | Fictional triage records valid observations |  |
| [CFE3-238](attempts/CFE3-238/attempt-001.json) | PASS | Invalid triage data leaves ED state unchanged |  |
| [CFE3-239](attempts/CFE3-239/attempt-001.json) | PASS | Room eligible ED visit and start provider review |  |
| [CFE3-240](attempts/CFE3-240/attempt-001.json) | PASS | Competing ED room allocations are rejected safely |  |
| [CFE3-241](attempts/CFE3-241/attempt-001.json) | BLOCKED | ED observation and invalid transition handling | Separate Visit 2 Roomed v3 exposed only Begin provider review, so an out-of-order observation/disposition could not be selected through its actual controls. A missing-confirmation attempt was stopped by browser validation and is not counted as an invalid-transition test. No DOM/request manipulation was used. |
| [CFE3-242](attempts/CFE3-242/attempt-001.json) | PASS | ED discharge releases room |  |
| [CFE3-243](attempts/CFE3-243/attempt-001.json) | PASS | ED admission coordinates inpatient and ED occupancy |  |
| [CFE3-244](attempts/CFE3-244/attempt-001.json) | BLOCKED | ED admission loses bed race without partial disposition | No partial stay or false ED admission was visible in the performed sequential two-form check: list contained Stay 5 Demo05 and prior 1-4, not Demo09. However the frozen step specifies a second authorized session; both actual tabs shared hospital.demo authentication, so independent-session variant was not established. This partial check is not promoted to complete PASS. |
| [CFE3-245](attempts/CFE3-245/attempt-001.json) | PASS | Lab and pharmacy continue after encounter completion |  |
| [CFE3-246](attempts/CFE3-246/attempt-001.json) | PASS | MAR correction preserves signed SOAP |  |
| [CFE3-247](attempts/CFE3-247/attempt-001.json) | PASS | Inpatient movement does not replace clinical encounter |  |
| [CFE3-248](attempts/CFE3-248/attempt-001.json) | PASS | Lab correction leaves order and specimen provenance intact |  |
| [CFE3-249](attempts/CFE3-249/attempt-001.json) | PASS | Correction does not silently release a new laboratory revision |  |
| [CFE3-250](attempts/CFE3-250/attempt-001.json) | PASS | Medication-to-MAR handoff retains identity and quantity context |  |
| [CFE3-251](attempts/CFE3-251/attempt-001.json) | PASS | Approved request arrives in correct clinical workspace |  |
| [CFE3-252](attempts/CFE3-252/attempt-001.json) | PASS | Released financial view follows payment reversal history |  |
| [CFE3-253](attempts/CFE3-253/attempt-001.json) | PASS | Imaging correction does not alter signed clinical documentation |  |
| [CFE3-254](attempts/CFE3-254/attempt-001.json) | PASS | Committed records survive logout and a fresh browser session |  |
| [CFE3-255](attempts/CFE3-255/attempt-001.json) | PASS | Failed multi-step command leaves no visible success artifact |  |
| [CFE3-256](attempts/CFE3-256/attempt-001.json) | FAIL | Audit attribution across role handoffs | Billing reversal audit omits entered reason and original-payment relationship; other complete historical payload fields remain UNVERIFIED. |
| [CFE3-257](attempts/CFE3-257/attempt-001.json) | PASS | Cross-module timestamp display uses one configured timezone |  |
| [CFE3-258](attempts/CFE3-258/attempt-001.json) | PASS | Harmless markup-like text displays literally |  |
| [CFE3-259](attempts/CFE3-259/attempt-001.json) | BLOCKED | Bounded login and signup attempts show safe rate-limit feedback | Documented endpoint thresholds and owner-approved total attempt cap absent from supplied run context. Normal staff login/signup guidance provides credential rules but no throttle threshold or recovery interval. No threshold-finding login/signup attempts made. |
| [CFE3-260](attempts/CFE3-260/attempt-001.json) | PASS | Resume after uncertain submission without duplicate writes |  |
| [CFE3-261](attempts/CFE3-261/attempt-001.json) | PASS | Duplicate pending staff application preserves the original enrollment |  |
| [CFE3-262](attempts/CFE3-262/attempt-001.json) | PASS | Patient login rejects wrong and unknown credentials before valid login |  |
| [CFE3-263](attempts/CFE3-263/attempt-001.json) | PASS | Optional demographic email does not control authentication or ownership |  |
| [CFE3-264](attempts/CFE3-264/attempt-001.json) | PASS | Demographic edit invokes duplicate review only when identity now matches |  |
| [CFE3-265](attempts/CFE3-265/attempt-001.json) | PASS | Edit an in-progress diagnosis without changing its patient or encounter |  |
| [CFE3-266](attempts/CFE3-266/attempt-001.json) | BLOCKED | Diagnosis authoring denies another physician and nonphysician roles | Owner physician.demo exposes actual create/edit forms for encounter5. Nurse receives 403 Forbidden at both observed create/edit URLs; FrontDesk receives Permission required at both, with no action form. Required other-physician variant remains UNVERIFIED because the approved secondary physician credentials are not available; no guessed password/reset was attempted. |
| [CFE3-267](attempts/CFE3-267/attempt-001.json) | BLOCKED | Other-physician clinical order authoring is denied across order domains | Owner physician.demo can open three distinct encounter6 authoring forms: laboratory catalog SYN-C174A-141 r1, medication SYN-C174A-163 r2 and imaging SYN-C174A-211 r4. No forms were submitted and no sign/submit fixture was manufactured while the required Physician B login is unavailable. All three B-denial variants remain UNVERIFIED. |
| [CFE3-268](attempts/CFE3-268/attempt-001.json) | PASS | Interleaved encounters of one patient keep orders and diagnoses correctly linked |  |
| [CFE3-269](attempts/CFE3-269/attempt-001.json) | BLOCKED | Competing specimen collection creates only one active attempt | Ordinary stale collection was safely rejected without accession replacement or a second attempt. Required distinct-accession variant remains unverified because both genuine forms have only identity checks and timestamp, no editable accession. No hidden-field/DOM/API manipulation substituted; normal recollection is not misreported as duplicate-command evidence. |
| [CFE3-270](attempts/CFE3-270/attempt-001.json) | PASS | Rejected specimen cannot continue through a stale result-processing form |  |
| [CFE3-271](attempts/CFE3-271/attempt-001.json) | PASS | Clinical catalog revisions preserve previously submitted order snapshots |  |
| [CFE3-272](attempts/CFE3-272/attempt-001.json) | PASS | Lab draft form cannot overwrite a published report |  |
| [CFE3-273](attempts/CFE3-273/attempt-001.json) | BLOCKED | Stale acknowledgement cannot satisfy review of a corrected report | Independent simultaneously authenticated role sessions are needed to distinguish the exact application revision guard from CSRF rejection. No token manipulation, backend requests or repeat publication was used. |
| [CFE3-274](attempts/CFE3-274/attempt-001.json) | PASS | Clinical order draft edits invalidate stale submit or sign reviews |  |
| [CFE3-275](attempts/CFE3-275/attempt-001.json) | PASS | Signed medication resists an old editable draft form |  |
| [CFE3-276](attempts/CFE3-276/attempt-001.json) | PASS | Unverified or clarification-pending medication cannot be dispensed |  |
| [CFE3-277](attempts/CFE3-277/attempt-001.json) | BLOCKED | Patient medication view shows only accessible own information | List-level isolation observed: Patient1 does not see Patient2 CFE3-277 history, and Patient2 does not see Patient1 six orders. Both accounts use /portal/medications/ with no medication detail links or patient-specific detail route exposed. Required direct foreign patient-detail check remains UNVERIFIED; no guessed URL/generic 404 substituted as authorization proof. |
| [CFE3-278](attempts/CFE3-278/attempt-001.json) | PASS | Message recipient and staff-thread access follow the documented scope |  |
| [CFE3-279](attempts/CFE3-279/attempt-001.json) | PASS | Appointment requests cannot target another patient records |  |
| [CFE3-280](attempts/CFE3-280/attempt-001.json) | PASS | Invalid charges do not corrupt a draft statement |  |
| [CFE3-281](attempts/CFE3-281/attempt-001.json) | PASS | Finalized statement rejects a stale draft line edit |  |
| [CFE3-282](attempts/CFE3-282/attempt-001.json) | BLOCKED | Claim transitions and replay preserve one coherent claim history | Frozen AC02 requires an observed ineligible transition submission on a separate fixture; the inspected terminal-state fixture renders no such action. Absence of controls is not reported as server transition proof. |
| [CFE3-283](attempts/CFE3-283/attempt-001.json) | PASS | Interleaved patient stays keep transfers and discharge planning correctly bound |  |
| [CFE3-284](attempts/CFE3-284/attempt-001.json) | PASS | Stale ED clinical workflow cannot reopen a discharged visit |  |
| [CFE3-285](attempts/CFE3-285/attempt-001.json) | BLOCKED | Old discharge commands cannot release a newly occupied bed or ED room | Legitimate ED registration, triage/rooming, and discharge require separate roles in the single connected session. Login rotates CSRF. Old form denied before exact resource-discharge handler. No token editing/custom request used. |
| [CFE3-286](attempts/CFE3-286/attempt-001.json) | PASS | Singular and plural units and availability wording match visible state |  |
| [CFE3-287](attempts/CFE3-287/attempt-001.json) | PASS | Signup URL identity hints cannot bind an existing patient chart |  |
| [CFE3-288](attempts/CFE3-288/attempt-001.json) | BLOCKED | Valid lowercase signup collides with an existing mixed-case username | Two legitimately preprovisioned mixed-case legacy accounts with verified credentials/bindings were not supplied in the current accepted instance. Fixture ledger has no such entries; known startup aliases and observed application usernames are lowercase. Public signup permits lowercase only. This is not proof that no legacy account exists in the database. No authorized UI path to establish the required legacy states was found; resetting/seeding the accepted database is forbidden. |
