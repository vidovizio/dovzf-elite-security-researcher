# CVSS 4.0 scoring and program severity mapping

Purpose: give every validated finding a defensible severity — a CVSS 4.0
assessment where the platform uses CVSS, and a faithful mapping to the
program's own severity bands where it does not. This skill scores
findings; it does not find them, and it never raises a severity beyond
what the evidence demonstrates.

## Activation conditions

Use this skill when:
- A candidate has been validated (verdict `confirmed`, or a web finding
  manually reproduced) by `security_audit`, `web_vuln_scanner`,
  `api_security_testing`, `llm_prompt_injection_testing` or
  `cloud_vm_agent_security`, and needs a severity for its report.
- The user asks what severity / CVSS score a described issue carries.

Do NOT score `needs_validation` candidates — an unresolved fact means
the metrics are not yet knowable. Record "unscored — pending validation"
instead. (House rule inherited from the security_audit wrapper.)

## Step 1 — Fix the facts before touching metrics

Write down, from evidence only:
- The vulnerable component and the attacker's position (network,
  adjacent, local, physical) and required privileges **as demonstrated**.
- The exact preconditions (roles, timing, capital, configuration,
  victim interaction) the PoC actually needed.
- The impact actually observed: what data, whose, how much; what
  integrity/availability effect, measured — not extrapolated.
- Reachability in production: is the flawed feature live, used, and
  reachable by the claimed attacker class today?

Any metric you cannot tie to one of these facts is a guess — resolve it
or score the conservative value and say why.

## Step 2 — CVSS 4.0 base metrics

Score each metric with its evidence note:

| Metric | Values | Guidance |
|---|---|---|
| Attack Vector (AV) | N / A / L / P | Network only if remotely exploitable as demonstrated. |
| Attack Complexity (AC) | L / H | H when success depends on conditions outside attacker control (specific config, race, target state) that the PoC itself had to arrange. |
| Attack Requirements (AT) | N / P | 4.0's split from AC: P when a specific deployment precondition must be present. |
| Privileges Required (PR) | N / L / H | The privileges the **attacker** needed in the PoC — a free self-registered account is L, not N. |
| User Interaction (UI) | N / P / A | P = a victim must participate passively (visit, open); A = active participation (click through, approve, run). An approval the victim must grant is UI:A — do not hide it. |
| Vulnerable system impacts (VC/VI/VA) | N / L / H | Confidentiality/Integrity/Availability **of the vulnerable system**, as observed. |
| Subsequent system impacts (SC/SI/SA) | N / L / H | Impacts on systems beyond the vulnerable one (e.g. a victim's wallet, a downstream service). Score only if demonstrated or directly entailed by the demonstrated primitive. |

- Produce the full vector string (e.g. `CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N`)
  and the numeric score from the official FIRST CVSS 4.0 calculator
  method. If the score is computed by hand, say so and show the metric
  choices — never present an estimated number as calculator output.
- Also record the CVSS 3.1 vector when the target platform still scores
  in 3.1 (many do); state which version each number belongs to.

## Step 3 — Environmental / program adjustment (where severity is won or lost honestly)

Apply, and write down, the adjustments this workspace has learned:
- **Unused feature cap:** if the flawed feature has no live usage
  (e.g. zero live orders/accounts using it), demonstrated impact is
  potential, not realised — map down accordingly (the Marginfi
  precedent: a real, PoC-confirmed flaw capped at Medium because no
  funds were at risk yet).
- **Bounded profit / bounded data:** if the PoC shows the gain is capped
  (a fixed tip, one record class, the attacker's own objects plus a
  defined foreign set), the band follows the bound, not the theory.
- **Self-impact is not impact:** effects limited to the attacker's own
  account/data score at the bottom or are informational.
- **Chained requirements:** every extra required bug or social step is
  a precondition — reflect it in AC/UI/PR, not in a footnote.

## Step 4 — Map to the program's own bands

Many programs do not pay on raw CVSS. For the target program record:
- The program's severity matrix / impact table entry this finding
  matches (quote the category, e.g. Cantina's per-finding Low/Medium/
  High/Critical bands, Immunefi-style impact lists, or a platform's
  P1–P5). 
- The payout-relevant fact: which listed impact was **demonstrated**.
- Where CVSS and the program band disagree, file under the program
  band and mention CVSS as supporting detail — never shop for whichever
  scale pays more.

## Worked mapping pattern (format to copy)

```
Finding: <title>
Facts: attacker = <role>; preconditions = <list>; observed impact = <measured>
CVSS 4.0: CVSS:4.0/<vector> = <score> (<qualitative band>) [calculator / hand-computed]
CVSS 3.1 (if needed): <vector> = <score>
Program mapping: <program> band = <band>, because <listed impact demonstrated>
Adjustments: <unused-feature cap / bounded gain / UI requirement — or "none">
Confidence: <what fact, if it changed, would move this score>
```

## False-severity rejection criteria — send it back when:
- PR is claimed N but the PoC used a logged-in account.
- UI is claimed N but a victim had to open/approve/visit anything.
- VC/VI is H based on data classes never actually accessed in the PoC.
- SC/SI claims a downstream impact that was inferred, not demonstrated.
- The score was produced for a `needs_validation` candidate.
- The band relies on "could be chained with…" speculation instead of
  an actual chain demonstrated end-to-end.
- The same facts score materially differently from a previous filed
  finding without the difference being explained.

## Reporting guidance
- The report carries: facts block, vector(s), score with its method,
  program-band mapping, and adjustments — in that order (template:
  `BUG_BOUNTY_REPORT_TEMPLATE.md` in the security-research-audit folder).
- If triage disagrees, the facts block is what gets defended; a score
  is an argument, not a measurement.
- Submission remains human-gated: severity is proposed by this skill,
  the user approves the filing.
