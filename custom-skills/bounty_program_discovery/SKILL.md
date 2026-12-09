# Bug bounty program discovery and fit assessment

Purpose: find programs worth working on and prove they are real, open
and joinable **before** any testing starts. This skill is the front door
of the bounty workflow; it deliberately reuses two existing skills and
duplicates neither:
- `bounty_gate_verification` — the rendered-source gate check (deposit,
  KYC, fee) and submission-form identity check.
- `verify_live_state_before_claiming` — no program fact is "verified"
  until the source that owns it confirms it.

## Activation conditions

Use when the user asks to find, screen, compare or shortlist bug bounty
programs, or before starting work on any newly proposed program.
Do NOT use to start testing: discovery ends at a verdict; testing begins
only under the relevant testing skill after the gate passes and the user
approves in a live turn.

## Prerequisites
- Live browser + web search (verified in this workspace).
- The current capability picture: `~/workspace/security-research-audit/`
  (AGENT_CAPABILITIES.md, AVAILABLE_TOOLS.md) — fit is judged against
  verified tools only, never assumed ones.

## Methodology

### Step 1 — Official discovery only
- Sources: the platform's own program directory (Cantina, Immunefi,
  HackerOne, Bugcrowd, CodeHawks, Sherlock) or the vendor's own
  security/bounty page (e.g. Meta Bug Bounty for Muse).
- A social-media post, aggregator, "Bounty Radar"-style listing or
  another researcher's claim is a **lead**, never evidence. (Workspace
  precedent: a shared list contained dead and changed programs; every
  entry had to be re-screened from live official data.)

### Step 2 — Live program verification
For each candidate, verify from the official source, rendered where the
fact lives in UI (per `bounty_gate_verification`):
- Program alive: accepting submissions now (not paused/ended/private-only).
- Scope page reachable and dated/current; note the last-updated signal.
- Research plan / existing workspace: `~/workspace/<slug>-bounty/` if present.

### Step 3 — Scope verification
- In-scope assets listed exactly (repos, domains, contracts, apps,
  versions), with the source URL for each.
- Out-of-scope list copied verbatim into the program record — out-of-scope
  work is wasted work and can breach program terms.
- Allowed methods: automated scanning allowed? fuzzing/DAST? testnet only?
  Required researcher headers or test-account naming conventions?

### Step 4 — Payout eligibility and gates
Run `bounty_gate_verification` in full:
- Deposit / KYC / fee / staking / Human-Passport gates — read from the
  rendered opportunities list and the Join/Submit flow, never text-fetch alone.
- Payout currency, minimum payout, severity bands, payment timeline.
- Account requirements the user must fulfil personally (platform signup,
  KYC) — list them as manual steps; the agent does not create accounts.

### Step 5 — Duplicate saturation assessment
- Known-issues list, disclosed reports, prior audit reports (e.g.
  named audit firms) covering the same assets.
- Program age vs. codebase size: a mature, heavily audited target is not
  disqualified, but scanner-pattern and textbook findings there are
  almost certainly duplicates — say so plainly.
- Recent scope additions are usually the least saturated surface; flag them.

### Step 6 — Fit assessment against verified capabilities
Score fit only against what this workspace verifiably has
(see the capability audit):
- Strong fit: Solidity/Solana source audits, web targets with scanning
  allowed, LLM/agent/API surfaces testable with owned accounts.
- Weak/no fit today: Android apps (toolchain missing), targets needing
  unavailable runtimes, programs requiring deposits/KYC the user refuses.
- Record fit as Strong / Workable / Poor with the one-line reason.

## Output requirements
A program record (saved to `~/workspace/bounty-toolkit/` or the program
workspace) containing: official source URLs, live status + date checked,
in-scope list, out-of-scope list, allowed methods, gate verdict with its
source, payout facts, saturation notes, fit verdict, and the manual steps
waiting on the user. Every fact labelled VERIFIED (with source) or
UNVERIFIED. A shortlist presented to the user is ordered by fit, with
dead/changed programs named as dead — never silently dropped.

## Safety boundaries
- Discovery is read-only: no account creation, no Join click that commits
  the user, no test traffic of any kind.
- Never present a program as free/no-KYC/no-deposit while any gate is
  unconfirmed (the standing rule from `bounty_gate_verification`).
- Testing never starts from this skill.

## False-lead rejection criteria
Reject a candidate from the shortlist when: the official page is gone or
paused; scope excludes the only assets we could test; the gate costs
something the user has refused; the program is invite-only with no path
in; or the same assets are already covered by our own completed audit
with no scope change since.
