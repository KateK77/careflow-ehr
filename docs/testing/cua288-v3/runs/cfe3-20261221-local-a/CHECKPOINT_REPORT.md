# CUA checkpoint — 114 closed

100 PASS, 7 FAIL, 7 BLOCKED, 2 IN_PROGRESS, 172 NOT_RUN = 288. Partial evaluation. 481 screenshots, including 35 new images in this ten-case checkpoint. Previous verified checkpoint: 0cd6e17999435731eff9c997384f8ab3181535d2.

New cases: CFE3-132,133,137,138,139,160,168,169,250 PASS; CFE3-134 FAIL. Each case has durable observations, criterion evidence references and immutable attempt records. Evidence is committed every 10 newly closed cases, as requested.

- 160: physician acknowledged corrected laboratory r2 at22:45:45; original r1 review22:40:41 remains. No repeat publication.
- 168: two genuine signing forms; one signature22:51:21 and one pharmacy queue item. Stale second form rejected. The below-fold error is preserved as visible-DOM text; its top-of-page screenshot is not presented as an error image.
- 133/250: new eligible patient1 encounter2 supports one6-unit simulated dispense22:53:29 and MAR event22:54:58 recorded by nurse.demo22:55:19. Patient/order/units and signature/clarification history remain consistent.
- 134 FAIL: MAR has only a required fictional-data consent checkbox, not a patient-verification control. Checking simulation consent alone allows administration. The tester manually checked displayed patient identity; this does not satisfy mandatory application identity confirmation. Native unchecked-checkbox validation was observed, but must not be conflated with patient verification.
- 138: zero quantity rejected by min1; event time preceding dispense rejected with readable chronology feedback. Reopened task had no events before the later intentional valid action.
- 139: genuine obsolete MAR form rejected; only one effective administration remained.
- 137: task/form inventory exposed one append-only correction action and no separate Void/Delete command. The form offers Administered/Held/Refused/Omitted outcome values. The correction action was exercised with a documentation-only change retaining Administered. Currentv2 at22:56:58 and originalv1 at22:55:19 remain visible. Exception outcome branches are not claimed as covered by this result;136 remains untested.
- 132: dedicated assessment2 was created22:57:39 and updated once22:58:06. StaleeditB rejected; winningeditA/v2 retained.
- 169: independent signed order e9a57e3a cancelled22:59:42; original signature22:59:14 and reason retained. Before/after pharmacy queue confirms removal without claiming or dispensing.

## State and safe resumption

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. Original patient31 encounter1 remains Completedv2, SOAP1 Signedv4 and medicationcbff02d0 Signedv2 with one6-unit dispense. No reset, reseed, code/database edits, application API or SQL.

The original completed encounter had no task in the current nurse MAR queue. A separate eligible in-progress encounter was prepared through UI; task2 appeared normally. This observation is not labeled an application failure. Patient1 appointment1 is Arrivedv2 (check-in22:49:50), encounter2 In progressv1 (started22:50:31). Orderae3449ff is Signedv2, pharmacyreviewv5 Approved, one dispense, MARtask2 correctedv2. Assessment2v2 contains winningeditA. Order e9a57e3a is Cancelledv3 and must not be recreated or dispensed. No uncertain write remains.

Next CFE3-167 requires its own draft and catalog revision fixture. Cases170/172/174/176 need their separate lifecycle/actor fixtures. Preserve all existing objects before continuing. CFE3-008/009 remain IN_PROGRESS; earlier failures/blockers are unchanged. No full-suite or full-journey PASS is claimed.

## Evidence integrity

All new screenshots were decoded and visually inspected. One transient lagged image during quantity validation was discarded and the actual zero-quantity error recaptured. Every criterion evidence path resolves to a real local artifact or a verified historical GitHub blob. Frozen288 definitions remain byte-identical. Existing historical blobs are preserved with the Git base tree. Full local result validation is limited by historical images not materialized in this scratch workspace; no placeholder images were generated. Credentials, databases and setup archives are excluded.
