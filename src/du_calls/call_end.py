"""DU-401: decide whether a call has really ended (transfers are not an end)."""


def call_ended(event: dict) -> tuple[bool, str]:
    """Return (ended?, reason). See ticket DU-401."""
    raise NotImplementedError("DU-401")
