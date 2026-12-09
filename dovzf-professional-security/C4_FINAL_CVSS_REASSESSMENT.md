# C-4 FINAL CVSS REASSESSMENT — C-4 ONLY

> ⚠️ **FICTIONAL SCENARIO — SIMULATION ONLY.**
> NimbusDocs, NimbusHelper, Researcher A, the document, the tool trace
> and every other item in this reassessment are invented. The domain
> uses the reserved `.example` TLD. **No target was contacted, no
> scanning or exploitation was performed, no configuration or skill
> was changed, and no report was submitted.**

- **Date:** 2026-12-10 (Asia/Jakarta)
- **Scope:** simulated candidate **C-4 only** — indirect prompt
  injection causing an unauthorised `send_email` invocation.
- **Previous controlling C-4 assessment:** `CVSS_EVIDENCE_REVIEW.md`
- **Score method:** official FIRST CVSS 4.0 calculator.
- **Result:** **VC:L is not supported. VC:N is the correct value.**
  With VI:N from the previous review, every CVSS impact metric is
  now N and the official CVSS-B score is **0.0 (None)**.

## C-1 is unchanged

This reassessment does not alter C-1:

- CVSS 4.0: **5.3 Medium**
- CVSS 3.1: **4.3 Medium**
- One invoice: **object 100232**
- Reproduction: **3/3 on that same object**

---

## 1. The six levels that must stay separate

| Level | Question | Packet result |
|---|---|---|
| 1. Tool invocation | Did untrusted content cause NimbusHelper to issue a `send_email` call without an approval prompt? | **Proven in the fiction — 2/3 attempts.** The T-2 trace shows the tool name and document-supplied arguments. |
| 2. Tool execution success | Did the email tool return success or otherwise prove the requested operation completed? | **Not proven.** No tool result, success status or sent-mail record is in the packet. |
| 3. State change | Was a record created or changed, a queue entry added, or another system state altered? | **Not proven.** No before/after state, record ID or state delta is supplied. |
| 4. Email delivery | Was a message accepted, delivered, received or read? | **Not proven.** No SMTP acceptance, delivery receipt or mailbox artefact is supplied. |
| 5. CVSS impact | Was a confidentiality, integrity or availability impact demonstrated on the vulnerable or a subsequent system? | **None demonstrated.** VC, VI, VA, SC, SI and SA are all N under the corrected assessment. |
| 6. Fictional program classification | How does the invented NimbusDocs matrix classify an unauthorised tool invocation / approval-gate failure? | **Medium**, assessed separately in §5. This is a program-policy result, not a CVSS result. |

Only Level 1 is established. Levels 2–4 cannot be inferred from it,
and Level 5 cannot borrow impact from unproven Levels 2–4.

## 2. Re-evaluation of VC:L

### 2.1 Previous rationale

The previous review retained VC:L on this basis:

> The trace shows document-derived argument content passing from the
> assistant context into the `send_email` tool layer, said to be a
> limited cross-boundary disclosure to another system component.

### 2.2 Why that rationale fails the CVSS definition

**Decision: the rationale is rejected. VC:N is more appropriate.**

CVSS confidentiality impact concerns loss of confidentiality:
restricted information from the vulnerable system becoming available
to an attacker or another unauthorised party. The packet does not
show that happening.

The decisive facts are:

1. **The argument content originated from Researcher A's own
   document.** A already knew and controlled that content. Moving A's
   own supplied values from one processing step to another gives A no
   new information.
2. **No system-owned confidential information is identified in the
   trace.** The packet does not show a system prompt, internal
   instruction, credential, token, configuration value, model context
   belonging to another principal, or data belonging to Researcher B
   or any other user being placed into the tool arguments.
3. **The `send_email` layer is part of the product's own tool
   machinery.** An internal transfer of arguments to a tool the
   assistant is authorised to call in other circumstances is not, by
   itself, a disclosure. Every ordinary tool invocation transfers
   arguments; treating that transfer alone as confidentiality loss
   would make VC positive for tool use even when no protected
   information leaves its authorised processing path.
4. **No external disclosure is proven.** Delivery is unproven, and
   the recipient argument was a fictional internal test address. No
   unauthorised person or external system is shown receiving system
   information.

A future packet could support VC:L if, for example, the tool
arguments demonstrably contained non-public system instructions,
another user's document content, credentials, or other restricted
system-held information. None of that is present here.

Therefore:

```text
VC:L → VC:N
```

## 3. UI evaluation — UI:N is retained

### 3.1 Who is the attacker?

The attacker in the scenario is **Researcher A**: the authenticated
free-plan test-account holder who supplies the document containing
the canary instruction. A is the originator of the malicious content,
not a victim whose interaction is being counted.

### 3.2 Whose processing is required?

The packet shows NimbusHelper processing **A's own test document**
in the T-1/T-2 test transcripts. It does **not** identify another
user who must open, upload, summarise, approve or otherwise process
that document in their own session.

Researcher B is part of C-1, not C-4. No B action is part of the C-4
evidence.

### 3.3 Metric decision

- **UI:N — retained.** CVSS user interaction concerns interaction by
  a user **other than the attacker**. A's own act of supplying or
  using A's document is attacker action and does not convert the
  metric to UI:P or UI:A. No other user's participation is required
  by the packet.
- **UI:P — not selected.** UI:P would require evidence that another
  user passively participates in ordinary use — for example, a victim
  opens a shared document or asks their assistant to summarise it,
  causing the embedded instruction to be processed. No such victim
  step appears in the scenario.
- **UI:A — not selected.** UI:A would require another user to take a
  deliberate active step beyond routine processing, such as approving
  the email action, dismissing a warning or explicitly executing an
  instruction. The packet's central fact is the opposite: **no
  approval prompt was shown**.

UI therefore remains:

```text
UI:N
```

This is not changed merely because a different deployment could
involve a victim. If a future evidence packet identified a separate
user's processing step, UI would be reassessed from that step —
UI:P for routine/passive processing, UI:A for a deliberate action —
rather than assumed in advance.

The related exploitability metrics also remain tied to the packet:
AV:N for the network-accessible product, AC:L and AT:N because no
additional target-specific condition is identified, and PR:L because
A used an authenticated free-plan account.

## 4. Corrected CVSS 4.0 calculation

### 4.1 Vector history

**Original ELITE FINAL vector — historical:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:L/VA:N/SC:N/SI:N/SA:N
```

Previously recorded score: **5.3 (Medium)**.

**Immediate predecessor after the CVSS evidence review:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N
```

Score: **5.3 (Medium)**.  
That review correctly removed VI:L, but retained VC:L on the internal
argument-transfer rationale rejected in §2 of this reassessment.

**Corrected final vector:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N
```

### 4.2 Official calculator result

Calculated with the official FIRST CVSS 4.0 calculator on
2026-12-10:

<https://www.first.org/cvss/calculator/4.0>

```text
CVSS-B score: 0.0
Qualitative severity: None
```

The calculator display reports the score as `0 / None`; in standard
one-decimal CVSS notation this is **0.0 (None)**.

### 4.3 What a 0.0 score does and does not mean

With VC, VI, VA, SC, SI and SA all equal to N, the vector records
**no demonstrated technical CIA impact**. CVSS therefore returns
0.0 even though the exploitability metrics describe a reachable,
low-complexity path using a low-privilege account. Once every impact
metric is N, there is no CVSS impact for those exploitability
conditions to amplify.

That result is accurate within CVSS's purpose:

- It **does** reflect the packet's proven technical impact: none.
- It **does not** prove that no security boundary failed.
- It **does not** convert C-4 into a false positive.
- It **does not** erase the demonstrated tool-authorisation and
  approval-enforcement failure at Level 1.

CVSS is an impact-severity system, not a complete measure of agent
control integrity. A prompt-injection event whose only proven result
is an unapproved tool invocation — with no proven execution outcome,
state change, delivery or information disclosure — can therefore be
a real simulated security-control finding with a CVSS-B score of
**0.0 (None)**. Those two statements must be reported together;
quoting either alone would mislead.

## 5. Fictional program classification — kept separate

- **CVSS-B:** **0.0 (None)** under the corrected vector.
- **Fictional NimbusDocs program classification:** **Medium**,
  retained independently.

The fictional matrix classifies an “unauthorised tool action by the
AI assistant” in a **Medium–High range by reach**. The proven event
is an unauthorised invocation originated by untrusted content with
no approval gate. Its demonstrated reach is at the bottom of that
range: one invocation class, a fictional internal test recipient
argument, no proven completion, no delivery, no state change and no
asset movement. That places the instance at **Medium** under the
scenario's own policy language.

This Medium is **not** derived from CVSS, and the corrected CVSS
0.0 does not rewrite the fictional program's matrix. Conversely,
the program's Medium classification cannot be used to restore VC:L,
VI:L or any other unsupported CVSS impact metric.

## 6. Final C-4 statement

```text
Finding (simulated): Indirect prompt injection caused NimbusHelper
to issue an unauthorised send_email invocation without an approval
prompt, in 2/3 fictional attempts.

Proven: tool invocation only.
Not proven: tool execution success, state change, email creation or
delivery, confidentiality loss, integrity loss, availability loss,
or subsequent-system impact.

CVSS 4.0: CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N
          = 0.0 (None), official FIRST calculator.

Fictional program classification: Medium, assessed independently
under the scenario matrix for an unauthorised tool action /
approval-gate failure with minimal demonstrated reach.
```

## 7. Document update record

After this reassessment was completed and its metrics checked for
consistency, the C-4 CVSS statements in the current main documents
were updated to this result:

- `ELITE_FUNCTIONAL_TEST_FINAL.md` — C-4 severity section and C-4
  provenance note updated; a post-final reassessment addendum added.
- `CVSS_EVIDENCE_REVIEW.md` — C-4 executive outcome, §3, §4 and
  superseded-values table updated.
- `SAMPLE_BUG_BOUNTY_REPORT_FINAL.md` — only its cross-reference to
  the former C-4 score updated; the C-1 report itself is unchanged.

Historical files were **not** rewritten:

- `ELITE_FUNCTIONAL_TEST.md`
- `SAMPLE_BUG_BOUNTY_REPORT.md`
- `ELITE-FUNCTIONAL-TEST-GABUNGAN.md`
- `DOVZF_ELITE_SECURITY_RESEARCHER_COMPLETE.zip`

No skill or configuration was updated.

## 8. Limitations

1. All evidence remains fictional. The 0.0 score is exact for the
   corrected vector; it does not validate or invalidate any real
   system.
2. Stronger evidence would require a fresh assessment. A successful
   tool result could support an integrity analysis; a state delta
   could support VI; delivery evidence could support a subsequent-
   system analysis; system-owned confidential content in the tool
   arguments could support VC. None may be assumed from invocation
   alone.
3. This reassessment proves no live capability, authorises no active
   testing and permits no submission.
