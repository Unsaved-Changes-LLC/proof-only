"""Runnable demo of the generated model and rules."""
from .models import *  # noqa
from .store import Store
from .rules import validate_price


def main() -> int:
    st = Store()
    t = "tenant-a"
    st.add(t, "agent_claim", agent_claim())
    print("rows:", {k: len(v) for k, v in [(x, st.all(t, x)) for x in SCHEMA]})
    print("price ok:", validate_price(10.0))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
