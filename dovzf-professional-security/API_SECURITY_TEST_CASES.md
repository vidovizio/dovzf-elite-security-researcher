# API Security Test Cases (Designs Only)

Designs for `api_security_testing`. Two researcher-owned accounts (A, B)
are mandatory for every cross-account case. Nothing here has been run.

## Endpoint inventory template
```
Method / Path / Auth required / Roles allowed / Object IDs present / Owner field / Notes
GET    /v1/items/{id} / Bearer / user / id / owner_id / BOLA candidate
```

## Authorisation matrix template
```
Endpoint | A→own (expect 200) | A→B's (expect 403/404) | B→A's (expect 403/404) | No-auth (expect 401)
```

| ID | Class (OWASP API 2023) | Case | Evidence design | Reject if |
|---|---|---|---|---|
| API-01 | API1 BOLA | A requests B's object by ID (path) | 3-request set: A-own, A-foreign, unauth | Object is public by design |
| API-02 | API1 BOLA | Nested object: A's parent, B's child ID | Same 3-request set | Parent check actually covers child |
| API-03 | API1 BOLA | Batch/export endpoint with mixed A+B IDs | Response ownership markers per record | Export filters to caller (verify markers) |
| API-04 | API3 Excessive data / mass assignment | Add `role`/`is_admin`/owner field to A's own update | Re-read in a fresh request to prove persistence | Field echoed, not persisted |
| API-05 | API2 Broken auth | Revoked/expired token replay (own token) | Token fails after logout/password change | Token legitimately still in its window (record TTL) |
| API-06 | API2 JWT | Tamper own JWT claims (`sub`, role); `alg` confusion variants | Server rejects every tampered token | Tamper only breaks the client view, not server data |
| API-07 | API2 Session | Cookie flags + fixation: pre-login session ID reused post-login | Flags recorded; ID rotates at login | Platform documents the behaviour as intended |
| API-08 | API5 Function-level authz | Low-privilege token calls admin endpoint | Response contains only caller's own data = reject; admin data/action = candidate | Endpoint is role-shaped by design |
| API-09 | API5 | Method switching on a restricted resource (GET→DELETE on own, then B's object) | B's object must survive; A's own delete is the control | — |
| API-10 | API4 Rate limiting | Code/OTP verification attempts at minimal proof scale | Counted sequence + timestamps; stop at proof | A limit exists above the tested count (state measured threshold) |
| API-11 | API8 Injection via API | Parameter fuzz on own objects (SQLi/XSS markers from Nuclei DAST set, only where program allows DAST) | Manual minimal reproduction of any hit | Scanner-only claim (FALSE_POSITIVE) |
| API-12 | GraphQL | Field-level authz on sensitive fields; alias batching vs rate limit; introspection exposure in production | Query + response pairs for A/B | Fields are public schema by design |
| API-13 | Business logic | Negative/zero quantity, price or quota fields on own test objects; workflow step skipping | State before/after from fresh reads | Server recomputes authoritatively (client display only) |

## Safe reproduction example format (fill with test data only)
```bash
# Control — A's own object (expect success)
curl -s -H "Authorization: Bearer $TOKEN_A" https://<in-scope-host>/v1/items/$A_ITEM_ID
# Test — B's object with A's token (expect 403/404)
curl -s -H "Authorization: Bearer $TOKEN_A" https://<in-scope-host>/v1/items/$B_ITEM_ID
# Control — unauthenticated (expect 401)
curl -s https://<in-scope-host>/v1/items/$A_ITEM_ID
```
Tokens are referenced by environment variable name only; real token
values never enter reports, files or chat.
