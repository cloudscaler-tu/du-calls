import pytest

from du_calls.call_end import call_ended


def event(*legs):
    return {
        "conversation_id": "c-401",
        "participants": [{"purpose": p, "state": s} for p, s in legs],
    }


def test_customer_hung_up():
    e = event(("customer", "disconnected"), ("agent", "disconnected"))
    assert call_ended(e) == (True, "ended")


def test_customer_terminated():
    assert call_ended(event(("customer", "terminated"), ("agent", "connected"))) == (True, "ended")


def test_transfer_first_agent_left():
    e = event(("customer", "connected"), ("agent", "disconnected"), ("agent", "connected"))
    assert call_ended(e) == (False, "customer_on_call")


def test_transfer_next_agent_ringing():
    e = event(("customer", "connected"), ("agent", "disconnected"), ("agent", "alerting"))
    assert call_ended(e) == (False, "customer_on_call")


def test_back_in_queue_after_transfer():
    e = event(("customer", "connected"), ("acd", "connected"), ("agent", "disconnected"))
    assert call_ended(e) == (False, "customer_on_call")


def test_agent_still_on_after_customer_left():
    e = event(("customer", "disconnected"), ("agent", "connected"))
    assert call_ended(e) == (True, "ended")


def test_no_customer_leg():
    assert call_ended(event(("agent", "disconnected"), ("acd", "disconnected"))) == (
        False,
        "no_customer",
    )


def test_missing_participants_raises():
    with pytest.raises(ValueError):
        call_ended({"conversation_id": "c-401"})


def test_empty_participants_raises():
    with pytest.raises(ValueError):
        call_ended(event())


def test_participants_not_a_list_raises():
    with pytest.raises(ValueError):
        call_ended({"conversation_id": "c-401", "participants": {"purpose": "customer"}})
