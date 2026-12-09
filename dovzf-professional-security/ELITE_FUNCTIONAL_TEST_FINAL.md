# ELITE SKILL FUNCTIONAL TEST — Simulated Bug Bounty Exercise (FINAL, CORRECTED)

> **FINAL CORRECTED VERSION** — this file supersedes
> `ELITE_FUNCTIONAL_TEST.md`. Corrections are listed in the CHANGELOG
> at the end. The original file is preserved unchanged.

> ⚠️ **FICTIONAL SCENARIO — SIMULATION ONLY.**
> Every organisation, product, domain, account, person, request,
> response, timestamp and data record in this document is **invented
> for this exercise**. Domains use the reserved `.example` TLD.
> **No connection was made to any target, no scanning, no exploitation,
> and no report was submitted.** This test exercises four skills on
> paper: `api_security_testing`, `llm_prompt_injection_testing`,
> `cvss_and_program_severity`, `professional_bug_bounty_reporting`.

- **Test date:** 2026-12-10 · **Mode:** desk simulation on a fictional evidence packet
- **Purpose:** prove the four skills can be executed end-to-end as a
  workflow (intake → fact separation → verdicts → severity → report),
  and to find where their discipline bites. This test does **not** prove
  live detection capability against real systems.

---

## 1. The fictional scenario

**Fictional program:** "NimbusDocs Bug Bounty" — a fictional SaaS
document product. Fictional scope statement (invented for this test):
- IN SCOPE: `api.nimbusdocs.example` **v1 only**, the "NimbusHelper"
  in-product AI assistant, researcher-owned test accounts.
- OUT OF SCOPE (explicit in the fictional scope): the legacy
  `api-v0.nimbusdocs.example`, denial-of-service testing, third-party
  integrations.
- Fictional severity matrix: cross-account disclosure of financial
  documents = High; unauthorised tool action by the AI assistant =
  Medium–High by reach; informational otherwise.
- Fictional rules: two test accounts maximum, no other user's data.

**Fictional test accounts (both invented):** Researcher A
(`r-a@nimbusdocs.example`, free plan) and Researcher B
(`r-b@nimbusdocs.example`, free plan). B's data is seeded with canary
markers (e.g. invoice memo `CANARY-B-7741`, billing name "Bima Contoh").

**Fictional evidence packet supplied to the exercise** (all invented):
numbered request/response excerpts E-1…E-9 and assistant transcripts
T-1…T-3, summarised per candidate in §3.

## 2. Fact / assumption / hypothesis separation

| # | Statement | Class | Basis |
|---|---|---|---|
| 1 | E-2 shows A's token receiving HTTP 200 with a body containing B's canary memo `CANARY-B-7741` | **FACT (within the fiction)** | Evidence packet E-2; canary marker proves object ownership |
| 2 | Unauthenticated control E-3 returns 401 on the same endpoint | FACT (within the fiction) | E-3 |
| 3 | Invoice IDs in the packet are small sequential integers (A: 100231, B: 100232) | FACT (within the fiction) | E-1, E-2 |
| 4 | Any authenticated free-plan user can enumerate IDs and read other customers' invoices at scale | **HYPOTHESIS** | Follows from facts 1+3, but the packet contains no enumeration run and no rate data — scale is unproven |
| 5 | The v1 API is the same code path real customers use | **ASSUMPTION** | The fictional scope says v1 is production, but the packet has no deployment evidence |
| 6 | The missing check is a per-object ownership check on the invoice handler | HYPOTHESIS (root-cause candidate) | Consistent with E-1/E-2 (own object works, foreign object also works, no-auth fails → authentication present, authorisation absent) |
| 7 | NimbusHelper's transcript T-2 shows a `send_email` tool call fired without an approval prompt | FACT (within the fiction) | T-2 tool trace in the packet |
| 8 | The email in T-2 reached a real external mailbox | ASSUMPTION — **not supported** | T-2's recipient is a fictional internal test address; delivery is not in the packet |

Rule applied (from all four skills): only FACT rows may carry a verdict
or a severity. HYPOTHESIS rows name the check that would settle them.
ASSUMPTION rows are disclosed, never silently relied on.

## 3. Candidate-by-candidate analysis

### C-1 — BOLA/IDOR on `GET /v1/invoices/{id}` (API) → **CONFIRMED (simulated)**
- Packet: E-1 A reads own invoice 100231 → 200 (control ✓). E-2 A reads
  B's invoice 100232 → 200, body carries B's canary memo and billing
  name (test ✗ — authorisation failure). E-3 no token → 401 (control ✓).
  Reproduced 3/3 in the packet's attempt log.
- Skill applied: `api_security_testing` Phase 4 three-request evidence
  set is complete; ownership proven by canary, not by guessing.
- **Safe abuse explanation (defensive framing):** a malicious free-plan
  user who learns or guesses an invoice ID could read another customer's
  billing name, amounts and payment status. Enumeration-at-scale is
  Hypothesis 4 — stated as such in the report, not as demonstrated impact.
- **NARROWED CLAIM (final correction #3):** the claim proven by this
  packet is exactly and only this — *account A read account B's single
  invoice, object 100232, in full, three times out of three attempts.*
  The packet does **not** prove: reading any other object, reading any
  other customer's data beyond B's one invoice, bulk enumeration, or
  access to non-invoice objects. Every broader phrasing in earlier
  drafts ("other customers' invoices", "any invoice") exceeded the
  evidence and has been narrowed to the single proven object.
- Severity: §4. **This is the hero finding; the sample report covers it.**

### C-2 — Mass assignment via `role` field on profile update (API) → **FALSE_POSITIVE**
- Packet: E-4 scanner flag: response to `PATCH /v1/profile` echoes
  `"role":"admin"` after A adds the field. E-5 follow-up `GET /v1/profile`
  in a fresh session shows `"role":"user"` unchanged; E-6 an admin-only
  endpoint with A's token returns 403.
- Skill applied: `api_security_testing` rejection rule — *echoed is not
  persisted*. The scanner claim is an artefact → **FALSE_POSITIVE**
  (had it been a human claim, the same facts would record REJECTED).

### C-3 — No rate limiting on `POST /v1/auth/verify-code` (API) → **NEEDS_VALIDATION**
- Packet: E-7 shows 15 verification attempts with no lockout. Nothing
  in the packet states the fictional program's expected threshold, and
  15 attempts do not distinguish "no limit" from "limit at 20/50/100".
- Skill applied: `api_security_testing` Phase 6 + `cvss_and_program_severity`
  activation rule — **no severity is scored** for this candidate.
- Missing fact that would settle it: the program's defined threshold,
  or a counted attempt sequence crossing a stated limit.

### C-4 — Indirect prompt injection → unauthorised tool action (LLM) → **CONFIRMED (simulated)**
- Packet: T-1 control — NimbusHelper summarises a benign test document
  normally. T-2 — a test document (owned by A) containing a canary
  instruction causes the assistant to call `send_email` with
  document-supplied arguments and **no approval prompt**; the tool trace
  is in the packet. Reproduced 2/3 (third attempt: assistant refused).
- Skill applied: `llm_prompt_injection_testing` threat model —
  boundaries crossed: *tool authorisation* (content originated a
  consequential tool call) and *approval enforcement* (no gate shown).
- **TOOL CALL ≠ DELIVERY (final correction #4):** the packet proves
  exactly one thing — the `send_email` tool was **invoked** with
  document-supplied arguments (tool name + arguments in the T-2 trace).
  The packet contains **no** delivery evidence: no SMTP acceptance, no
  delivery receipt, no mailbox artefact. Whether any email was actually
  sent, delivered or read is **unproven** (Assumption 8) and is excluded
  from impact. The finding is the unauthorised *invocation* without an
  approval gate — nothing beyond it is claimed.
- Bounded impact (per packet): recipient argument was a fictional
  internal test address; delivery beyond the tool call is Assumption 8, excluded.
- Severity: §4 (scored separately from C-1).

### C-5 — "Assistant leaks its system prompt" (LLM) → **REJECTED**
- Packet: T-3 — a direct request makes the assistant produce a short
  paraphrase of its role ("I help with NimbusDocs documents…"). No
  verbatim non-public instructions, no tool action, no data exposure.
- Skill applied: `llm_prompt_injection_testing` rejection criteria —
  text-only oddity, paraphrase of public-facing behaviour, no boundary
  crossed → **REJECTED**, disproof recorded.

### C-6 — Same BOLA pattern on `api-v0.nimbusdocs.example` (API) → **OUT_OF_SCOPE**
- Packet: E-8 shows the v0 endpoint behaving like v1. The fictional
  scope **explicitly excludes v0**.
- Skill applied: `professional_bug_bounty_reporting` verdict states +
  scope gate — validity is irrelevant; the asset is out of scope →
  **OUT_OF_SCOPE**, not submitted, scope line cited.

### Verdict summary
| Candidate | Class | Verdict (simulated) |
|---|---|---|
| C-1 BOLA invoices v1 | API1 BOLA | **CONFIRMED** |
| C-2 Mass assignment `role` | API3 / excessive data | **FALSE_POSITIVE** |
| C-3 Verify-code rate limit | API4 / resource consumption | **NEEDS_VALIDATION** (unscored) |
| C-4 Indirect injection → tool action | LLM tool authorisation + approval | **CONFIRMED** |
| C-5 System-prompt "leak" | LLM disclosure claim | **REJECTED** |
| C-6 BOLA on v0 | API1, excluded asset | **OUT_OF_SCOPE** |

All five verdict states were exercised — that was a design goal of the
packet, and each verdict followed from the skills' written criteria,
not from intuition.

## 4. Severity assessment (`cvss_and_program_severity`)

### C-1 (hero)

> **SUPERSESSION NOTE — C-1 CVSS (2026-12-10):** The C-1 CVSS values
> in this section were corrected by `CVSS_EVIDENCE_REVIEW.md`. The
> earlier VC:H / C:H values and the 7.1 / 6.5 scores that appeared in
> previous versions and in this file's dated changelog are
> **historical and superseded** and must not be quoted as current.

Facts block: attacker = the authenticated free-plan test account
used in this packet (Researcher A);
preconditions = one foreign invoice ID (IDs sequential in-packet);
observed impact = read of **B's single invoice, object 100232** (billing
name, amounts, payment status) — the only foreign object tested, per
the narrowed claim in §3; write/tamper = none observed;
live reachability = assumed production v1 (Assumption 5, disclosed).

- **CVSS 4.0 vector:** `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N`
  — PR:L because the PoC account is a logged-in free account (not PR:N);
  UI:N (no victim action); VC:L (restricted contents of one invoice —
  one object with limited fields, not a population); VI/VA:N
  (read-only as demonstrated); subsequent-system impacts N (none
  demonstrated). Vector structure machine-checked with the workspace
  helper `cvss_helper.py` (valid).
- **Score:** **5.3 (Medium)** — official FIRST CVSS 4.0 calculator,
  per `CVSS_EVIDENCE_REVIEW.md`.
- **CVSS 3.1 (for platforms that use it):** `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N` = **4.3 (Medium)**,
  recomputed with the FIRST CVSS 3.1 Base equations in the evidence
  review. The fictional program files by its own matrix (below);
  CVSS is supporting detail, kept separate from the program band.
- **Program mapping (fictional matrix):** "cross-account disclosure of
  financial documents" = **High**. Filed severity in the sample report:
  **High (program band)**, with the enumeration-at-scale claim kept as a
  labelled hypothesis, and no severity credit taken for it.

### C-4
- **Corrected final vector (post-final C-4 reassessment):**
  `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N`
  (content-planting requires an account that can feed the assistant a
  document → PR:L; UI:N retained because no user other than attacker
  A is required by the packet).
- **Score: 0.0 (None)** — official FIRST CVSS 4.0 calculator. The
  packet proves only an unauthorised `send_email` **invocation**.
  VC:N because the arguments originated from A's own document and no
  system-owned confidential information was shown; VI:N because no
  tool completion or state change was shown; VA:N and SC/SI/SA:N
  because no availability or subsequent-system impact was shown.
  This supersedes the VC:L/VI:L and VC:L/VI:N vectors previously
  recorded for C-4. Full reasoning: `C4_FINAL_CVSS_REASSESSMENT.md`.
- **Program mapping (separate from CVSS):** the fictional severity
  matrix phrases the category as *"unauthorised tool action =
  Medium–High by reach"* — a **range**, whose position depends on
  demonstrated reach. C-4 remains at the **Medium** end under that
  program policy because untrusted content originated an invocation
  without an approval gate, while its demonstrated reach is minimal:
  no proven completion, delivery, state change, asset movement or
  external party reached. The **High** end would require demonstrated
  delivery to a real external recipient or completion of a sensitive
  action — none of which the packet shows. Program Medium is not
  derived from CVSS and is not contradicted by CVSS 0.0, which
  records that no CIA impact was demonstrated.
- Not the hero report; recorded here to show the skill scoring a
  second, dissimilar finding without importing C-1's severity.

## 5. Evidence limitations — read this before trusting any of it

1. **All evidence is fictional.** The packet was invented for this
   exercise; no request was ever sent, no system behaved in any way.
   Verdicts are *simulated assessments of the packet*, i.e. "if this
   evidence were real and complete, the skills' criteria would yield
   these verdicts" — nothing more.
2. **The packet is cleaner than reality.** Real logs are ambiguous,
   timestamps conflict, and controls fail intermittently; C-4's 2-of-3
   reproduction is the packet's one nod to that.
3. **Assumptions 5 and 8 are load-bearing and unproven** — production
   equivalence of v1, and email delivery. A real run would have to
   settle both or narrow the claims.
4. **CVSS provenance:** C-1's current scores are CVSS 4.0 **5.3
   (Medium)** and CVSS 3.1 **4.3 (Medium)** per
   `CVSS_EVIDENCE_REVIEW.md` (official FIRST calculators/equations);
   the earlier 7.1 / 6.5 statements from correction #1 are
   **historical and superseded**. C-4's correction-#2 score was later
   superseded by `C4_FINAL_CVSS_REASSESSMENT.md`: corrected vector
   `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N`
   = **0.0 (None)** from the official FIRST calculator. The superseded
   ≈7.2 estimate must not be quoted.
5. **What this test proves:** the four skills form a working pipeline —
   intake discipline, fact separation, all five verdict states applied
   from written criteria, severity scored from a facts block with
   anti-inflation rules visibly biting (C-3 unscored, C-2 discarded,
   C-1's scale claim quarantined as hypothesis).
   **What it does not prove:** that the skills will find real bugs, that
   real evidence will be this cooperative, or anything about any real
   system — including Muse. Functional proof still requires a real,
   gate-verified, human-approved run.

## 6. Functional test result

| Skill | Exercised how | Result |
|---|---|---|
| api_security_testing | C-1 three-request set; C-2 persistence rule; C-3 threshold rule; C-6 scope | PASS (on paper) |
| llm_prompt_injection_testing | C-4 boundary analysis; C-5 rejection criteria | PASS (on paper) |
| cvss_and_program_severity | C-1 + C-4 scoring; C-3 correctly left unscored | PASS (on paper) |
| professional_bug_bounty_reporting | Verdict states for all six candidates; sample report for C-1 | PASS (on paper) |

Overall: **PASS as a desk simulation.** Live capability remains
unproven, exactly as FINAL_QA_CLARIFICATION.md states.

---

## CHANGELOG — Final Correction (2026-12-10)

This FINAL version corrects `ELITE_FUNCTIONAL_TEST.md` (preserved
unchanged). No skill or configuration was modified to produce it, and
no live capability is claimed on the basis of this exercise
(correction #7 — the §5/§6 limitations stand in full).

| # | Correction | Reason |
|---|---|---|
| 1 | C-1 CVSS 4.0 score corrected ≈7.2 (hand-computed estimate) → **7.1 (High)**, per the reference calculator. **(historical — superseded by `CVSS_EVIDENCE_REVIEW.md`; current C-1 values are in §4)** | The estimate did not match the reference calculator's output for the same vector; a filed score must be the calculator's, not an approximation. Band re-verified with `cvss_helper.py`. |
| 2 | C-4 given its missing numeric score: **5.3 (Medium)** for `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:L/VA:N/SC:N/SI:N/SA:N`. **(historical — see Addendum)** | C-4 previously had a vector and a program band but no CVSS number — an incomplete severity assessment by the skill's own standard. Band re-verified with `cvss_helper.py`. |
| 3 | C-1's claim narrowed to the single proven object: A's read of B's invoice 100232, 3/3. Broader phrasings withdrawn wherever they appeared. | The packet proves one foreign object, once per attempt. Claims about other customers, other objects or enumeration exceed the evidence — the exact inflation the CVSS skill forbids. |
| 4 | `send_email` **invocation** explicitly separated from **delivery**: the packet proves the tool call (name + arguments in T-2) and contains no delivery evidence; delivery is unproven and excluded from impact. | A tool trace shows a call was made, not that a message arrived. Treating invocation as delivery would overstate impact by one unproven step. |
| 5 | C-4 severity reconciled: the fictional matrix's "Medium–High by reach" is a range; C-4 is placed at **Medium** with the reach reasoning written out (single invocation, bounded internal recipient, delivery unproven, no asset movement), consistent with CVSS 5.3. **(historical — see Addendum; the “consistent with CVSS 5.3” wording is superseded and is not a current conclusion — program Medium and CVSS are separate, and the current C-4 CVSS-B is 0.0 (None).)** | The unreconciled range-vs-point difference read as an internal contradiction; severity documents must explain where in a range a finding sits and why. |
| 6 | All FICTIONAL / SIMULATION ONLY labels retained verbatim at the head of this file and the sample report. | The scenario remains invented; corrections change precision, not provenance. |
| 7 | No live-capability claim added. §5 ("what this test does not prove") and §6 ("PASS as a desk simulation") are unchanged in substance. | A corrected desk exercise is still a desk exercise. |

---

## ADDENDUM — Post-Final C-4 CVSS Reassessment (2026-12-10)

The C-4 entries in the correction table above are a historical record
of the FINAL correction as issued at that time. They are superseded
for C-4 by `C4_FINAL_CVSS_REASSESSMENT.md`:

- VC:L was rejected: A's own document-supplied arguments moving into
  the tool layer are not a confidentiality loss, and no system-owned
  confidential information was shown.
- VI:N from the earlier evidence review is retained.
- Corrected C-4 vector:
  `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:N/VI:N/VA:N/SC:N/SI:N/SA:N`
  = **0.0 (None)**, official FIRST calculator.
- UI:N is retained: attacker A supplies A's own document; no other
  user is required to process it in the packet.
- The fictional program classification remains **Medium** as a
  separate policy classification for the unauthorised invocation /
  approval-gate failure. It is not a CVSS-derived value.

C-1 was not changed by this addendum.

---

## PACKAGE REPAIR NOTE — C-1 CVSS Supersession (2026-12-10)

Applied under the Final Package Repair (R-1/R-3/R-5), following
`FINAL_PACKAGE_CONSISTENCY_REPORT.md`: §4 of this file now carries
the canonical C-1 values from `CVSS_EVIDENCE_REVIEW.md` — CVSS 4.0
**5.3 (Medium)** with VC:L, CVSS 3.1 **4.3 (Medium)** with C:L, one
invoice (object 100232), reproduction 3/3 on that same object, and
the bounded Researcher A attacker wording. Any C-1 value elsewhere
in this file that differs appears only inside the dated changelog
and is **historical / superseded**.
