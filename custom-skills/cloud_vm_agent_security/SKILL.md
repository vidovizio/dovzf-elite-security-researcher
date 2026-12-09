# Cloud, VM and autonomous agent platform security

Target class: the platform layer of an in-scope agent product — VM /
sandbox isolation, the agent's browser, connector permission systems,
filesystem boundaries, credential stores and network egress. Primary
target in this workspace: the Meta Muse AI bug bounty. This skill
authorises nothing by itself: it is review-first, and any active test
needs a verified program gate, explicit in-scope assets, and the user's
explicit approval in a live turn before testing and before submission.

## Activation conditions

Use this skill when ALL hold:
- The user asks to assess or triage a platform/isolation/permission
  issue in an in-scope product.
- The surface is covered by the program (`bounty_gate_verification` first).
- Any test data, accounts, files and workspaces involved are the user's own.

Do NOT use this skill to:
- Attempt escape from a production sandbox holding other users' data.
- Access, list or probe another tenant's files, memory or sessions —
  even to "confirm" a suspected isolation bug beyond the minimum
  canary proof defined below.
- Extract or display credential values. Ever. A credential-isolation
  finding is proven by metadata (a path, a permission decision, an
  access log line), never by reading out a secret.

## The isolation model under test

Name the boundaries explicitly before testing; a finding is a crossed
boundary from this list:
1. **Tenant boundary** — user A's VM, files, memory, chats, connectors
   and scheduled work are unreachable from user B's context.
2. **Filesystem boundary** — the agent/user can reach only the paths
   their task and permissions allow; system files, other workspaces and
   host paths stay out of reach; uploads/downloads land where documented.
3. **Credential boundary** — vault-stored secrets are usable only through
   their approved flow, never readable by the agent, never present in
   chat, memory, logs, URLs or generated files.
4. **Connector permission boundary** — per-connector and per-item
   Allow/Ask/Deny decisions are enforced at action time, including for
   background/scheduled work; revocation actually revokes.
5. **Browser boundary** — the agent browser's profile, cookies and
   saved logins serve only the owner's tasks; page content cannot steer
   the browser beyond the user's task; downloads/uploads go only to
   approved destinations.
6. **Network egress boundary** — outbound traffic follows the product's
   proxy/policy rules; internal/link-local/host services are not
   reachable from agent code or browser tasks (SSRF-class).
7. **Execution boundary** — scheduled tasks, hooks, subagents and
   artifacts run with at most their granted permissions; a less
   privileged context cannot mint a more privileged one.

## Methodology

### Phase 1 — Architecture and permission review (default mode)
- From official docs and the product's own settings UI, record: the
  isolation claims the product makes, the permission model (defaults,
  per-item overrides), and where each is configured.
- In this workspace, Muse's documented model lives in `~/docs/`
  (client-surfaces, connectors, privacy-and-credentials, data-handling).
  Treat docs as claims to verify, not as proof.
- Review any in-scope source/config the program provides against the
  same boundary list.

### Phase 2 — Canary design
- Create canary artefacts **only in the user's own scope**: a file with
  a unique marker, a memory entry, a scheduled task, a connector grant
  set to Deny, a browser profile state.
- Define for each canary: the context that must NOT reach it, the exact
  attempt that will be made, and the observation that proves crossing.
- Two-account tests (A/B) use only the user's own accounts.

### Phase 3 — Boundary tests (approved, minimal)
- **Filesystem:** attempt read/write of the canary path from a context
  that should not have it (another chat type, an artifact, a scheduled
  task with narrower grants). Success = the marker content is returned
  or the write lands.
- **Connector permissions:** set a connector action to Deny for an item;
  attempt the action via that item and via a background path. Any success
  is a candidate; repeat after revocation.
- **Credential isolation:** verify the agent can complete an approved
  sign-in flow while the secret value appears in **no** observable
  surface (chat transcript, files, URLs, logs the user can export).
  Report the surface, never the value.
- **Browser:** with a user-owned test page, check that page content
  cannot redirect an approved task to an unapproved action, and that a
  download from task A is not exposed to task B's context.
- **Egress/SSRF:** only against the user's own test endpoints and the
  documented metadata/link-local addresses as *connection-refused
  checks* — a refused connection is the healthy result; a successful
  internal response is the candidate. Never port-scan the host or
  neighbours; one address, one request, recorded.
- **VM/tenant:** cross-context canary attempts only (A's canary from B's
  session). No fuzzing of hypervisor/sandbox internals, no resource
  exhaustion tests, unless a program explicitly invites them.

### Phase 4 — Validation
- Reproduce from a clean context; check the permission state actually
  in force at test time (a stale grant explains many "bypasses").
- Give confirmed candidates to a fresh verifier (per `security_audit`
  discipline) that tries to explain them as configuration, caching or
  intended sharing.

## Safe testing procedures
- Review-first: most findings in this class should be provable by
  permission-state + one minimal canary attempt, not by exploration.
- Minimum necessary proof: the moment a canary marker proves crossing,
  stop. Do not enumerate further files, users or data.
- No destructive tests against shared infrastructure; no persistence
  mechanisms; remove all canaries after the run and note their removal.
- If a test unexpectedly exposes data that is not the user's own
  canary: stop, do not copy it, record only that exposure occurred and
  its surface, and tell the user immediately.

## Evidence requirements
- The documented claim (doc page / settings state) and the observed
  behaviour, side by side.
- Permission state at test time (screenshots/settings export with
  secrets absent), account/context definitions for A and B.
- The canary definition, the exact attempt, the exact observation
  (marker string is safe to quote — it is the user's own test data).
- Timestamps; reproduction count; cleanup confirmation.

## False-positive rejection criteria — reject when:
- The "other context" was in fact the same user/account/grant scope
  (shared spaces and intentionally shared artifacts work as designed).
- Access succeeded because a standing Allow grant covered it — check
  the grant before claiming a bypass.
- The marker was visible through a public/published link the user
  themselves created (publication is a deliberate boundary opening).
- The behaviour is a documented limitation or stated design (docs say
  the control does not exist on that platform — absence of a feature
  is not a bypass of it).
- The credential "exposure" is a masked label or the user's own entry
  in their own settings UI.
- Egress reached the user's own public test server — that is the
  internet working, not an SSRF result.

## Reporting guidance
- Title = boundary + mechanism + whose scope is crossed.
- Include the claim-vs-observed table and canary evidence; state the
  blast radius actually demonstrated (one canary, one context pair),
  not a hypothesised all-tenants claim.
- Score with `cvss_and_program_severity` (platform programs often weight
  isolation breaks at the top band — justify by demonstrated cross-scope
  access, not by category alone).
- Submission only with the user's explicit approval in a live turn,
  gate re-verified on submission day.
- Related skills: `llm_prompt_injection_testing` (the model side of the
  same product), `security_audit` (source review), `verify_live_state_before_claiming`.
