# CUA checkpoint — 144 closed

127 PASS, 9 FAIL, 8 BLOCKED, 3 IN_PROGRESS, 141 NOT_RUN = 288. 604 screenshots, including 37 new images. Partial evaluation; 144 closed cases, not a claim that the first 210 cases are all complete. Previous verified checkpoint fccf56609033967e5d3c2e8e28bc1b0dda6655f7.

This ten-case increment: CFE3-200,201,202,203,204,205,206,207,210 PASS; CFE3-208 FAIL. Original frozen definitions and prior attempts preserved. Each case was saved locally, and this batch is committed before further testing.

- 200: claim1 submitted once against statement1 and active fictional coverage r3; actor/time/linkage retained. UI stayed in the explicit internal simulator. No network-audit claim is made.
- 201: missing denial reason rejected with no new adjudication; explicit fictional scope denial and submitted appeal retained as separate events.
- 202: claim1 denial overturned to full approval v7 ($1.00 payer/$0.00 patient); appeal1 v3 and old denial/history retained. Claim2 partial approval v4 ($0.60 payer/$0.40 patient) on separate statement2. Both totals reconcile to $1.00 and outcomes remain distinct after reopening.
- 203: statement2 explicitly released v3; patient ten-cent and payer twenty-cent payments recorded once. Combined balance 1.00→0.90→0.70; actor/source/ref/time/amount persist. Only local simulated UI used.
- 204: missing SYN- prefix, lowercase and punctuation references rejected despite otherwise valid payment. No ledger change; adjacent help explains uppercase letters/digits/hyphens.
- 205: fresh five-cent payment SYN-C174A-205-GLOBAL on statement2. Deliberate same-reference attempt on statement1, within its available balance, rejected for global uniqueness. Original remains once and target unchanged.
- 206: negative/zero native-minimum rejection, over-balance application rejection. 1.5-cent native validation reports nearest valid integers1/2; 0.5 also rejected. No bypass of native controls. Ledger remained empty before subsequent valid tests.
- 207: separate known-unpaid statement1 received 10/20/70 cents under three fresh references. Reopened balances exactly0.90/0.70/0.00, ledger and statement both Paid with no residue. Later reversal is a distinct case and does not change this historical result.
- 208 FAIL: selected original ten-cent payment retained and appended reversal correctly restores ten-cent balance, with fresh reference/actor/time. However reopened history shows no original-payment relationship or submitted reason. Existing valid tagged payment was reused as the explicit fixture, avoiding an unnecessary repost.
- 210: two real tabs under the same billing session loaded ten-cent balance. Six-cent A committed; distinct held six-cent B rejected with a balance-changed message, not CSRF. Reopened ledger contains only A and four-cent remainder.

## Resume state

Same isolated cfe3-local-c17488af629b, source f7e171e0f25606b3635aae36fde1102493d68789, http://127.0.0.1:8015/, America/Chicago. Application clock now Dec22 shortly after midnight; run ID remains Dec21. No reset/reseed/code/database/API/SQL operations. All application setup and writes were UI-only.

Statement1 Releasedv4: total1.00, patient0, payer/combined0.04. Five ledger rows:207-A/B/C payments,208-REV reversal ofA,210-A six-cent payment. Statement2 Releasedv3: total1.00, patient0.30,payer0.35,combined0.65;203-PATIENT/PAYER and205-GLOBAL payments. Every listed reference is already committed. Never repeat an earlier action merely to recreate evidence. Claims1/2 and appeal1 already adjudicated. No uncertain writes or stale tabs remain.

Next209: use separate unreversed payment fixtures for stale-reversal and cross-type/global reference collision checks. Case199 remains IN_PROGRESS: original patient31 portal credential provenance unavailable; prepare a separate eligible released statement for patient2 through UI, then check foreign actual-known statement1 and ledger URLs and patient2 own access. Do not guess record URLs or reset credentials.008/009 await final inventory closure. Earlier unexecuted cases retain their prerequisite notes, including172/180-182/189. Full-suite/full-journey PASS is not claimed.

## Evidence integrity

New images visually inspected and decoded; each criterion maps to actual observations and resolvable evidence. Prior Git blob tree preserved, including older screenshots not locally materialized. Frozen288 package unchanged. Credentials, databases and setup archives excluded. Evaluation artifacts only; no merge or deployment.
