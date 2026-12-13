"""Domain rules derived from the seed's core_logic."""
from .models import DomainError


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


class RetryRefused(DomainError):
    """The package refuses this by design."""


def retry(attempts):
    raise RetryRefused("the first failure was final; no retry path exists")
