"""Tenant-scoped, idempotent record store for the generated model."""
from typing import Any, Dict, List
from .models import agent_claim, claim_state, TenantViolation


class Store:
    """In-process store. Every read is scoped to one tenant id."""

    def __init__(self) -> None:
        self._rows: Dict[str, Dict[str, List[Any]]] = {}

    def add(self, tenant_id: str, kind: str, row: Any) -> Any:
        if not tenant_id:
            raise TenantViolation("tenant_id is required")
        bucket = self._rows.setdefault(tenant_id, {}).setdefault(kind, [])
        key = getattr(row, "record_id", None)
        if key is None:
            if row in bucket:
                return row
            bucket.append(row)
            return row
        for existing in bucket:
            if getattr(existing, "record_id", None) == key:
                if existing != row:
                    raise TenantViolation("contradictory duplicate for %s" % key)
                return existing
        bucket.append(row)
        return row

    def all(self, tenant_id: str, kind: str) -> List[Any]:
        return list(self._rows.get(tenant_id, {}).get(kind, []))

    def get(self, tenant_id: str, kind: str, key: str) -> Any:
        for row in self.all(tenant_id, kind):
            if getattr(row, "record_id", None) == key:
                return row
        raise KeyError("%s %s not found for tenant" % (kind, key))
