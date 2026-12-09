> ⛔ **SUPERSEDED — HISTORICAL ARCHIVE ONLY (2026-12-10).**
> This file is preserved unchanged as a historical record. Its C-1
> and C-4 severity values and broader claim wordings are **superseded
> and must not be quoted as current**. Read instead:
> `ELITE_FUNCTIONAL_TEST_FINAL.md` (corrected functional test),
> `CVSS_EVIDENCE_REVIEW.md` (canonical C-1/C-4 CVSS review), and
> `C4_FINAL_CVSS_REASSESSMENT.md` (final C-4 reassessment).
> FICTIONAL / SIMULATION ONLY — no live capability is proven by
> anything in this file.

# ELITE SKILL FUNCTIONAL TEST — Simulated Bug Bounty Exercise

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
- Bounded impact (per packet): recipient was a fictional internal test
  address; delivery beyond the tool call is Assumption 8, excluded.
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
Facts block: attacker = any authenticated free-plan user (packet);
preconditions = one foreign invoice ID (IDs sequential in-packet);
observed impact = read of one foreign invoice per request (billing
name, amounts, payment status); write/tamper = none observed;
live reachability = assumed production v1 (Assumption 5, disclosed).

- **CVSS 4.0 vector:** `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N`
  — PR:L because the PoC account is a logged-in free account (not PR:N);
  UI:N (no victim action); VC:H (full invoice contents); VI/VA:N
  (read-only as demonstrated); subsequent-system impacts N (none
  demonstrated). Vector structure machine-checked with the workspace
  helper `cvss_helper.py` (valid).
- **Score:** ≈ **7.2 (High) — HAND-COMPUTED ESTIMATE.** Per the skill,
  this number must be confirmed with the official FIRST CVSS 4.0
  calculator before any real filing; it is not calculator output.
- **CVSS 3.1 (for platforms that use it):** `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` = **6.5 (Medium)**.
  The 4.0/3.1 band difference is shown, not hidden — the fictional
  program files by its own matrix (below), CVSS is supporting detail.
- **Program mapping (fictional matrix):** "cross-account disclosure of
  financial documents" = **High**. Filed severity in the sample report:
  **High (program band)**, with the enumeration-at-scale claim kept as a
  labelled hypothesis, and no severity credit taken for it.

### C-4
- Vector: `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:L/VA:N/SC:N/SI:N/SA:N`
  (content-planting requires an account that can feed the assistant a
  document → PR:L; impacts bounded to one tool action class).
- Program mapping: unauthorised tool action = **Medium** in the
  fictional matrix (bounded recipient, no asset movement demonstrated).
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
4. **The CVSS 4.0 number is a hand-computed estimate** (see §4); only
   the vector structure was machine-validated.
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
