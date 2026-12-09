# Skill Installation Status

QA date: 2026-12-10. "Discovered" = returned by `muse.skill_search`
for a matching query in this session — the runtime evidence available
for loading. `include_in_prompt: true` = description listed in the
agent's prompt catalog (the same setting as the pre-existing
`security_audit`). Discovery/listing is **not** execution: a skill's
SKILL.md is read only when the skill is selected for a task, and no
skill overrides the human approval policy.

## The seven upgrade skills

| Skill | Files | YAML | include_in_prompt | Discovered by skill_search | Status |
|---|---|---|---|---|---|
| llm_prompt_injection_testing | SKILL.md (152 lines) + skill.yaml | Valid | true | Yes (2026-12-10, previous task) | Installed, discoverable |
| api_security_testing | SKILL.md (128) + skill.yaml | Valid | true | Yes | Installed, discoverable |
| cloud_vm_agent_security | SKILL.md (152) + skill.yaml | Valid | true | Yes | Installed, discoverable |
| cvss_and_program_severity | SKILL.md (117) + skill.yaml | Valid | true | Yes | Installed, discoverable |
| bounty_program_discovery | SKILL.md (99) + skill.yaml | Valid | true | Yes (2026-12-10, this task) | Installed, discoverable |
| meta_muse_security_research | SKILL.md (88) + skill.yaml | Valid | true | Yes | Installed, discoverable |
| professional_bug_bounty_reporting | SKILL.md (89) + skill.yaml | Valid | true | Yes | Installed, discoverable |

The first four were created in the preceding task (2026-12-10 00:23–00:24)
and were **not modified** by this upgrade task, per its constraints;
their content already covers this task's Part 2 requirements for
Skills 1–4 (the CVSS scoring worksheet + helper requested there live in
this documentation folder: CVSS_4_REFERENCE.md + cvss_helper.py, helper
smoke-tested 2026-12-10: valid vector accepted, incomplete vector rejected).

## Pre-existing security skills (unchanged)
| Skill | Role | include_in_prompt |
|---|---|---|
| security_audit | Source/smart-contract audit (Cloudflare method) | true |
| web_vuln_scanner | Web scanning pipeline (SKILL.md + scripts, no skill.yaml — surfaced via the runtime's skill list) | n/a |
| bounty_gate_verification | Gate + form identity | false (managed/learned) |
| verify_live_state_before_claiming | Live-state verification discipline | false (managed/learned) |

## QA results (2026-12-10, this task)
- All 17 `skill.yaml` files under `~/workspace/custom-skills/` parse as
  valid YAML and contain name/title/description/category/include_in_prompt.
- Skill names: 17 YAML-named skills, all unique; 23 custom-skill
  directories total, all directory names unique → **no duplicates**.
- All 7 upgrade SKILL.md files start with an H1 title and follow the
  house structure (activation, prerequisites/gate, methodology, safety,
  evidence, false-positive rejection, reporting).
- Contradiction check: all 7 skills route gate → `bounty_gate_verification`,
  severity → `cvss_and_program_severity`, verdicts → the same 5 states,
  submission → explicit human approval. No skill grants itself authority
  the others deny.
- Tool-reference check: skills cite only tools verified in
  `~/workspace/security-research-audit/AVAILABLE_TOOLS.md`; the API skill
  explicitly states no Burp/ZAP is installed; the cloud/VM skill cites
  Muse docs as claims to verify.
- No existing skill, standing file (AGENTS/SOUL/IDENTITY/USER/MEMORY,
  system_prompt) or configuration was modified by this task.

## Skills requiring human approval before use
**All seven** require it before active testing; `professional_bug_bounty_reporting`
additionally requires it before submission. See HUMAN_APPROVAL_POLICY.md.

## Not activated / not applicable
- No skill is "always on": activation is per-task selection.
- Android testing: **no skill created** — deliberately, because the
  toolchain is missing (see ANDROID_TOOLCHAIN_READINESS.md). Creating a
  functional-looking Android skill without tools would be a false claim.
