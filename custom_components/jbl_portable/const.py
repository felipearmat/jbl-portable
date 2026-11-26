"""Constants for the JBL Portable integration (Charge 5, Flip 6, Flip 4)."""

DOMAIN = "jbl_portable"

# Poll interval (seconds). 10 min: battery needs nothing faster, and every poll is a BLE
# connection next to the A2DP audio stream of the satellite phone acting as proxy.
SCAN_INTERVAL_SECONDS = 600

# A value not refreshed for this long is shown as unavailable instead of the old reading
# (a far-away speaker may be missed by the proxy for hours; seen live on a Flip 4).
STALE_AFTER_SECONDS = 3 * 3600

# Model ids (token 0x42) seen live.
MODEL_FLIP_4 = 0x1ED1
MODEL_FLIP_6 = 0x204F
MODEL_CHARGE_5 = 0x2040


def is_legacy(name: str | None) -> bool:
    """Older CSR speakers (Flip 4): one combined info frame, acknowledged writes only,
    no firmware/EQ/feedback/analytics requests."""
    return bool(name) and "flip 4" in name.lower()

# Custom GATT service/characteristics (verified on real hardware).
SERVICE_UUID = "65786365-6c70-6f69-6e74-2e636f6d0000"
WRITE_CHAR_UUID = "65786365-6c70-6f69-6e74-2e636f6d0002"
NOTIFY_CHAR_UUID = "65786365-6c70-6f69-6e74-2e636f6d0001"
