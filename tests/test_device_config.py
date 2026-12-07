import pytest

import device_config as dc


def test_named_profiles_select_their_usb_product():
    assert dc.resolve({"AMPERO_DEVICE": "mini"}) == ("mini", 0x0080)
    assert dc.resolve({"AMPERO_DEVICE": "ampero"}) == ("ampero", 0x0012)
    assert dc.resolve({"AMPERO_DEVICE": "original"}) == ("ampero", 0x0012)
    assert dc.PROFILE_DEFAULTS["mini"] == {"read_only": False, "save": True, "restore": True}
    assert dc.PROFILE_DEFAULTS["ampero"] == {"read_only": False, "save": True, "restore": False}


def test_pid_override_wins_and_unknown_pid_is_safe_custom_profile():
    assert dc.resolve({"AMPERO_DEVICE": "mini", "AMPERO_USB_PID": "0x0012"}) == ("ampero", 0x0012)
    assert dc.resolve({"AMPERO_DEVICE": "mini", "AMPERO_USB_PID": "0x9999"}) == ("custom", 0x9999)
    assert dc.PROFILE_DEFAULTS["custom"] == {"read_only": True, "save": False, "restore": False}


def test_unknown_named_profile_is_rejected():
    with pytest.raises(ValueError, match="AMPERO_DEVICE"):
        dc.resolve({"AMPERO_DEVICE": "stage"})
