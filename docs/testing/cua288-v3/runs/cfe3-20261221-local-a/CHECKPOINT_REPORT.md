# CUA checkpoint — 104 closed

91 PASS, 6 FAIL, 7 BLOCKED, 2 IN_PROGRESS, 182 NOT_RUN = 288. Partial evaluation. 446 screenshots, including 27 new images in this ten-case checkpoint. Previous verified checkpoint: a7510464bf1d30f568e8dbe242fbd21069e06cc4.

New cases CFE3-148,153,154,155,156,159,173,175,177,178 all PASS. Evidence is persisted per case and committed every 10 newly closed cases.

- 173: pharmacist request22:32:44 and physician reply22:33:19 retained with actors and both review transitions. Signed medicationv2/time unchanged.
- 178: -1 and0 rejected by visible required quantity min1; no max attribute. Read-only visible-control validity was saved alongside screenshots; no undocumented upper bound claimed.
- 175/177: approval22:34:16, one6-unit simulated dispense22:35:30, reviewv5. Genuine obsolete dispensing form rejected; quantity/time/history unchanged. All actions local and explicitly simulated.
- 148: lab.demo claimed22:37:00 and received existing accession22:37:19; assigned queue persisted; no publication implied by receipt.
- 153/155: saved numeric12.34demo-U on unpublishedr1; obsolete99.99 form rejected. One winning save; no publication or acknowledgement until explicit later actions.
- 154: same assignedlab.demo previewed and finalizedr1 at22:39:45; entry identity/time and publication identity/time retained; no independent verifier requirement invented.
- 159: physician.demo acknowledged exactr1/assignment1 at22:40:41, separately from lab publication.
- 156: correctionr2 published22:41:55 with12.56demo-U and reason. Historicalr1 remains12.34 with original times. Oldr1 acknowledgement remains; r2 now requires renewed review.

Resume CFE3-160 by reconciling existingr2 and then acknowledging that exact current revision. Do not recreate, republish, recollect or repeat dispensing. Medicationcbff02d0 remains Signedv2; pharmacyreviewv5 Approved with one6-unit event. SOAP1 remains Signedv4, encounter1 Completedv2, appointment5 Arrivedv2. No uncertain application write.

The original frozen288 definitions are unchanged. Numeric result preparation does not establish all-type coverage for151/152. Two-pharmacist claim172, two-order decision174 and MAR250 remain untested. Existing six FAIL and seven BLOCKED records are preserved; none were relabeled. CFE3-008/009 remain IN_PROGRESS. All journeys remain subject to their remaining checks; no full-suite pass is claimed.

Same isolated instance cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. CUA only for application actions. No code/database changes, application API or SQL. No credentials or database archived.

New screenshot images were decoded and inspected. Every result criterion evidence path resolves against the verified previous GitHub tree or a real local artifact. Existing historical blobs are preserved through the base tree. Frozen package validation passed; full local result validation cannot read historical screenshots not materialized in the scratch workspace. No substitute evidence was generated.
