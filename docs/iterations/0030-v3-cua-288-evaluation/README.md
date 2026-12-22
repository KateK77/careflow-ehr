# Iteration 0030 — V3 independent 288-case CUA evaluation archive

Issue: [#70](https://github.com/KateK77/careflow-ehr/issues/70). Branch: `evaluation/careflow-v3-independent-cua-288`. Source/base: `f7e171e0f25606b3635aae36fde1102493d68789` (`feature/v3-account-registration`, PR #61 provenance). PR and commit are recorded in the repository history.

## Approved prompt and user feedback

The [frozen execution prompt](../../testing/cua288-v3/frozen-suite/CODEX_EXECUTION_PROMPT.md) is preserved verbatim. English translation of the latest user direction (2026-12-21): upload the existing results and screenshots to the previous GitHub repository first, then continue the frozen CUA tests; reconcile CFE3-060 without duplicate submissions. Original: “我说上传到之前的github里面”; “把已经有的先上传，再继续测试”.

## Development report

Added the unchanged frozen suite and current run under docs/testing/cua288-v3, following the existing docs/testing layout. Preserved historical attempts, screenshots and checkpoint reports. Updated archival authorization and continuation ledgers. No application code changes, reset/reseed, merge or deployment. The run remains partial; CFE3-102 has no submitted write.

## Verification and acceptance

Package/result validator: PASS, exactly 288 cases and unchanged frozen hash. Evidence manifest checks confirm referenced screenshots exist, 367 JPEG images, and matching SHA-256 checksums. Current counts: 69 PASS, 5 FAIL, 6 BLOCKED, 3 IN_PROGRESS, 205 NOT_RUN. Report handling checks are not application tests. Technical application tests were not run. Review and final acceptance remain pending; do not merge automatically.
