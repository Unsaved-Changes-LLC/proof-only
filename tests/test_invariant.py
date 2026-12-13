"""The premise probe: if this passes, the joke is real."""
import pytest
from proof_only.rules import retry
from proof_only.rules import RetryRefused


def test_invariant_holds():
    with pytest.raises(RetryRefused):
        retry(1)
