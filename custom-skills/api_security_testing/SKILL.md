# API security testing for bug bounty

Target class: REST and GraphQL APIs inside a bug bounty program's
published scope — primarily the Meta Muse AI bug bounty for this
workspace. This skill authorises nothing by itself: active testing needs
(1) a verified program gate, (2) the API asset explicitly in scope,
(3) the program's rules allowing the planned methods, and (4) the user's
explicit approval in a live turn before active testing and before submission.

## Activation conditions

Use this skill when ALL hold:
- The user asks to test, audit or triage an API or an API-class finding.
- The API is in a verified program scope (`bounty_gate_verification` first).
- Testing uses accounts the user owns — for authorisation tests, **two**
  test accounts (A and B) created/owned by the user.

Do NOT use this skill to:
- Probe an API with no program coverage, or another user's real IDs/data.
- Run automated scanners/fuzzers where the program forbids them.
- Exceed the program's rate limits or perform load/DoS testing (out of
  scope unless a program explicitly says otherwise — default: never).

## Verified tooling this skill may rely on
Only what the capability audit verified in this workspace: `curl`,
Python 3 (`requests`), Node 24, the live browser, and — for broad web
surfaces — the `web_vuln_scanner` pipeline. No intercepting proxy
(Burp/ZAP) is installed; work is script/manual-request based. Do not
claim tooling that is not in `~/workspace/security-research-audit/AVAILABLE_TOOLS.md`.

## Methodology

### Phase 1 — Mapping (read-only first)
- Enumerate endpoints from official docs, the client app, OpenAPI/schema
  files, or in-scope source. Record: method, path, auth required, roles.
- Introspect GraphQL only if the program permits it; record whether
  introspection itself is exposed in production.
- Build an authorisation matrix: endpoint × role × own/foreign object.

### Phase 2 — Authentication
- Credential handling: login rate limiting, lockout, error-message
  oracles (account enumeration via differing responses/timing).
- Token issuance: expiry, rotation on login/password change, revocation
  on logout — verify a revoked token actually fails.
- Password reset: token entropy/expiry/single-use, host-header poisoning
  in reset links, reset not invalidating other sessions unexpectedly.

### Phase 3 — JWT and session handling
- JWT: `alg=none` and algorithm confusion, weak/`kid` handling, missing
  signature verification (test only against the user's own tokens),
  claim tampering (`sub`, role, tenant), expiry/`nbf` enforcement,
  token sent over cleartext or logged in URLs.
- Sessions: cookie flags (HttpOnly, Secure, SameSite), fixation,
  idle/absolute timeout, session surviving privilege change.

### Phase 4 — Authorisation: BOLA / IDOR and function-level authz
The core test of this skill. With accounts A and B (both the user's):
- For every object-bearing endpoint: request B's object with A's token
  (and vice versa). Cover IDs in path, query, body, headers, GraphQL args.
- Test identifier variants: sequential IDs, UUIDs, encoded/hashed IDs,
  nested objects (parent A / child B), batch endpoints, export/download.
- Function-level: call admin/privileged endpoints with a low-privilege
  token; test method switching (GET↔POST/PUT/DELETE), and role claims
  edited client-side.
- Record request/response pairs for A-own (control, must succeed),
  A-foreign (finding if it succeeds), and unauthenticated (control).

### Phase 5 — Mass assignment and input handling
- Add undocumented fields to create/update bodies (`role`, `is_admin`,
  ownership fields, price/quota fields) using A's own object; a persisted
  privilege/ownership change is the finding — an echoed field is not.
- GraphQL: field-level authorisation (sensitive fields on public types),
  alias/batch abuse for rate-limit bypass, nested-query depth/complexity
  — depth tests only to the program's stated limits, never to outage.

### Phase 6 — Rate limiting and abuse controls
- Verify limits exist on: login, OTP/code verification, password reset,
  coupon/claim style endpoints, expensive queries/exports.
- Evidence = the program-relevant threshold crossed with counts and
  timestamps, at the smallest scale that proves absence of a limit.
  Stop at proof; do not run volume that degrades the service.

## Safe testing procedures
- Two-account rule for every cross-account claim; never touch a real
  third party's object ID — if an ID range would include strangers' data,
  test only with B's known IDs.
- Manual or lightly scripted requests at polite rates by default;
  automation only where the program allows it, at its stated limits.
- Create → test → delete your own test objects; leave no test data behind
  that affects other users.
- No destructive verbs against shared resources; DELETE/PUT tests run
  against B's or A's own objects only.

## Evidence requirements
- Full request (method, URL, headers with tokens **redacted to a short
  prefix**, body) and full response (status, relevant body) for:
  control-own, test-foreign, control-unauthenticated.
- Account/role definitions for A and B and proof both belong to the user.
- Timestamps and, for rate limits, the counted sequence.
- Reproduction from a clean session, not only from a stateful client.

## False-positive rejection criteria — reject when:
- B's object was actually public/shared by design (check product behaviour
  and docs — a public profile field is not BOLA).
- The response is an error page/cache artefact that only *looks* like
  foreign data (verify object ownership markers in the body).
- The field in a mass-assignment test was echoed but not persisted
  (re-read the object in a fresh request).
- The "admin" endpoint returns only the caller's own low-privilege data.
- Rate limiting exists but with a higher threshold than the test assumed
  (state the measured threshold; a generous limit is not "no limit"
  unless the program defines one).
- The token flaw requires the victim's token to already be stolen
  (that is impact of a different bug; chain it or drop it).

## Reporting guidance
- One endpoint + one flaw per report; title = endpoint + class + whose
  data/action is reachable.
- Include the three-request evidence set and the remediation (server-side
  per-object authorisation check, allow-list binding, etc.).
- Score with `cvss_and_program_severity`; note data sensitivity and
  record counts actually accessed (test objects only) — never inflate
  with hypothetical database sizes.
- Submission only with the user's explicit approval in a live turn,
  gate re-verified on submission day.
- Related skills: `web_vuln_scanner` (surface scanning),
  `security_audit` (source-side auth review), `bounty_gate_verification`.
