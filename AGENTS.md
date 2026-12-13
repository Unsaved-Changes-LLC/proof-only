# AGENTS.md - working in PROOF ONLY

## Ground truth

- `proof_only/models.py` is generated from the seed's `blueprint.db_schema`. Treat it as the schema.
- `SCHEMA` in that module is the authoritative table-to-column map. Do not invent columns.
- `tests/` is the contract. If a change breaks a test, the change is wrong until proven otherwise.

## Rules for an agent working here

1. Read `proof_only/models.py` and `tests/` before writing code. Do not guess the model.
2. Never widen a tenant scope. Every store read and write takes a `tenant_id`; passing a
   different tenant's id is a defect, not a convenience.
3. Keep the package importable with zero optional dependencies. CI installs only `pytest`.
4. Run `python -m pytest -q` before claiming a change works. An exit code of 0 on a command
   that never ran the tests proves nothing.
5. Do not describe implemented behaviour as missing, or missing behaviour as implemented.
   `DEPLOYMENT.md` lists what is genuinely absent.

## Verification

```bash
python -m pip install -e . && python -m pytest -q
```
