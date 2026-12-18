import numpy as np

from src.spacecraft import Spacecraft
from src.simulation import simulate_orbit
from src.analysis import calculate_eccentricity


def test_circular_orbit_eccentricity():
    satellite = Spacecraft(
        name="TestSat",
        mass=500,
        position=[7000000, 0, 0],
        velocity=[0, 7545.94684, 0]
    )

    result = simulate_orbit(
        satellite,
        duration=6000,
        time_step=10
    )

    eccentricity = calculate_eccentricity(result)

    assert np.all(eccentricity < 0.001)

from src.analysis import calculate_semi_major_axis


def test_semi_major_axis():
    satellite = Spacecraft(
        name="TestSat",
        mass=500,
        position=[7000000, 0, 0],
        velocity=[0, 7545.94684, 0]
    )

    result = simulate_orbit(
        satellite,
        duration=100,
        time_step=1
    )

    semi_major_axis = calculate_semi_major_axis(result)

    assert semi_major_axis is not None
    assert np.isclose(semi_major_axis[0], 7000000, atol=100)

from src.analysis import classify_orbit


def test_hyperbolic_orbit_classification():
    satellite = Spacecraft(
        name="EscapeTest",
        mass=500,
        position=[7000000, 0, 0],
        velocity=[0, 11000, 0]
    )

    result = simulate_orbit(
        satellite,
        duration=6000,
        time_step=10
    )

    assert classify_orbit(result) == "Hyperbolic Trajectory"

def test_elliptical_orbit_classification():
    satellite = Spacecraft(
        name="EllipticalTest",
        mass=500,
        position=[7000000, 0, 0],
        velocity=[0, 7000, 0]
    )

    result = simulate_orbit(
        satellite,
        duration=6000,
        time_step=10
    )

    assert classify_orbit(result) == "Elliptical Orbit"