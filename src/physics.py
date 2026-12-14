import numpy as np
from src.environment import Earth


def gravitational_acceleration(position):

    position = np.array(position, dtype=float)

    r = np.linalg.norm(position)

    if r == 0:
        raise ValueError("Satellite cannot be at Earth's center")

    acceleration = -Earth.mu * position / r**3

    return acceleration