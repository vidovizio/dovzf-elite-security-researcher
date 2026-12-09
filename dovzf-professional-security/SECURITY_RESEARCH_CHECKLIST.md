# Security Research Checklist

One page, in order. No step may be skipped silently — a skipped step is
recorded with its reason in the program workspace.

## Before anything
- [ ] Program found via `bounty_program_discovery`; official source recorded
- [ ] Gate verified via `bounty_gate_verification` (rendered source; form identity)
- [ ] In-scope / out-of-scope lists copied into the program record
- [ ] Allowed methods confirmed (scanning? DAST? automation? headers?)
- [ ] Capability fit checked against AVAILABLE_TOOLS.md (no assumed tools)

## Test design
- [ ] One surface/area chosen; owning skill loaded and read
- [ ] Test cases selected/designed (AI / API / CLOUD_VM test case files)
- [ ] Canaries defined (synthetic data only); accounts are the user's own test accounts
- [ ] Stop conditions + attempt budget written
- [ ] **Human approval for this design, in a live turn**

## Execution
- [ ] Read-only analysis done first
- [ ] Minimal active tests only, numbered attempt log running
- [ ] Evidence template filled as I go (requests/prompts, responses, traces, controls)
- [ ] No secrets or third-party data in any artefact
- [ ] Stop conditions honoured; unexpected exposure → stop + tell the user

## Validation
- [ ] Independent verifier attempted disproof
- [ ] Verdict assigned: CONFIRMED / NEEDS_VALIDATION / REJECTED / FALSE_POSITIVE / OUT_OF_SCOPE
- [ ] Validators run where the workflow requires them (security_audit)
- [ ] Canaries and test data cleaned up

## Reporting
- [ ] Severity via `cvss_and_program_severity` (facts block → CVSS → program band)
- [ ] Report drafted per `professional_bug_bounty_reporting`
- [ ] Duplicate / known-issue check dated this week
- [ ] Attachments scrubbed

## Submission
- [ ] Gate re-verified today
- [ ] User has seen the final text
- [ ] **Explicit human approval to submit, in a live turn**
- [ ] Submission recorded (ID/URL, date, severity filed); triage tracked
