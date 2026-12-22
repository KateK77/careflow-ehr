# Coverage after the clause-level audit

requirement_audit.csv/json records each of the 100 source IDs, the manually reviewed facets, original and revised mappings, and remaining limits. coverage_matrix.csv gives the compact current mapping. AUDIT_REPORT.md explains actual gaps rather than treating an ID reference as proof of coverage.

## Mandatory connected browser journeys

JOURNEY_PLAN.json is normative for UI continuity. Reuse existing case attempts and actual shared records; a journey is not an additional scored test. Preserve separate terminal branches explicitly.

| Journey | Main case chain | Additional branches/checks |
| --- | --- | --- |
| A-01 | CFE3-063, CFE3-073, CFE3-254, CFE3-256 | None |
| A-02 | CFE3-077, CFE3-081, CFE3-085, CFE3-087, CFE3-088, CFE3-089 | CFE3-084 |
| A-03 | CFE3-125, CFE3-126, CFE3-095, CFE3-109, CFE3-113, CFE3-099, CFE3-103, CFE3-106, CFE3-107 | CFE3-131, CFE3-114, CFE3-115 |
| A-04 | CFE3-141, CFE3-142, CFE3-146, CFE3-148, CFE3-151, CFE3-154, CFE3-159, CFE3-156, CFE3-160 | CFE3-149, CFE3-157, CFE3-158, CFE3-248, CFE3-273 |
| A-05 | CFE3-163, CFE3-165, CFE3-171, CFE3-172, CFE3-173, CFE3-174, CFE3-175 | CFE3-250 |
| A-06 | CFE3-165, CFE3-169, CFE3-176 | CFE3-174 |
| A-07 | CFE3-142, CFE3-165, CFE3-103, CFE3-107, CFE3-245 | None |
| A-08 | CFE3-133, CFE3-137, CFE3-246 | CFE3-136 |
| A-09 | CFE3-179, CFE3-180, CFE3-181, CFE3-183, CFE3-187, CFE3-188 | CFE3-052, CFE3-182, CFE3-185, CFE3-190, CFE3-191, CFE3-249, CFE3-251, CFE3-277, CFE3-279 |
| A-10 | CFE3-193, CFE3-195, CFE3-196, CFE3-200, CFE3-201, CFE3-202, CFE3-203, CFE3-208, CFE3-198, CFE3-252 | CFE3-199, CFE3-207 |
| A-11 | CFE3-211, CFE3-214, CFE3-216, CFE3-217, CFE3-218, CFE3-219, CFE3-220 | CFE3-221, CFE3-253, CFE3-273 |
| A-12 | CFE3-226, CFE3-227, CFE3-230, CFE3-233, CFE3-234 | CFE3-236, CFE3-237, CFE3-239, CFE3-241, CFE3-242, CFE3-243, CFE3-247, CFE3-283, CFE3-284, CFE3-285 |
| A-13 | CFE3-053, CFE3-061, CFE3-081, CFE3-092, CFE3-090, CFE3-255, CFE3-260 | CFE3-267, CFE3-268, CFE3-269, CFE3-274 |
| A-14 | CFE3-124, CFE3-245, CFE3-246, CFE3-247, CFE3-248, CFE3-253, CFE3-254, CFE3-260 | None |

## Limits

Mixed source requirements retain non-CUA clauses. They are explicitly outside execution scope. No backend verification, database hashing, migration or deployment audit is authorized by this package. Source A-14/V3-A09 cannot be certified in full by browser-only work. Every actual result starts NOT_RUN.
