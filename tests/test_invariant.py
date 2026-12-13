"""The premise probe: if this passes, the joke is real."""
import pytest

from proof_only.models import claim_state
from proof_only.rules import UnprovenClaimRefused, report


def test_invariant_holds():
    """A claim with no artifact hash is refused, not recorded as done."""
    with pytest.raises(UnprovenClaimRefused):
        report("")


def test_blank_artifact_refused():
    """Whitespace is not an artifact."""
    with pytest.raises(UnprovenClaimRefused):
        report("   ")


def test_no_in_progress_state_exists():
    """Unproven work cannot be represented as underway: the enum has no such member."""
    members = {m.name.lower() for m in claim_state}
    assert "in_progress" not in members
    assert members == {"proven", "unproven"}


def test_proven_claim_accepted():
    """A claim carrying an artifact hash is accepted."""
    out = report("abc123")
    assert out["state"] == "proven"
    assert out["artifact_hash"] == "abc123"
