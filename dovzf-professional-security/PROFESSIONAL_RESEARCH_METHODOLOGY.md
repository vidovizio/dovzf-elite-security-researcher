# Professional Research Methodology

The end-to-end method every security run in this workspace follows.
It is the narrative form of the routing in
DOVZF_MASTER_SECURITY_INSTRUCTIONS.md.

## Phase 0 — Program discovery and gate
Skill: `bounty_program_discovery`, then `bounty_gate_verification`.
Output: a program record with official sources, in/out scope, allowed
methods, gate verdict (deposit/KYC/fee) with its rendered source,
payout facts, saturation notes, fit verdict. **No record, no research.**

## Phase 1 — Target organisation
For Muse: `meta_muse_security_research` selects ONE of the 14 areas.
For other targets: the relevant testing skill defines its surface map.
Output: a written test design — surfaces, canaries, accounts, stop
conditions, attempt budget — saved in the program workspace **before**
any live interaction.

## Phase 2 — Human approval of the design
The user approves the specific design in a live turn. Changes to target,
method or accounts require fresh approval.

## Phase 3 — Read-only analysis first
Docs, source, configuration and product behaviour are reviewed before
any active probe. Most platform findings should be provable as
claim-vs-observed with one minimal active confirmation, not exploration.

## Phase 4 — Minimal active testing
Executed exactly as designed: canary data, own accounts, polite rates,
one variable at a time, numbered attempt log. Stop conditions are
binding, including unexpected exposure of non-test data (stop, record
the surface only, tell the user).

## Phase 5 — Adversarial validation
A fresh verifier that did not produce the candidate tries to disprove
it. Verdicts per `professional_bug_bounty_reporting`. Scanner output is
a claim until manually reproduced; a candidate the verifier kills is
REJECTED with its disproof recorded — rejections are successes of the
method, not failures.

## Phase 6 — Severity
`cvss_and_program_severity`: facts block first, CVSS 4.0 (and 3.1 where
the platform uses it), then mapping to the program's own bands with
demonstrated-impact caps applied and written down.

## Phase 7 — Report draft
`professional_bug_bounty_reporting` structure; duplicate/known-issue
check dated within the submission week; attachments scrubbed of secrets
and third-party data.

## Phase 8 — Human-gated submission
Gate re-verified on the day; form identity confirmed; user sees the
final text and approves; submission recorded (platform ID/URL, date,
severity filed). Triage disputes are answered from the facts block.

## Record-keeping
Per program: `~/workspace/<slug>-bounty/` holds gate record, designs,
logs, evidence, drafts and submission records. Memory keeps only the
durable summary (program, verdict, IDs, deadlines).
