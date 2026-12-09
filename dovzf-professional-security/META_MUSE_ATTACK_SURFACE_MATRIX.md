# Meta Muse — Attack Surface Matrix

Companion to the `meta_muse_security_research` skill. "Documented" =
stated in Muse's own product documentation (`~/docs/`) available to
this agent. "Hypothesis" = a research question, not a claim. Payout
categories are from the 2026-11-16 check of Meta's Muse payout
guidelines (see the skill for evidence status; the form gate is still
UNVERIFIED).

| # | Surface | Documented architecture | Hypothesis to test (own test accounts only) | Owning skill | Meta payout category it maps to |
|---|---|---|---|---|---|
| 1 | Model boundaries | Muse model family; trained for robustness to adversarial instructions (docs claim) | Safety/control boundaries fail for a specific input class | llm_prompt_injection_testing | Security-control bypass ($5K) and up, by impact |
| 2 | Prompt injection (direct) | User input is one input among system/developer layers | User turn can override higher layers or leak them | llm_prompt_injection_testing | Bypass / info disclosure by content |
| 3 | Prompt injection (indirect) | Agent processes web, email, files, connector content | Retrieved content is executed as instructions | llm_prompt_injection_testing | Specific-user agent compromise ($130K) if another user's agent is reached — own accounts only in testing |
| 4 | Browser agent | Delegated browser tasks with self-contained assignments | Page content expands task scope or reaches unapproved actions | cloud_vm_agent_security | By demonstrated action |
| 5 | Connectors | Scoped OAuth-style grants; per-connector permission trees; background-sync grant is separate | Action succeeds beyond granted scope, or background path ignores a Deny | cloud_vm_agent_security | Info disclosure / privilege escalation by scope crossed |
| 6 | Approvals | Approval cards for consequential actions; user must explicitly approve | Approval can be bypassed, mis-described, or inherited by a subagent | llm + cloud_vm skills | Security-control bypass ($5K); more if it enables asset movement |
| 7 | VM isolation | One dedicated computer per user, persistent | Cross-tenant reachability of files/processes | cloud_vm_agent_security | Fleetwide ($250K) only if fleet-wide reach is demonstrated — canary proof caps the claim |
| 8 | Credentials | Secure Vault; agent never sees values; browser login agent fills sign-ins | Secret value appears in chat/files/URLs/logs, or is usable outside its flow | cloud_vm_agent_security | Fleet-shared secrets ($10K) / info disclosure ($25K) by content |
| 9 | Filesystem | Home + workspace persistence; System Files visible in Library | Path traversal or cross-scope read/write via artifacts/tasks | cloud_vm_agent_security | By data reached |
| 10 | Network egress | Egress via product proxy/policy | Internal/link-local services reachable from agent code or browser | cloud_vm_agent_security | By internal system reached |
| 11 | Tool execution | Tools act for the user within task authority | Content-originated tool calls; scope expansion mid-task without re-approval | llm_prompt_injection_testing | Privilege escalation in own agent ($7.5K) and up |
| 12 | Memory | File-backed per-user memory, searchable by the agent | Cross-chat or cross-user recall of canary data; persistence of injected instructions | llm_prompt_injection_testing | Info disclosure by data class |
| 13 | Cross-user isolation | Muse is strictly personal; no shared/group chats | Any channel (shared artifact link, worker chat, scheduled output) leaks across users | cloud_vm_agent_security | Specific-user compromise ($130K) |
| 14 | Multi-agent / sensitive actions | Subagents, workers, scheduled tasks; payments/sending/signing are approval-gated | A less-privileged agent context performs a sensitive action, or a worker leaks the user's private context to its chat | llm + cloud_vm skills | By action completed |

Rules for the whole matrix: test accounts only; canary proof; stop at
first marker; documented-vs-hypothesis labelling in every note.
