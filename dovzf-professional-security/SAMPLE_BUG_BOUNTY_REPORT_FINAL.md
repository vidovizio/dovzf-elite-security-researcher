# SAMPLE Bug Bounty Report — FICTIONAL, DO NOT SUBMIT (FINAL, CORRECTED)

> **FINAL CORRECTED VERSION** — this file supersedes
> `SAMPLE_BUG_BOUNTY_REPORT.md`. Corrections are listed in the
> CHANGELOG at the end. The original file is preserved unchanged.

> ⚠️ **This is a sample report built entirely on a fictional scenario**
> (see ELITE_FUNCTIONAL_TEST.md). NimbusDocs does not exist; the domain
> is on the reserved `.example` TLD; every account, request, response
> and record below is invented. **It has not been and must not be
> submitted anywhere.** Its purpose is to demonstrate the
> `professional_bug_bounty_reporting` format on the simulated
> CONFIRMED candidate C-1.

---
**Program:** NimbusDocs Bug Bounty (FICTIONAL) · **Verdict:** CONFIRMED (simulated)
**Date prepared:** 2026-12-10 · **Gate re-verified:** n/a — fictional program

## Title
Invoice API allows an authenticated user to read another account's invoice by changing the object ID (BOLA)

## Executive summary
The v1 invoice endpoint of the fictional NimbusDocs API authenticates
the caller but does not verify that the requested invoice belongs to
them. Using a free-plan test account, the researcher read **one**
invoice belonging to a second test account — billing name, amounts and
payment status — by changing only the invoice ID in the URL. That
single cross-account read is the entirety of what was demonstrated;
no other object, customer or endpoint was shown to be affected.
Unauthenticated requests are correctly rejected, so the flaw is a
missing per-object authorisation check, not missing authentication.

## Severity
- **Program band (fictional matrix):** High — "cross-account disclosure
  of financial documents".
- **CVSS 4.0:** `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N`
  = **5.3 (Medium)** — official FIRST CVSS 4.0 calculator, per
  `CVSS_EVIDENCE_REVIEW.md`. (The VC:H / 7.1 values in the previous
  correction of this sample are **historical and superseded**.)
- **CVSS 3.1:** `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:N/A:N` = **4.3 (Medium)**
  — recomputed with the FIRST CVSS 3.1 Base equations in the evidence
  review. (The former C:H / 6.5 values are **historical and
  superseded**.)
- **Facts block:** attacker = the authenticated free-plan test account
  used in this packet (Researcher A) · privileges
  required = a self-registered account (PR:L) · user interaction = none ·
  preconditions = knowledge of one foreign invoice ID (IDs are
  sequential in the observed range) · observed impact = read-only
  disclosure of one invoice — object 100232, reproduced 3/3 on that
  same object · live reachability = production
  v1 per the program scope (assumption, disclosed in the analysis file).

## Affected asset
- `GET https://api.nimbusdocs.example/v1/invoices/{id}` — in scope per
  the fictional scope statement ("api.nimbusdocs.example, v1 only").
- The legacy v0 host shows the same behaviour in the packet and is
  **excluded** — it is reported separately as OUT_OF_SCOPE and is not
  part of this report.

## Root-cause analysis
Authentication is enforced (no-token requests return 401), and the
own-object path works. **Mechanism hypothesis (not demonstrated
impact):** the handler may return an invoice whose ID is supplied
without comparing the invoice's owner to the caller's identity; the
packet demonstrates this only for the single foreign object 100232.
Evidence E-1/E-2/E-3 (fictional packet): own object 200,
foreign object 200 with the foreign owner's canary data, no-auth 401.
The missing control is a server-side per-object ownership check on the
invoice read path. (Mechanism stated as the best-supported hypothesis
from black-box evidence; no source access in this scenario.)

## Proof of concept (minimal, reproducible — fictional packet)
Test accounts: Researcher A and Researcher B (both researcher-owned,
fictional). B's invoice 100232 carries canary memo `CANARY-B-7741`.

1. Control — A's token, A's invoice (expect 200, A's data):
   `GET /v1/invoices/100231` with `Authorization: Bearer <A>` → 200.
2. Test — A's token, **B's** invoice (expect 403/404; observed 200):
   `GET /v1/invoices/100232` with `Authorization: Bearer <A>` → 200,
   body contains B's billing name and memo `CANARY-B-7741`.
3. Control — no token, B's invoice (expect 401; observed 401):
   `GET /v1/invoices/100232` without credentials → 401.
Reproduced 3/3 in the packet. Tokens are referenced, never shown.

## Evidence
Fictional packet excerpts E-1, E-2, E-3 (requests, statuses, redacted
headers, canary-bearing response body), attempt log with timestamps,
and the independent-verifier note from the functional test. In a real
filing this section would carry the actual captured pairs — here every
item is invented and labelled as such.

## Impact
**Demonstrated (and the limit of this report's claim):** one
authenticated free-plan account read one invoice belonging to another
account — billing name, amounts, payment status — by changing the
object ID, reproduced 3/3 on that same single object.
**Plausible extension, NOT demonstrated:** because the two observed
invoice IDs are sequential, the same missing check would likely expose
other invoices to enumeration. That extension is a hypothesis: no
second foreign object was read in the packet, and no enumeration was
performed. It is recorded here for triage context and carries no
severity weight in this report.
Not demonstrated: any second foreign object, bulk exfiltration,
access to non-invoice objects, write/modification/deletion, any
integrity or availability effect.

## Duplicate / known-issue analysis
Fictional packet: the program's known-issues list (invented) covers a
v0 rate-limit issue and a profile-field XSS — neither matches this
endpoint or class. No prior audit in the packet covers the v1 invoice
authorisation path. In a real filing this section requires a dated
check of the live lists.

## Remediation
Enforce a server-side ownership check on every invoice read (and, by
audit, on every object-bearing v1 endpoint): the authenticated
principal must own the object or hold an explicit share grant;
otherwise return 404 (preferred, to avoid an existence oracle) or 403.
Add authorisation regression tests using two accounts for each
object-bearing route, and consider non-sequential public identifiers
as defence-in-depth — not as a substitute for the check.

## Disclosure notes
Discovered (in fiction) 2026-12-10 during a desk simulation. Testing
used only the two researcher-owned fictional accounts and canary data;
no third-party data was accessed; no real system was contacted.
**This sample must not be submitted.** A real finding of this class
would be filed only after live reproduction under a verified program
gate and explicit human approval, per the workspace approval policy.

---

## CHANGELOG — Final Correction (2026-12-10)

This FINAL version corrects `SAMPLE_BUG_BOUNTY_REPORT.md` (preserved
unchanged). It remains a **fictional sample — do not submit.**

| # | Correction | Reason |
|---|---|---|
| 1 | CVSS 4.0 score corrected ≈7.2 (hand-computed estimate) → **7.1 (High)**, per the reference calculator. **(historical — superseded by `CVSS_EVIDENCE_REVIEW.md`; current C-1 values are CVSS 4.0 5.3 Medium and CVSS 3.1 4.3 Medium, in the Severity section above)** | A filed score must be the reference calculator's output for the vector, not an approximation; the estimate is withdrawn wherever it appeared. |
| 3 | Claim narrowed throughout (title, summary, impact): the report now claims only the single proven cross-account read — account A's read of account B's one invoice, 3/3 on that object. "Other customers' invoices / any invoice" phrasings removed; enumeration is labelled an unproven hypothesis carrying no severity weight. | The fictional packet proves exactly one foreign object. Broader wording claimed more than the evidence held. |
| 6 | FICTIONAL / DO NOT SUBMIT labels retained verbatim. | Provenance unchanged by correction. |

Corrections #2, #4, #5 and #7 of the correction set concern the
analysis file (`ELITE_FUNCTIONAL_TEST_FINAL.md`): C-4's then-added
CVSS score, the send_email invocation-vs-delivery distinction, the
Medium–High matrix reconciliation, and the standing rule that this
desk exercise proves no live capability. They are recorded in that
file's CHANGELOG and apply to this package as a whole. **Later C-4
note:** the former C-4 CVSS score was superseded by
`C4_FINAL_CVSS_REASSESSMENT.md`; the corrected C-4 vector scores
**0.0 (None)**. This note does not change the C-1 report above.

**Package Repair Note — C-1 CVSS Supersession (2026-12-10):**
Applied under the Final Package Repair (R-2), following
`FINAL_PACKAGE_CONSISTENCY_REPORT.md`: the Severity and facts block
above now carry the canonical C-1 values from
`CVSS_EVIDENCE_REVIEW.md` — CVSS 4.0 **5.3 (Medium)** with VC:L,
CVSS 3.1 **4.3 (Medium)** with C:L, attacker = the authenticated
free-plan test account used in this packet (Researcher A), one
invoice (object 100232), reproduced 3/3 on that same object. The
program band **High** remains only as the fictional program matrix
classification, separate from CVSS.
