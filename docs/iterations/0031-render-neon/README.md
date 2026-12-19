# Iteration 0031 — Render Free and Neon demo hosting

Issue: [#68](https://github.com/KateK77/careflow-ehr/issues/68). Branch: `hosting/render-neon`, based on main `f3cbb59c353a7521e8126c9fe3e55ba004ff0738`.

[Approved prompt](prompt.md) and [English translation](prompt.en.md). This hosting increment implements the architecture requirement for separate hosted settings and a PostgreSQL database. All historical requirements, evaluation records and evidence remain intact. The old PythonAnywhere deployment is unchanged.

Added `careflow/settings_hosted.py`, `requirements-hosted.txt`, `scripts/start_hosted.py`, hosting instructions and verification results. Local settings remain unchanged. Render runs one free web process; external Neon stores data. Existing role policies, CSRF and audit paths remain active. Original synthetic initialization runs in a narrowly scoped startup-only development-settings override; requests always use DEBUG=False. It preserves existing records and passwords.

[Verification](../../../HOSTING-VERIFICATION.md): deployment checks, static collection, migration consistency and repeated startup initialization passed locally. Online verification follows deployment. This is a fresh synthetic demo, not an import of previous PythonAnywhere data. No paid resource or external AI service is enabled. PR review and merge remain pending human acceptance; the user has authorized deployment of the branch.
