import numpy as np

from src.spacecraft import Spacecraft
from src.simulation import simulate_orbit


def test_circular_orbit_simulation():
    satellite = Spacecraft(
        name="TestSat",
        mass=500,
        position=[7000000, 0, 0],
        velocity=[0, 7546, 0]
    )

    result = simulate_orbit(
        satellite,
        duration=100,
        time_step=1
    )

    assert result.success
    assert len(result.t) > 0
    assert np.isclose(result.t[-1], 100)

from src.simulation import check_earth_collision


def test_earth_collision_detection():
    satellite = Spacecraft(
        name="CollisionTest",
        mass=500,
        position=[7000000, 0, 0],
        velocity=[0, 7000, 0]
    )

    result = simulate_orbit(
        satellite,
        duration=6000,
        time_step=1
    )

    assert check_earth_collision(result) is True