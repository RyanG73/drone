"""High-level drone flight control."""

from mavsdk import System


async def connect(address: str = "udp://:14540") -> System:
    """Connect to a drone and wait for it to be discovered."""
    drone = System()
    await drone.connect(system_address=address)

    print("Waiting for drone to connect...")
    async for state in drone.core.connection_state():
        if state.is_connected:
            print("Drone connected.")
            break

    return drone


async def arm_and_takeoff(drone: System, altitude: float = 10.0) -> None:
    """Arm the drone and take off to the given altitude."""
    await drone.action.set_takeoff_altitude(altitude)
    await drone.action.arm()
    await drone.action.takeoff()


async def land(drone: System) -> None:
    """Land the drone."""
    await drone.action.land()
