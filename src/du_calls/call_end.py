"""DU-401: decide whether a call has really ended (transfers are not an end)."""


def call_ended(event: dict) -> tuple[bool, str]:
    """Return (ended?, reason). See ticket DU-401."""
    if not isinstance(event, dict):
        raise ValueError("event must be a dictionary")

    if not isinstance(event.get("conversation_id"), str):
        raise ValueError("conversation_id must be a string")

    participants = event.get("participants")
    if not isinstance(participants, list) or not participants:
        raise ValueError("participants must be a non-empty list")

    for participant in participants:
        if not isinstance(participant, dict):
            raise ValueError("each participant must be a dictionary")
        if not isinstance(participant.get("purpose"), str):
            raise ValueError("participant purpose must be a string")
        if not isinstance(participant.get("state"), str):
            raise ValueError("participant state must be a string")

    customer_states = [
        participant["state"] for participant in participants if participant["purpose"] == "customer"
    ]
    if not customer_states:
        return False, "no_customer"
    if all(state in ("disconnected", "terminated") for state in customer_states):
        return True, "ended"
    return False, "customer_on_call"
