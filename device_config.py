"""Select a supported Hotone pedal from one human-readable environment value."""
from __future__ import annotations

import os
from collections.abc import Mapping


PROFILE_PIDS = {"mini": 0x0080, "ampero": 0x0012}
PROFILE_DEFAULTS = {
    "mini": {"read_only": False, "save": True, "restore": True},
    # Edit-buffer writes and same-slot save were verified on original Ampero.
    # Multi-patch restore remains opt-in until it receives equivalent testing.
    "ampero": {"read_only": False, "save": True, "restore": False},
    "custom": {"read_only": True, "save": False, "restore": False},
}


def resolve(env: Mapping[str, str] | None = None) -> tuple[str, int]:
    values = os.environ if env is None else env
    requested = (values.get("AMPERO_DEVICE") or "mini").strip().lower()
    if requested == "original":
        requested = "ampero"
    if requested not in PROFILE_PIDS:
        choices = ", ".join(PROFILE_PIDS)
        raise ValueError(f"AMPERO_DEVICE must be one of: {choices}")
    raw_pid = (values.get("AMPERO_USB_PID") or "").strip()
    pid = int(raw_pid, 0) if raw_pid else PROFILE_PIDS[requested]
    active = next((name for name, known_pid in PROFILE_PIDS.items() if known_pid == pid), "custom")
    return active, pid


PROFILE, USB_PID = resolve()
DEFAULTS = PROFILE_DEFAULTS[PROFILE]
