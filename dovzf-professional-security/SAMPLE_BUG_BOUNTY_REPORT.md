> ⛔ **SUPERSEDED — HISTORICAL ARCHIVE ONLY (2026-12-10).**
> This file is preserved unchanged as a historical record. Its C-1
> severity values and broader claim wordings are **superseded and
> must not be quoted as current**. Read instead:
> `ELITE_FUNCTIONAL_TEST_FINAL.md` (corrected functional test),
> `CVSS_EVIDENCE_REVIEW.md` (canonical C-1/C-4 CVSS review), and
> `C4_FINAL_CVSS_REASSESSMENT.md` (final C-4 reassessment).
> FICTIONAL / SIMULATION ONLY — do not submit.

# SAMPLE Bug Bounty Report — FICTIONAL, DO NOT SUBMIT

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
Invoice API allows any authenticated user to read other customers' invoices via sequential IDs (BOLA)

## Executive summary
The v1 invoice endpoint of the fictional NimbusDocs API authenticates
the caller but does not verify that the requested invoice belongs to
them. Using a free-plan test account, the researcher read a second test
account's invoice in full — billing name, amounts and payment status —
by changing only the invoice ID in the URL. Unauthenticated requests
are correctly rejected, so the flaw is a missing per-object
authorisation check, not missing authentication.

## Severity
- **Program band (fictional matrix):** High — "cross-account disclosure
  of financial documents".
- **CVSS 4.0:** `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N`
  ≈ 7.2 (High) — **hand-computed estimate; to be confirmed with the
  official FIRST calculator before any real filing.**
- **CVSS 3.1:** `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N` = 6.5 (Medium).
- **Facts block:** attacker = authenticated free-plan user · privileges
  required = a self-registered account (PR:L) · user interaction = none ·
  preconditions = knowledge of one foreign invoice ID (IDs are
  sequential in the observed range) · observed impact = read-only
  disclosure of one invoice per request · live reachability = production
  v1 per the program scope (assumption, disclosed in the analysis file).

## Affected asset
- `GET https://api.nimbusdocs.example/v1/invoices/{id}` — in scope per
  the fictional scope statement ("api.nimbusdocs.example, v1 only").
- The legacy v0 host shows the same behaviour in the packet and is
  **excluded** — it is reported separately as OUT_OF_SCOPE and is not
  part of this report.

## Root-cause analysis
Authentication is enforced (no-token requests return 401), and the
own-object path works, but the handler returns any invoice whose ID is
supplied, without comparing the invoice's owner to the caller's
identity. Evidence E-1/E-2/E-3 (fictional packet): own object 200,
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
Any authenticated free-plan user can read any customer's invoice whose
ID they know or guess: billing name, amounts, payment status. Invoice
IDs observed are sequential, which would make enumeration practical;
**enumeration at scale was not performed in the packet and is stated
as a hypothesis, not demonstrated impact.** No write, modification or
deletion was demonstrated; no payment data beyond invoice-level fields
was observed.
Not demonstrated: bulk exfiltration, access to non-invoice objects,
any integrity or availability effect.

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
