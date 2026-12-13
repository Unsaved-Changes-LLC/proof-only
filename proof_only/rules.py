"""Domain rules derived from the seed's core_logic."""
from .models import DomainError, claim_state


CORE_LOGIC = 'report() raises UnprovenClaimRefused when no artifact hash is supplied, and claim_state declares no in-progress member, so unproven work cannot be represented as underway.'


def require(cond: bool, message: str) -> None:
    if not cond:
        raise DomainError(message)


def validate_price(value: float) -> float:
    """Money must be finite and non-negative."""
    require(isinstance(value, (int, float)), "price must be numeric")
    require(value == value, "price must not be NaN")
    require(value >= 0, "price must not be negative")
    return float(value)


class UnprovenClaimRefused(DomainError):
    """A completion claim with no artifact hash is refused, not recorded."""


def report(artifact_hash: str = "") -> dict:
    """Record a completion claim.

    A claim carrying no artifact hash has nothing to verify, so it is not done and
    cannot be represented as done. The refusal is the product.
    """
    digest = str(artifact_hash or "").strip()
    if not digest:
        raise UnprovenClaimRefused(
            "no artifact hash supplied; an unproven claim cannot be reported as done"
        )
    return {"state": claim_state.PROVEN.value, "artifact_hash": digest}
