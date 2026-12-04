# 0010. API key permissions are read consistently

- **Status:** accepted, 2026-12-04. Fifth recorded exception to "never patch the application".

## Context

docassemble keeps a record for each API key, including the list of permissions chosen for it. The
code that writes and reads that list lives in `webapp/api/helpers.py` and `webapp/api/views.py`. In
1.10.16 it does not go through one field name everywhere.

## Decision

`image/patch-apikeys.py` makes one field, `permissions`, the list:

- a function, `stored_permissions`, is the only place that reads the list from a record. It takes
  `permissions` when the record has it, even when empty, and reads `limits` only when the record has
  no `permissions` at all, so records written earlier keep their meaning;
- the check made on each API request, the key descriptions returned by the API and the web edit form
  use that function;
- the web form for a new key writes `permissions`;
- an update through the API starts from the same function and leaves only `permissions` behind.

No stored record is rewritten at start-up. The build stops unless each expected upstream block is
found exactly once, or if either file names `limits` anywhere the patch did not account for.

## Consequences

- After this update, the permissions in force for a key are the ones its edit form shows. Check the
  selection on each key if an integration is refused.
- To be dropped when a released docassemble does the same. Reported to upstream.
