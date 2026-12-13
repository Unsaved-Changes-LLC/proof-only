# PROOF ONLY

Generated from this seed's own `blueprint.db_schema` and `blueprint.core_logic` in the
InvestArch register. The domain model is **parsed from the seed's SQL DDL**, not invented.

## The gap this addresses

An agent whose only admissible output is forensic. A claim without an artifact hash is reported as not done, and the state machine carries no vocabulary for in-progress, so partial work is indistinguishable from no work at all.

## What is implemented

| Module | Role |
|---|---|
| `proof_only/models.py` | dataclasses and enums parsed from the blueprint DDL |
| `proof_only/store.py` | tenant-scoped, idempotent record store |
| `proof_only/rules.py` | core-logic invariants and money validation |
| `proof_only/cli.py` | runnable demo |

Tables parsed: `agent_claim`
Enums parsed: `claim_state`

## What is NOT implemented

The blueprint's named runtime stack is **not** built here. This package is the
persistence and rule layer only: stdlib Python, no database, no HTTP API, no UI.
Every module states its own scope.

## Tests

```
python -m pytest -q
```

Tests cover tenant isolation, refusal of an empty tenant, idempotent re-add,
contradictory-duplicate refusal, and money validation rejecting negative and NaN.

## Core logic source

```
report() raises UnprovenClaimRefused when no artifact hash is supplied, and claim_state declares no in-progress member, so unproven work cannot be represented as underway.
```
