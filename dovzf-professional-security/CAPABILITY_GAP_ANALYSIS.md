# Capability Gap Analysis

Companion to `~/workspace/security-research-audit/` (the full audit).
This file covers only the gaps that affect the professional bounty
programme, with the decision each gap needs.

## Tool gaps (verified missing, 2026-12-10)
| Gap | Blocks | Workaround in force | Decision needed |
|---|---|---|---|
| Android toolchain (Java, apktool, jadx, adb, Frida) + emulator | All Android app testing | None — category closed; readiness doc written | User approval + a runtime host decision (this VM's RAM is not emulator-suitable) |
| Go, Rust, Java, Ruby, PHP, Deno runtimes | Building targets in those stacks; Anchor/Rust PoCs | Prebuilt binaries; source review; TS/Python PoCs | Install only when a chosen program needs it |
| Burp Suite / OWASP ZAP | Intercepting-proxy web/API workflow | Manual curl/Python request work (mandated by the skills anyway) | Optional; low priority |
| nmap / masscan / packet capture | Network-level recon | Out of scope for current program types | Install only if a program's scope needs it |
| sqlmap, Echidna, Aderyn | — | **Deliberate non-installs** (duplicate coverage; documented rationale) | None — do not revisit without new evidence |

## Environment gaps
- Katana and httpx (ProjectDiscovery) stall in this VM → stdlib
  fallbacks are the working path (documented in web_vuln_scanner).
- Nuclei startup ≈ 3 minutes in this VM → long timeouts are procedural.
- VM resources are small → heavy audits offload to the Prized
  grapefruit box (pin-verified), per existing practice.

## Account / access gaps (from the 2026-11-18 inventory; partly stale)
- HackerOne: no account → most web-program submissions blocked until
  the user registers personally.
- CodeHawks: not registered (free; user's own action).
- Meta Bug Bounty: Muse in scope, but the **report form gate is still
  unverified** — the single most important open item for the primary
  target. Needs the user's screenshot of the form after Facebook login.
- Cantina: account exists; memory records KYC completed 2026-12-09.

## Knowledge / process gaps — closed by this upgrade
- ~~No CVSS helper~~ → worksheet + validator helper created
  (full FIRST formula still external — by design, stated in the helper).
- ~~No API/LLM/cloud/reporting/discovery/Muse-specific skills~~ →
  seven skills created and QA-verified (SKILL_INSTALLATION_STATUS.md).
- Remaining: no dedicated Solana/Anchor skill (Rust gap above);
  a `solana_anchor_audit` proposal exists in the audit's
  RECOMMENDED_SKILLS.md and stays a proposal until the user approves it.

## Honest ceiling
With today's verified stack, the professional ceiling is: source and
smart-contract audits (strong), web/API/LLM/agent-surface testing with
owned test accounts (workable, manual-first), and disciplined reporting.
Android, network-infrastructure and large-scale automated testing are
outside today's ceiling and are labelled as such everywhere they appear.
