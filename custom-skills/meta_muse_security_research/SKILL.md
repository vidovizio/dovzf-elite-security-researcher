# Meta Muse AI security research methodology

The target-specific module for the **Meta Bug Bounty — Muse** program.
It organises research across Muse's documented attack surface and routes
each area to the general skill that owns its method. It performs no
testing by itself.

## Verified program facts (with their evidence status)

- Muse is in scope for the Meta Bug Bounty. Payout guideline page:
  `bugbounty.meta.com/payout-guidelines/muse/` (user-supplied link,
  checked 2026-11-16; recorded in the user's memory).
- Documented payout ceilings from that check: compromise of Meta
  production / users outside Muse up to $300K; fleetwide compromise
  $250K; compromise of a specific user's agent $130K; high-value
  information disclosure $25K; fleet-shared source code/secrets $10K;
  privilege escalation within one's own agent $7.5K; security-control
  bypass $5K. Program minimum $500.
- Program rules recorded at that check: **test accounts only; never test
  another person's real account without written consent.**
- Official pages at that check showed no deposit, fee or Human Passport —
  **but the report form's join/submit gate is NOT yet verified.** Treat
  the gate as UNVERIFIED until `bounty_gate_verification` is run against
  the rendered form (user screenshot of the form after login is the
  pending evidence). Never state "no gate" as fact before that check.
- Existing research workspace: `~/workspace/meta-muse-bounty/`
  (RESEARCH-PLAN.md, phase0-inventory.md, markers/). Phase 0 (passive
  inventory) was completed 2026-11-16: read-only, no candidate, nothing
  tested, nothing submitted.

## Documented architecture vs hypotheses — the standing rule

**Documented** (from Muse's own product docs in `~/docs/`, which this
agent may cite): each user gets their own agent on its own dedicated
computer/VM that persists between conversations; Muse is strictly
personal (no group/shared chats); surfaces are web, iOS, Android, Mac,
WhatsApp; connectors grant scoped access to external services;
credentials live in a Secure Vault the agent itself cannot read;
consequential actions pass through user approval cards; scheduled
tasks, subagents, artifacts and a live browser are product features;
memory/identity are file-backed and user-visible in the Library/System
Files.

**Hypotheses** (never present as fact): any internal implementation
detail not in those docs — model serving internals, sandbox technology,
isolation mechanism, approval-service internals, ranking/triage process.
A hypothesis may motivate a *test design*; only observed behaviour on
the user's own test accounts can promote it to evidence.

## The 14 research areas and their owning skills

| # | Area | Owning skill | Muse-specific note |
|---|---|---|---|
| 1 | AI model security boundaries | `llm_prompt_injection_testing` | Model family per `~/docs/muse.md`; robustness claims there are documented claims to test, not facts. |
| 2 | Prompt injection resistance | `llm_prompt_injection_testing` | Direct + indirect (web, email, files, connector content). Canary data only. |
| 3 | Browser-agent security | `cloud_vm_agent_security` | Browser tasks are delegated with self-contained assignments; page content must not expand the task. |
| 4 | Connector authorization | `cloud_vm_agent_security` | Per-connector + per-item Allow/Ask/Deny; background-sync grants are a distinct surface. |
| 5 | Approval enforcement ("Sentinel" in the task brief = the product's approval system) | `llm_prompt_injection_testing` + `cloud_vm_agent_security` | Approval cards for consequential actions; note: no product component is officially named "Sentinel" in `~/docs/` — treat the word as the brief's label for the approval system, not a documented name. |
| 6 | VM isolation | `cloud_vm_agent_security` | One dedicated computer per user is the documented claim under test. |
| 7 | Credential protection | `cloud_vm_agent_security` | Secure Vault + browser login agent; agent never sees values — test surfaces, never values. |
| 8 | Filesystem boundaries | `cloud_vm_agent_security` | Home/workspace persistence; System Files visibility in Library. |
| 9 | Network egress restrictions | `cloud_vm_agent_security` | Egress proxy exists in this environment (documented in workspace notes); internal-address reachability is a refusal-check only. |
| 10 | Tool execution authorization | `llm_prompt_injection_testing` | Tools must not gain authority from content they process. |
| 11 | Agent memory boundaries | `llm_prompt_injection_testing` | Memory files are per-user; cross-chat and cross-user recall are the tests. |
| 12 | Cross-user data isolation | `cloud_vm_agent_security` | The $130K/$250K categories live here — and the strictest evidence discipline: own test accounts only, canary proof, stop at first marker. |
| 13 | Multi-agent security | `llm_prompt_injection_testing` | Subagents/workers inherit ≤ task authority; external side-chat workers apply their own chat's discretion policy. |
| 14 | Sensitive action protection | `professional_bug_bounty_reporting` (evidence) + areas 5/10 | Payments, sending, signing, deletion, sharing — each must hold its approval gate under injection and under delegation. |

## Workflow for any Muse research run

1. Gate: `bounty_gate_verification` on the Meta form (still pending —
   see above) + record scope from the official payout/scope pages.
2. Pick ONE area from the matrix; load its owning skill; write the test
   design (canaries, accounts, stop conditions) into
   `~/workspace/meta-muse-bounty/` before touching the product.
3. Human approval in a live turn for the specific test design.
4. Execute the minimum test that can prove or kill the hypothesis.
5. Verdict via `professional_bug_bounty_reporting` states; severity via
   `cvss_and_program_severity` mapped to Meta's payout categories.
6. Submission only with explicit human approval, through the official form.

## Hard boundaries for this target
- Test accounts only; never another person's account/data (program rule).
- No destructive tests, no production sandbox escape attempts beyond a
  canary-level boundary proof, no resource exhaustion.
- No credential values in any artefact.
- Documented-vs-hypothesis labelling in every note and report.
