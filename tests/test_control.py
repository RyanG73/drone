"""Tests for drone.control module."""

from drone import control


def test_control_module_importable():
    """Smoke test: module imports without error."""
    assert hasattr(control, "connect")
    assert hasattr(control, "arm_and_takeoff")
    assert hasattr(control, "land")
