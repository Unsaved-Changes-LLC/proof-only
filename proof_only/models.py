"""Domain model generated from the seed's own SQL DDL."""
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class DomainError(Exception):
    """Base error for all rule violations in this package."""


class TenantViolation(DomainError):
    """Raised when a record is touched across a tenant boundary."""


class claim_state(str, Enum):
    PROVEN = "proven"
    UNPROVEN = "unproven"

@dataclass
class agent_claim:
    id: str = None
    tenant_id: str = ""
    artifact_hash: str = ""
    price: float = 0.0
    state: str = ""


SCHEMA = {'agent_claim': ['id', 'tenant_id', 'artifact_hash', 'price', 'state']}

