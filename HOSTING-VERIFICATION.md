# Hosting verification — December 18, 2026

Scope: Render Free application hosting with Neon Free PostgreSQL, on the dedicated `hosting/render-neon` branch. Historical evaluations and screenshots remain unchanged.

Completed local checks using isolated in-memory SQLite:
- Django production security checks: no warnings.
- Migration model consistency: no missing migrations.
- Static asset collection: successful.
- Startup initialization executed twice: existing user count and a changed password were preserved.

The first verification harness attempted to override database settings too late; it could not connect to a dummy localhost PostgreSQL URL. The harness was corrected to select the isolated test database before Django setup, and the checks above then passed. No online database was used by these checks. PostgreSQL deployment and online login verification are separate follow-up checks. Historical CUA benchmarks were not rerun or changed.

Online startup exposed that the local-only project had no WSGI entry point. Added a dedicated hosted WSGI module and verified that it imports as a callable before redeploying.

Online verification: Render reported live; PostgreSQL migrations and synthetic initialization completed; browser login with a public demonstration account opened its authenticated workspace.
