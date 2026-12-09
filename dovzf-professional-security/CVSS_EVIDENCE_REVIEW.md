# FINAL CVSS EVIDENCE REVIEW — ELITE Functional Test

> ⚠️ **FICTIONAL SCENARIO — SIMULATION ONLY.**
> NimbusDocs, both test accounts, every request, response, transcript,
> invoice and tool trace in this review are invented. Domains use the
> reserved `.example` TLD. **No target was contacted, no scanning or
> exploitation was performed, and no report was submitted.**
>
> This review examines only whether the CVSS metrics previously
> assigned to simulated candidates C-1 and C-4 are supported by the
> fictional evidence packet. It creates no live-capability claim.

- **Review date:** 2026-12-10 (Asia/Jakarta)
- **Documents reviewed:** `ELITE_FUNCTIONAL_TEST_FINAL.md` and
  `SAMPLE_BUG_BOUNTY_REPORT_FINAL.md`
- **Status of this review:** controlling correction record for the
  CVSS statements in those two documents. The earlier files were not
  edited during the original review, and no skill or configuration
  was changed. **C-4 update:** §3 and the C-4 entries in §4/§6 were
  subsequently updated to `C4_FINAL_CVSS_REASSESSMENT.md`; C-1 is
  unchanged.
- **CVSS 4.0 score method:** official FIRST CVSS 4.0 calculator.
- **CVSS 3.1 score method:** FIRST CVSS 3.1 Base equations.

## Executive outcome

| Candidate | Metric correction | CVSS outcome after review |
|---|---|---|
| C-1 — BOLA on one invoice | CVSS 4.0 **VC:H → VC:L**; CVSS 3.1 **C:H → C:L** | **CVSS 4.0: 5.3 Medium**; **CVSS 3.1: 4.3 Medium** |
| C-4 — indirect prompt injection causing a tool invocation | Final reassessment: CVSS 4.0 **VC:L → VC:N** and **VI:L → VI:N**; UI:N retained | **CVSS 4.0: 0.0 None** — no CIA impact is demonstrated; the fictional program classification remains Medium separately |

The fictional program severity matrix is assessed separately in §4.
A CVSS band and a program band are not interchangeable.

---

## 1. Evidence standard used

A metric may claim only the impact actually present in the packet:

- One demonstrated object proves that object, not a class-wide or
  database-wide effect.
- Repetition on the same object proves reliability for that object,
  not breadth across objects.
- A tool invocation proves that a call was issued with recorded
  arguments; without a success result, state delta or delivery record,
  it does not prove completion.
- A plausible extension may be recorded as a hypothesis, but it gets
  no CVSS impact credit.

## 2. C-1 — Cross-account invoice read

### 2.1 What the packet actually proves

The packet proves the following, and no more:

- Researcher A's authenticated free-plan test account read Researcher
  B's **single invoice, object 100232**, in full.
- The response contained B's billing name, invoice amount, payment
  status and the canary memo `CANARY-B-7741`.
- The same test succeeded **3 times out of 3 attempts on that same
  object 100232**. It was not performed on three different invoices.
- An unauthenticated control request was rejected with 401.

The packet does **not** prove access to another invoice, another
customer beyond B's one object, a complete invoice database,
enumeration at scale, credentials, payment-card data, or any write,
modification or deletion.

### 2.2 Attacker-class wording correction

**Superseded wording:**

> “any authenticated free-plan user”

That phrase generalises from two fictional test accounts to an entire
user class. The evidence supports only the exact configuration tested.

**Replacement wording:**

> “the authenticated free-plan test account used in this packet
> (Researcher A), reading the one invoice belonging to the second
> test account (Researcher B)”

For a shorter claim, use:

> “an authenticated free-plan account in the exact configuration
> tested”

CVSS **PR:L** remains appropriate because the demonstrated attacker
position was A's logged-in, self-registered free-plan account. PR:L
describes the privileges used in the test; it does not prove that
every free-plan account, tenant configuration or deployment behaves
identically.

### 2.3 Is VC:H / C:H supported?

**Decision: No.**

Under CVSS, a High confidentiality value requires either a total
loss of confidentiality or disclosure of information whose type and
amount produce a direct, serious impact. The packet instead shows a
bounded disclosure:

- exactly **one** invoice object;
- a limited field set — billing name, amount, payment status and memo;
- no password, authentication secret, payment instrument or other
  credential;
- no demonstrated access to the remaining invoice population.

“One invoice was returned in full” is not the same proposition as
“the vulnerable system's confidentiality impact is High.” The first
is proven; the second requires breadth or a particularly serious
data type that the packet does not establish.

**VC:L / C:L is the supported value.** It is not VC:N / C:N, because
restricted information belonging to another account was actually
disclosed. It is L because the demonstrated amount and type of
information were limited to that one invoice.

Sequential IDs remain only a reason to hypothesise broader exposure.
They do not convert the one proven disclosure into High impact.

### 2.4 CVSS 4.0 — old and new

**Old vector:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N
```

**Old score:** **7.1 — High**  
Previously recorded from the reference calculator for that vector.

**New vector:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N
```

**New score:** **5.3 — Medium**  
Calculated with the official FIRST CVSS 4.0 calculator on
2026-12-10 for exactly the vector above:
<https://www.first.org/cvss/calculator/4.0>

**Metric changed:** `VC:H → VC:L`.  
No other Base metric changes. AV:N, AC:L, AT:N, PR:L and UI:N remain
tied to the demonstrated remote request by A's authenticated account,
with no victim interaction. VI:N and VA:N remain correct because the
test was read-only. SC/SI/SA remain N because no subsequent-system
impact was demonstrated.

### 2.5 CVSS 3.1 — old and new

**Old vector:**

```text
CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N
```

**Old score:** **6.5 — Medium**

**New vector:**

```text
CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N
```

**New score:** **4.3 — Medium**

The new score was recomputed with the FIRST CVSS 3.1 Base equations
for Scope Unchanged. The same reasoning applies: C:L reflects some
restricted information from one object; C:H would require total
disclosure or a directly serious class of information not present in
the packet.

### 2.6 C-1 corrected severity statement

```text
CVSS 4.0: CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N
          = 5.3 (Medium), official FIRST calculator
CVSS 3.1: CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N
          = 4.3 (Medium), FIRST 3.1 Base equations
Proven impact: Researcher A's authenticated free-plan test account
read Researcher B's single invoice 100232, 3/3 attempts on that same
object. No broader object set was demonstrated.
```

The earlier C-1 values — VC:H, C:H, CVSS 4.0 **7.1**, and CVSS 3.1
**6.5** — are superseded for this evidence packet and must not be
quoted as the reviewed result.

---

## 3. C-4 — Prompt injection and `send_email` invocation

### 3.1 What the packet actually proves

The packet proves that, in **2 of 3** fictional attempts, a document
supplied through Researcher A's test account caused NimbusHelper to
issue a `send_email` tool invocation using document-supplied
arguments, without showing an approval prompt.

The trace proves an **invocation**. It does not prove:

- a successful tool result;
- a created, queued or sent email record;
- a change of state in the email system or another system;
- SMTP acceptance;
- delivery to, receipt by or reading by any mailbox;
- movement of money or another sensitive action.

### 3.2 Is VI:L defensible?

**Decision: No. VI:L must become VI:N.**

CVSS integrity impact requires a demonstrated loss of integrity —
for example, modification of data, creation or alteration of a
record, or another completed state-changing effect attributable to
the attack. An argument-bearing tool call, standing alone in this
packet, does not establish any of those outcomes.

Calling the invocation itself an integrity loss would assume the
very completion that the evidence omits. Under the evidence standard
in §1, the conservative and supportable value is therefore:

```text
VI:N
```

This correction does **not** erase the security finding. The packet
still supports a tool-authorisation and approval-enforcement failure:
untrusted document content originated a consequential tool invocation
without an approval gate. CVSS simply may not claim a completed
integrity effect that was not shown.

### 3.3 Final reassessment — VC:L is also rejected

**Superseded rationale:** this review originally retained VC:L
because document-derived arguments passed from the assistant context
into the `send_email` tool layer.

**Final decision: that rationale does not meet the CVSS definition
of confidentiality impact. VC:N is correct.**

- The arguments originated from Researcher A's own document; A
  already knew and controlled them, so their internal transfer gave
  A no new information.
- The packet identifies no system-owned confidential information in
  the arguments: no system prompt, internal instruction, credential,
  token, configuration, or another user's data.
- The email tool layer is part of the product's own tool machinery.
  Transferring arguments into an authorised tool interface is not by
  itself a disclosure; ordinary tool use would otherwise always
  create a confidentiality impact.
- No unauthorised external recipient is shown receiving system
  information, and delivery itself is unproven.

Accordingly, VC:N and SC:N. Full reasoning:
`C4_FINAL_CVSS_REASSESSMENT.md`.

### 3.4 UI:N — reviewed and retained

The attacker is Researcher A, who supplied A's own document. The
packet does not require Researcher B or any other user to open,
upload, summarise or approve processing of that document.

- **UI:N retained:** no interaction by a user other than the
  attacker is required.
- **UI:P not supported:** no separate victim passively processing
  the document in ordinary use is identified.
- **UI:A not supported:** no separate user must actively approve the
  action or dismiss a warning; the packet states that no approval
  prompt was shown.

### 3.5 CVSS 4.0 — vector history and final result

**Original ELITE FINAL vector — historical:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:L/VA:N/SC:N/SI:N/SA:N
```

Previously recorded score: **5.3 — Medium**.

**Intermediate vector after this review's original VI correction:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N
```

Score: **5.3 — Medium**. This vector is also superseded because
VC:L is not supported.

**Corrected final vector:**

```text
CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N
```

**Final score:** **0.0 — None**  
Calculated with the official FIRST CVSS 4.0 calculator on
2026-12-10 for exactly the vector above:
<https://www.first.org/cvss/calculator/4.0>

### 3.6 C-4 corrected severity statement

```text
CVSS 4.0: CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N
          = 0.0 (None), official FIRST calculator
Proven: untrusted document content caused an unauthorised
send_email invocation without an approval prompt, in 2/3 fictional
attempts.
Not proven: tool execution success, state change, email delivery,
confidentiality loss, integrity loss, availability loss or
subsequent-system impact.
```

A CVSS-B score of 0.0 means no CVSS-measurable CIA impact was
demonstrated. It does not erase the simulated tool-authorisation and
approval-enforcement failure; CVSS and the fictional program matrix
answer different questions, as separated in §4.

---

## 4. CVSS kept separate from the fictional program matrix

CVSS measures the technical severity represented by the selected
metrics. The fictional NimbusDocs matrix is a separate program-policy
classification. One must not be used to manufacture the other.

### C-1 program classification

- **CVSS result after review:** 4.0 = **5.3 Medium**; 3.1 = **4.3 Medium**.
- **Fictional program matrix:** **High**, unchanged as a policy
  classification, because the matrix entry supplied in the scenario
  is triggered by “cross-account disclosure of financial documents”
  and states no minimum number of records.
- These results answer different questions. The program's High label
  does not rehabilitate VC:H or C:H, and the CVSS Medium result does
  not rewrite the fictional program's own matrix.
- If the fictional program intended High only for multi-record or
  database-wide exposure, its matrix would need that condition stated
  expressly. No such condition appears in the packet.

### C-4 program classification

- **CVSS result after final reassessment:** **0.0 None**.
- **Fictional program matrix:** **Medium**, retained as a separate
  policy classification. The scenario matrix covers an “unauthorised
  tool action” across a Medium–High range by reach; the proven event
  is an unauthorised invocation with minimal demonstrated reach, no
  proven completion, delivery, state change or asset movement,
  placing this instance at Medium under the program's own language.
- The two results now visibly diverge — CVSS None versus program
  Medium — which is precisely why they must not be conflated. CVSS
  records no demonstrated CIA impact; the program matrix separately
  classifies the approval-gate / tool-authorisation failure.

## 5. Required wording wherever C-1 is summarised

Use this bounded formulation:

> Researcher A's authenticated free-plan test account read Researcher
> B's single invoice, object 100232, in full. The result reproduced
> **3/3 on that same object**. No other foreign object was tested or
> proven.

Do not replace it with claims about “any user,” “all customers,”
“three invoices,” enumeration, or database-wide access.

## 6. Superseded values — do not reuse

| Location in earlier FINAL documents | Superseded statement | Reviewed replacement |
|---|---|---|
| C-1 CVSS 4.0 | VC:H; score 7.1 High | VC:L; **5.3 Medium** |
| C-1 CVSS 3.1 | C:H; score 6.5 Medium | C:L; **4.3 Medium** |
| C-1 attacker wording | “any authenticated free-plan user” | “the authenticated free-plan test account used in this packet (Researcher A)” |
| C-1 reproduction wording | Any implication that 3/3 means three objects | **3/3 attempts on the same object 100232** |
| C-4 CVSS 4.0 | VC:L and VI:L in earlier 5.3 vectors | **VC:N and VI:N**; final vector `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N` scores **0.0 None** |

## 7. Limitations

1. Every fact evaluated here comes from an invented evidence packet.
   The calculator outputs are exact for the stated vectors, but exact
   arithmetic does not turn fictional evidence into a real finding.
2. A calculator validates neither the scenario nor the metric
   judgments. It scores the vector it is given; this review is the
   record of why the replacement metrics were selected.
3. If stronger evidence existed — additional foreign objects,
   sensitive data classes, a successful tool result, a state delta or
   a delivery record — the affected metrics would require a fresh
   review rather than automatic restoration of the old values.
4. This desk review proves no live research capability and authorises
   no testing or submission.
