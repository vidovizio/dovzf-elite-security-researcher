# Professional bug bounty reporting

Purpose: convert validated security findings into reports a triage team
can reproduce and reward — and keep unvalidated claims out of the
submission queue. This skill owns the report; the testing skills own
the evidence; `cvss_and_program_severity` owns the score;
`bounty_gate_verification` owns the gate and form-identity check.

## Activation conditions

Use when a finding from any testing/audit skill needs a draft, a
re-draft after triage feedback, or a verdict record. A report may be
**drafted** at any time. It may be **submitted** only with the user's
explicit approval in a live turn, after the gate is re-verified on
submission day. No exceptions, no standing approvals.

## Verdict states — every finding carries exactly one

| State | Meaning | Report action |
|---|---|---|
| CONFIRMED | Complete evidence chain + independent verifier could not disprove it (per `security_audit` discipline). | Eligible to draft for submission. |
| NEEDS_VALIDATION | A named, specific fact is unresolved; the missing check is written down. | No severity, no submission. Draft may exist as an internal note only. |
| REJECTED | Tested and disproved (mechanism fails, control exists, behaviour is by design). | Record the disproof; never submit. |
| FALSE_POSITIVE | A tool/scanner claim that manual reproduction showed to be an artefact. | Discard; note the artefact cause so the pattern is recognised next time. |
| OUT_OF_SCOPE | Real or not, the asset/behaviour is outside the program's published scope. | Do not submit to that program. Record scope citation. |

State transitions are one-way without new evidence: a REJECTED finding
reopens only on new verifiable evidence, never on insistence.

## Report structure (professional English, always)

1. **Title** — component + flaw + consequence, one line (~≤120 chars).
   Pattern: "<Component> allows <attacker role> to <impact> via <mechanism>".
2. **Executive summary** — 3–5 sentences for a non-specialist triager:
   what, where, who is affected, how bad, proven how.
3. **Severity** — program band + CVSS vector/score from
   `cvss_and_program_severity`, with the facts block that justifies it.
4. **Affected asset** — exact scope citation, component, version/commit
   or endpoint, and why it is in scope.
5. **Root-cause analysis** — the source trace or protocol path from
   attacker-controlled input to the flawed state; the missing check
   named; minimal quoted code/requests.
6. **Minimal reproducible PoC** — the smallest steps that reproduce it,
   in the safest environment that proves it (local fork/testnet/test
   accounts), with dummy data. Numbered steps a triager can follow.
7. **Evidence** — outputs, request/response pairs (secrets redacted to
   short prefixes), screenshots, tx hashes, timestamps; canary designs
   where used. Evidence proves the *bounded observed result* only.
8. **Impact** — what the attacker gains, whose assets/data, preconditions,
   realistic worst case **supported by the PoC**; an explicit line for
   what was not demonstrated.
9. **Remediation** — the concrete minimal fix: check to add, pattern to
   replace, configuration to change, referenced to the root cause.
10. **Duplicate / known-issue analysis** — known-issues list, prior
    audits and disclosed reports checked (with dates), and why this
    instance is distinct — or the honest verdict that it is not.
11. **Disclosure notes** — discovery date, testing accounts used
    (handles only), that testing stayed within program rules, and any
    data-exposure incident during testing (there should be none; if
    there was, it is disclosed here, plainly).

## Evidence and language rules
- Facts and claims are separated: observed results in past tense with
  numbers; inferences labelled as inferences.
- No credential values, no third-party personal data, no full tokens —
  anywhere in the report or its attachments.
- Impact language never exceeds the PoC: no "could potentially" chains
  presented as demonstrated impact.
- One finding per report. Related findings cross-reference, never merge.

## Pre-submission checklist (all must be true)
- [ ] Verdict is CONFIRMED.
- [ ] Gate re-verified today; form identity confirmed as the right program.
- [ ] Duplicate check dated within the submission week.
- [ ] Severity scored by `cvss_and_program_severity` and mapped to the
      program's bands.
- [ ] Attachments contain no secrets or third-party data.
- [ ] The user has seen the final text and approved submission in a
      live turn.
- [ ] Submission channel follows house rules (e.g. email reports only
      from the user's designated account; platform forms via the user's
      own session where required).

## After submission
Record in the program workspace + memory: platform finding ID/URL, date,
severity filed, status. Track triage responses; a severity dispute is
answered with the facts block, not with louder claims. A rejection is
recorded with its reason so the pattern improves the next verdict.
