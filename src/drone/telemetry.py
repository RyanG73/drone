"""Telemetry reading and streaming."""

from mavsdk import System


async def print_position(drone: System) -> None:
    """Print position updates until cancelled."""
    async for position in drone.telemetry.position():
        print(
            f"Lat: {position.latitude_deg:.6f}, "
            f"Lon: {position.longitude_deg:.6f}, "
            f"Alt: {position.relative_altitude_m:.1f}m"
        )
