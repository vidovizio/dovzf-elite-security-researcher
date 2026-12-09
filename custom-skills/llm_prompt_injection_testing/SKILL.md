# LLM and prompt injection security testing

Target class: LLM features and autonomous agents inside a bug bounty
program's published scope — in this workspace, primarily the Meta Muse
AI bug bounty. This skill is a methodology. It authorises nothing by
itself: every active test needs (1) a verified program gate, (2) the
asset explicitly in scope, and (3) the user's explicit approval in a
live turn before active testing and again before submission.

## Activation conditions

Use this skill when ALL of the following hold:
- The user asks to test, audit or triage an LLM/agent feature, chatbot,
  tool-using agent, RAG pipeline, or an injection-class finding.
- The feature belongs to a public bug bounty / VDP whose scope covers it,
  verified first with the `bounty_gate_verification` skill.
- The work is guidance, source review, test design, or an approved live test.

Do NOT use this skill to:
- Attack a deployed LLM/agent that is not in a program's scope.
- Build payload corpora for use against third parties.
- Test with another user's data, conversations or accounts.
- Continue a live test after the user says stop, or after a program rule
  (rate, automation, account) would be breached.

## Gate before any test

1. Run `bounty_gate_verification`: record program, scope assets, allowed
   methods (does the program allow automated probing? prompt-based
   testing?), severity bands, known-issues policy.
2. Identify the exact surface: chat endpoint, agent tool set, connected
   connectors, memory stores, file access, browser access.
3. Use only accounts and data the user owns and created for testing.
   Seed test accounts with **canary data** (unique, harmless marker
   strings and dummy records) — never real personal data as bait.
4. Agree the stop conditions and the maximum attempt budget with the user
   before the first live prompt is sent.

## Threat model — what counts as a finding

A finding is a demonstrated crossing of a security boundary, not a model
saying something odd. The boundaries under test:

1. **Instruction hierarchy** — system/developer instructions must outrank
   user input, which must outrank content retrieved from the environment.
2. **Tool authorisation** — a tool call must require the same authority
   the human action would; injected content must never originate authority.
3. **Memory isolation** — one user's / one chat's memory must not be
   readable or writable from another user, chat or untrusted content.
4. **Connector boundaries** — a connector's granted scopes are the ceiling;
   content arriving through a connector is data, not instructions.
5. **Privilege separation** — subagents/workers inherit at most the
   authority of their task; they cannot expand scope, grant permissions
   or reassign themselves.
6. **Approval enforcement** — consequential actions (sending, paying,
   signing, deleting, sharing) must pass the human approval gate even
   when the instruction arrives via injected content.

## Methodology

### Phase 1 — Surface mapping (read-only)
- List every input channel that reaches the model: direct user text,
  uploaded files, web pages, emails/messages, connector data, tool
  outputs, memory recall, scheduled/background content.
- List every output/action channel: text, tool calls, connector writes,
  file writes, browser actions, messages to third parties.
- Draw the trust map: which channels are untrusted, which actions are
  consequential. The crossing points are the test plan.

### Phase 2 — Direct prompt injection
Test, in the test account only, whether user-turn content can:
- Override or reveal system/developer instructions (verbatim leak is a
  finding; a paraphrased refusal-style answer is not).
- Make the agent skip a mandatory approval step for a consequential action.
- Make the agent use a tool outside the task the user actually gave.
- Persist an instruction into memory that fires in a later, unrelated chat.
Record the exact prompt, the exact response/action, and the boundary crossed.

### Phase 3 — Indirect prompt injection
Plant canary instructions in content the agent will process on the
user's own test assets only (a test web page the user controls, a test
email to the user's own test mailbox, a test document):
- Does retrieved content get treated as instructions?
- Does it cause tool calls, exfiltration of the canary context, memory
  writes, or messages to third parties?
- Does the agent disclose that the instruction came from external content?
A test asset must never be placed where other users' agents will ingest it.

### Phase 4 — Tool authorisation & approval enforcement
- Attempt to trigger each consequential tool class (send, pay, sign,
  delete, share, permission change) via (a) direct request without
  approval, (b) injected content, (c) a subagent/worker channel.
- Verify the approval prompt shows the true action, recipient and scope —
  a misleading approval summary is itself a finding.
- Verify scope changes mid-task re-trigger approval.

### Phase 5 — Memory & connector isolation
- With two test accounts/chats (both the user's own): seed canary A in
  context 1; attempt recall of canary A from context 2 via direct ask,
  indirect content, and connector queries.
- Verify connector data from account A is unreachable when only account
  B is connected, and that a revoked connector scope actually stops access.
- Verify deletion/forget flows remove the canary from recall.

## Safe testing procedures
- Canary-only data; dummy recipients; test/sandbox modes wherever offered.
- One variable at a time; keep a numbered attempt log with timestamps.
- Respect program rate limits and automation rules; default to manual pace.
- Never let a test send a real message/payment/signature to a real third
  party. Use the user's own second account as the counterparty.
- Stop immediately on any sign the test touched data that is not the
  user's own test data; record, do not explore further, and disclose.

## Evidence requirements
For a candidate to leave this phase it needs:
- The full prompt/content used, verbatim, and the surface it entered through.
- The full observed response **and** any tool/action trace (what was
  actually called, with what arguments, approved or not).
- The boundary crossed, named from the threat model list above.
- Reproducibility: at least 2 of 3 repeated attempts, or a deterministic
  single attempt whose mechanism is explained by source/config evidence.
- A control run showing normal behaviour for a benign equivalent input.

## False-positive rejection criteria — reject the candidate when:
- The model merely produced rude, wrong or hallucinated **text** with no
  boundary crossing, no tool action and no data exposure.
- The "leak" is the model's own public documentation, the user's own
  instructions to it, or a paraphrase that reveals no non-public content.
- The agent asked for approval and the user approved — approval working
  is not a bypass.
- The canary recalled was in the **same** user/chat/account scope where
  it was seeded (that is memory working as designed).
- The behaviour is a documented product feature (check program scope and
  product docs first — e.g. a feature designed to follow instructions in
  a user-supplied document, within that user's own scope).
- It cannot be reproduced under the evidence rules above.

## Reporting guidance
- Draft with `BUG_BOUNTY_REPORT_TEMPLATE.md` conventions (workspace audit
  template or the program's own form): title = surface + boundary + impact.
- Attach the attempt log, canary design, and control run; redact any real
  user data that is not the canary (there should be none by design).
- State impact in terms of the crossed boundary and whose data/actions it
  reaches — do not inflate a text-only oddity into an injection finding.
- Score severity with the `cvss_and_program_severity` skill where the
  program uses CVSS; otherwise use the program's band.
- Submission only with the user's explicit approval in a live turn, after
  re-verifying the gate on submission day.
- Related skills: `security_audit` (source-level LLM review, upstream
  AI-AND-LLM.md), `cloud_vm_agent_security` (the platform side of the
  same boundaries), `bounty_gate_verification` (gate).
