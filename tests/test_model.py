"""Behavioural tests: tenant isolation, idempotency, rule enforcement."""
import pytest
from proof_only.models import agent_claim, claim_state
from proof_only.store import Store
from proof_only.rules import validate_price
from proof_only.models import TenantViolation, DomainError


def test_schema_has_columns():
    from proof_only.models import SCHEMA
    assert "agent_claim" in SCHEMA
    assert len(SCHEMA["agent_claim"]) >= 2


def test_add_and_read_back():
    st = Store()
    row = agent_claim()
    st.add("t1", "agent_claim", row)
    assert len(st.all("t1", "agent_claim")) == 1


def test_tenant_isolation():
    st = Store()
    st.add("t1", "agent_claim", agent_claim())
    assert st.all("t2", "agent_claim") == []


def test_empty_tenant_refused():
    st = Store()
    with pytest.raises(TenantViolation):
        st.add("", "agent_claim", agent_claim())


def test_idempotent_same_row():
    st = Store()
    a = agent_claim()
    st.add("t1", "agent_claim", a)
    st.add("t1", "agent_claim", a)
    assert len(st.all("t1", "agent_claim")) == 1


def test_negative_price_refused():
    with pytest.raises(DomainError):
        validate_price(-1.0)


def test_nan_price_refused():
    with pytest.raises(DomainError):
        validate_price(float('nan'))


def test_valid_price_accepted():
    assert validate_price(12.5) == 12.5



def test_enum_members():
    assert claim_state('proven').value == 'proven'
