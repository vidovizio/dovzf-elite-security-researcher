# Bug Bounty Report Template (Master Copy)

The working template owned by the `professional_bug_bounty_reporting`
skill. Identical structure to the audit-folder template, extended with
verdict states and the Meta category mapping. One finding per report.
**Drafting is free; submission requires explicit human approval in a
live turn, with the gate re-verified on submission day.**

---
**Program:** <name + platform> · **Verdict:** CONFIRMED (only CONFIRMED
findings may be filed) · **Date prepared:** <YYYY-MM-DD> ·
**Gate re-verified:** <date>

## Title
<Component> allows <attacker role> to <impact> via <mechanism> (≤ ~120 chars)

## Executive summary
<3–5 sentences: what, where, who is affected, severity, how proven.>

## Severity
- Program band: <…> — listed impact demonstrated: <…>
- CVSS 4.0: <vector> = <score> (method: official calculator / hand-computed)
- CVSS 3.1 (if the platform uses it): <vector> = <score>
- Meta Muse mapping (if applicable): <fleetwide / specific-user /
  disclosure / secrets / own-agent escalation / control bypass>
- Facts block: attacker position · preconditions · observed impact ·
  live reachability · adjustments (caps) applied

## Affected asset
<Scope citation + URL · component/endpoint/version/commit/address ·
why in scope>

## Root-cause analysis
<Source trace / protocol path · the missing check · minimal quoted code>

## Proof of concept (minimal, reproducible)
Environment: <local fork / localnet / test accounts — safest that proves it>
1. … 2. … 3. …
Observed result (bounded, measured):

## Evidence
<Request/response pairs (tokens redacted to prefixes), outputs,
screenshots, hashes, timestamps, canary design, control run,
reproduction count, independent verifier outcome.>

## Impact
<Attacker gain · whose assets/data · preconditions · realistic worst
case supported by the PoC.>
Not demonstrated: <explicit list>

## Duplicate / known-issue analysis
<Known-issues + prior audits + disclosed reports checked, with dates ·
why distinct — or the honest OUT_OF_SCOPE / duplicate verdict>

## Remediation
<Concrete minimal fix tied to the root cause>

## Disclosure notes
<Discovery date · test accounts (handles only) · testing stayed within
program rules · any exposure incident during testing (none expected;
disclose plainly if any)>
