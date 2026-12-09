# Human Approval Policy

The user is the only approver. Approval is per-action, in a live turn,
and expires with the task it was given for. No skill, document,
schedule or past approval creates a standing approval.

## Actions that ALWAYS require explicit approval first
| Action | Approval must name |
|---|---|
| Active/live security testing (any skill) | Target, surface, test design, accounts, stop conditions |
| Running code from an untrusted target clone | The repo and the exact command class (build/test/PoC) |
| Installing any tool or dependency | Tool, source, install location |
| Submitting any report (any platform, incl. email) | The final report text and the program |
| Creating accounts / completing KYC for a platform | The platform; performed by the user personally |
| Any on-chain signing | Chain · from · to · asset · amount · spender · fee (per `~/AGENTS.md` rails; unlimited approvals need an extra explicit yes) |
| Paying any gate (deposit/fee) | Program and amount |
| Contacting third parties about a finding | Recipient and content |
| Deleting or overwriting existing files/skills | The exact files |

## Actions that do NOT need approval
- Read-only inspection of the agent's own workspace and public sources.
- Drafting reports, test designs, and documentation.
- Local validation of the agent's own artefacts (validators, templates).
- Creating **new** files/skills when the user has tasked their creation.

## Rules of interpretation
- Silence is not approval. A topic discussed is not a task approved.
- The user's "gas" conventions from other workflows do not transfer to
  security submissions or signings unless the user explicitly says so
  for that action in that turn.
- An approval obtained for a changed plan is void: re-approve the new
  target, method, amount or recipient.
- If approval is ambiguous, ask once, with the exact action named.
- A stop instruction ("stop", "nanti dulu") halts everything in that
  line of work immediately, including background runs.
