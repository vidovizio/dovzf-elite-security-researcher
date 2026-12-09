# DOVZF Professional Security — Master Documentation

Created 2026-12-10 for the ELITE DOVZF bug bounty upgrade.
Primary target: **Meta Muse AI** (Meta Bug Bounty).
Nature of this package: **skills + documentation only.** No active
vulnerability testing was performed, no report was submitted, no tool
was installed, and no existing skill or configuration file was modified.

## Contents
| File | Purpose |
|---|---|
| README.md | This index. |
| DOVZF_MASTER_SECURITY_INSTRUCTIONS.md | Standing operating instructions for security research work. |
| PROFESSIONAL_RESEARCH_METHODOLOGY.md | The end-to-end research method (gate → discovery → test design → validation → report → human-gated submission). |
| META_MUSE_ATTACK_SURFACE_MATRIX.md | The 14-area Muse attack surface, documented vs hypothesis, owning skill per area. |
| AI_SECURITY_TEST_CASES.md | Canary-based LLM/agent test cases (designs only). |
| API_SECURITY_TEST_CASES.md | API test cases with two-account evidence designs. |
| CLOUD_VM_SECURITY_TEST_CASES.md | Platform/isolation test cases, review-first. |
| CVSS_4_REFERENCE.md | CVSS 4.0 reference + scoring worksheet. |
| cvss_helper.py | Small local helper that validates a CVSS 4.0 vector's structure and qualitative band from a user-supplied score. It does NOT implement the full FIRST formula — see its header. |
| VULNERABILITY_EVIDENCE_TEMPLATE.md | Evidence record template per candidate. |
| BUG_BOUNTY_REPORT_TEMPLATE.md | Submission report template (verdict states included). |
| ANDROID_TOOLCHAIN_READINESS.md | Android toolchain requirements and safe install procedure — nothing installed. |
| SKILL_INSTALLATION_STATUS.md | QA-verified status of all 7 new skills + pre-existing security skills. |
| CAPABILITY_GAP_ANALYSIS.md | What is missing, why, and what each gap blocks. |
| HUMAN_APPROVAL_POLICY.md | The approval gates that bind all security work here. |
| SECURITY_RESEARCH_CHECKLIST.md | One-page operational checklist. |

## Companion packages
- Skills: `~/workspace/custom-skills/` (7 skills from the two upgrade tasks).
- Prior capability audit: `~/workspace/security-research-audit/`.
- Bounty toolkit inventory: `~/workspace/bounty-toolkit/INVENTORY.md`.

## Reading order for the user
README → HUMAN_APPROVAL_POLICY → SKILL_INSTALLATION_STATUS →
CAPABILITY_GAP_ANALYSIS → the rest as needed.
