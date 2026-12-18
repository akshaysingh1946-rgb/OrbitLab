import numpy as np
import pytest

from src.physics import gravitational_acceleration
from src.environment import Earth


def test_gravitational_acceleration():
    position = np.array([Earth.radius + 629000, 0, 0])

    acceleration = gravitational_acceleration(position)

    expected = -Earth.mu / np.linalg.norm(position)**2

    assert np.isclose(acceleration[0], expected)
    assert np.isclose(acceleration[1], 0)
    assert np.isclose(acceleration[2], 0)
def test_gravitational_acceleration_at_center():
    position = np.array([0, 0, 0])

    with pytest.raises(ValueError):
        gravitational_acceleration(position)