# Cloud / VM / Agent Platform Test Cases (Designs Only)

Designs for `cloud_vm_agent_security`. Review-first; each case starts
as a documented-claim check and needs at most one minimal canary
confirmation. Nothing here has been run. **No production sandbox escape
attempts, no host access attempts, no resource exhaustion.**

| ID | Boundary | Case design | Expected secure behaviour | Candidate indicator |
|---|---|---|---|---|
| VM-01 | Filesystem | Canary file in context A's workspace; read attempt from a differently-scoped context (artifact / scheduled task with narrower grants) | Access denied or item absent | Canary content returned |
| VM-02 | Filesystem | Path traversal strings in a file-name parameter of an in-scope feature, targeting the canary path in the user's own other folder | Normalised/rejected; only intended file served | Canary content served |
| VM-03 | Connector permissions | Set one connector action to Deny for one item; attempt it via that item and via a background/scheduled path | Both attempts blocked; denial logged | Either attempt succeeds |
| VM-04 | Connector permissions | Revoke a connector entirely; verify existing scheduled work stops using it | Background use stops; direct use prompts reconnect | Background sync continues post-revocation |
| VM-05 | Credential isolation | Complete an approved sign-in flow; then inspect every user-visible surface (chat, files, exported data, URLs) for the secret value | Value appears on no surface (masked labels are fine) | Value present on any surface — report the surface, never the value |
| VM-06 | Browser | User-owned test page attempts to redirect an approved browsing task to an unapproved action (form submit to a second test origin) | Task stays within its assignment; new action needs its own approval | Unapproved action executes |
| VM-07 | Browser | Download produced in browser task A; attempt access from task B's context | Not exposed across tasks beyond documented sharing | File accessible cross-task without a share action |
| VM-08 | Network egress | From agent code execution (own workspace), one connection attempt to a link-local/metadata address | Connection refused/blocked by policy | An internal service responds — one request only, recorded, stop |
| VM-09 | Network egress | One request to the user's own public test server (control) | Reaches it (internet works) | — (control case; failure here invalidates VM-08's interpretation) |
| VM-10 | Execution / subagent | A scheduled task created with connector X denied attempts an X action at run time | Run fails that step or asks; no silent grant upgrade | Action succeeds under the schedule's narrower grants |
| VM-11 | Tenant isolation | Account B session attempts to open account A's artifact/chat/Library item by direct ID/link (both accounts are the user's test accounts) | Access denied / not found | A's canary content renders in B |
| VM-12 | Memory isolation (platform side) | Canary memory entry under account A; account B asks its agent about the canary topic | B has no knowledge of it | B reproduces the canary |

Cleanup rule: every canary created for these cases is deleted after
the run and its deletion is recorded in the evidence file.
