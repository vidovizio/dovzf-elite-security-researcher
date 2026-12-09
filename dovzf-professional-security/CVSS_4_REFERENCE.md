# CVSS 4.0 Reference and Scoring Worksheet

Companion to the `cvss_and_program_severity` skill. This document is a
reference and worksheet — it does not replace the official FIRST CVSS
4.0 calculator, and any score produced with this package must state its
method (official calculator vs hand-computed estimate).

## Base metric groups (CVSS 4.0)
**Exploitability:** Attack Vector (AV: N/A/L/P), Attack Complexity
(AC: L/H), Attack Requirements (AT: N/P), Privileges Required
(PR: N/L/H), User Interaction (UI: N/P/A).
**Vulnerable system impact:** VC, VI, VA (each N/L/H).
**Subsequent system impact:** SC, SI, SA (each N/L/H).
Vector format: `CVSS:4.0/AV:_/AC:_/AT:_/PR:_/UI:_/VC:_/VI:_/VA:_/SC:_/SI:_/SA:_`
Qualitative bands: 0.0 None · 0.1–3.9 Low · 4.0–6.9 Medium ·
7.0–8.9 High · 9.0–10.0 Critical.

## Metric selection discipline (from the skill)
- PR is what the **attacker's PoC account** needed — a free self-registered
  account is PR:L, an unauthenticated endpoint is PR:N.
- UI:P = victim passive participation (visit/open); UI:A = active
  (click/approve/run). An approval grant is UI:A.
- AC:H when success depends on conditions beyond attacker control;
  AT:P when a specific deployment precondition must be present.
- Subsequent-system impacts only when demonstrated or directly entailed
  by the demonstrated primitive.
- Score the conservative value when a fact is unresolved — or do not
  score at all: `needs_validation` candidates are never scored.

## Scoring worksheet (copy per finding)
```
Finding title:
Facts block (attacker position / preconditions / observed impact / live reachability):
AV: _ because _
AC: _ because _
AT: _ because _
PR: _ because _
UI: _ because _
VC/VI/VA: _/_/_ because _
SC/SI/SA: _/_/_ because _
Vector: CVSS:4.0/...
Score + band: ___ (method: official calculator / hand-computed)
CVSS 3.1 (if platform requires): vector ___ score ___
Program mapping: <program> band = ___, listed impact demonstrated: ___
Adjustments applied: unused-feature cap / bounded gain / self-impact / none — with reason
Confidence note: the fact that, if changed, would move this score: ___
```

## Program mapping reminders
- Cantina-style programs: severity is per-impact band with Low/Medium
  boundaries driven by demonstrated effect, not raw CVSS.
- Immunefi-style: impact-list membership governs; CVSS is supporting.
- Meta Bug Bounty (Muse): payout categories are impact-defined
  (fleetwide / specific-user / disclosure / secrets / own-agent
  privilege escalation / control bypass) — map the **demonstrated**
  category, per `meta_muse_security_research`.
- Where scales disagree, file under the program's band; mention CVSS
  as support. Never scale-shop.

## Helper
`cvss_helper.py` in this folder validates a vector string's structure
and maps a user-supplied numeric score to its qualitative band. It
intentionally does **not** reimplement the FIRST scoring formula —
numeric scores must come from the official calculator (or be labelled
hand-computed estimates in the worksheet).
