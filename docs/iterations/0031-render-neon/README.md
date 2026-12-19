# Iteration 0031 — Render Free and Neon demo hosting

Issue: [#68](https://github.com/KateK77/careflow-ehr/issues/68). Branch: `hosting/render-neon`, based on main `f3cbb59c353a7521e8126c9fe3e55ba004ff0738`.

[Approved prompt](prompt.md) and [English translation](prompt.en.md). This hosting increment implements the architecture requirement for separate hosted settings and a PostgreSQL database. All historical requirements, evaluation records and evidence remain intact. The old PythonAnywhere deployment is unchanged.

Added `careflow/settings_hosted.py`, `requirements-hosted.txt`, `scripts/start_hosted.py`, hosting instructions and verification results. Local settings remain unchanged. Render runs one free web process; external Neon stores data. Existing role policies, CSRF and audit paths remain active. Original synthetic initialization runs in a narrowly scoped startup-only development-settings override; requests always use DEBUG=False. It preserves existing records and passwords.

[Verification](../../../HOSTING-VERIFICATION.md): deployment checks, static collection, migration consistency and repeated startup initialization passed locally. Online verification follows deployment. This is a fresh synthetic demo, not an import of previous PythonAnywhere data. No paid resource or external AI service is enabled. PR review and merge remain pending human acceptance; the user has authorized deployment of the branch.

## Public demo entry refinement — December 18, 2026

The user requested a visible quick-entry option on every hosted website so visitors can choose a demonstration role without copying credentials. This refinement belongs to the already-authorized hosted branch deployment under issue #68; it does not merge the branch or change the local product baseline. Hosted-only landing/login templates provide CSRF-protected forms posting the existing synthetic credentials to Django's normal login view. A hosted-only context processor restricts published shortcuts to the existing seeded identities and role groups. Role policies, ordinary authentication, historical evaluations and source artifacts are unchanged. Verification covers template rendering, identity filtering and the normal login path; online smoke checks follow deployment. PR review remains pending human acceptance before merge.

Local verification: `python manage.py test careflow.core.test_public_demo --noinput` passed (1 test), including anonymous rendering, non-demo identity exclusion, CSRF rejection and successful ordinary login. No model migration was introduced.

## Quick-entry visibility correction — December 18, 2026

User feedback: the staff sign-in screenshot showed no clickable accounts. Inspection found that the role selector was below the complete login layout, while username autofocus could bring the manual form into view. The context processor also hid shortcuts for an already authenticated visitor returning to the login page.

Moved a compact two-column account selector into the sign-in card above an expandable manual form. Existing synthetic roles remain visible when returning with an authenticated session; normal CSRF-protected credential validation remains required. Labels show the role and account username. Added scoped stylesheet `core/public-demo.css`, updated the hosted login/role templates and context processor, and extended the existing regression check to cover authenticated return visits and non-demo exclusion. `python manage.py test careflow.core.test_public_demo --noinput` passed (1 test). No models, historical evidence or local templates changed. Browser verification follows deployment. Human merge acceptance remains pending under issue #68.

Online verification: Render deploy `dep-dcj1ks0n74is73abn7a0` is live at commit `a6fbc4204990334303b50b8c2c75cd3b1a413583`. A browser screenshot confirmed all four role buttons visible above the collapsed manual form. Clicking Nurse authenticated as Synthetic Nurse. Returning to `/login/` retained all four choices; clicking Physician switched to Synthetic Physician. Signed out afterward and left the corrected login page open for user review. [PR #69](https://github.com/KateK77/careflow-ehr/pull/69) remains open; no merge was performed.
