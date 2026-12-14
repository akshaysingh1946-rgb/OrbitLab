import numpy as np
from src.environment import Earth

def calculate_distance(solution):

    x = solution.y[0]
    y = solution.y[1]
    z = solution.y[2]

    distance = np.sqrt(x**2 + y**2 + z**2)

    return distance


def calculate_energy(solution, spacecraft):

    position = solution.y[:3]
    velocity = solution.y[3:]

    distance = np.linalg.norm(position, axis=0)
    speed_squared = np.sum(velocity**2, axis=0)

    kinetic_energy = 0.5 * spacecraft.mass * speed_squared

    potential_energy = (
        -Earth.mu * spacecraft.mass / distance
    )

    total_energy = kinetic_energy + potential_energy

    return total_energy
def calculate_circular_velocity(radius):

    velocity = np.sqrt(Earth.mu / radius)

    return velocity
def calculate_speed(solution):

    velocity = solution.y[3:]

    speed = np.linalg.norm(velocity, axis=0)

    return speed
def calculate_altitude(solution):

    distance = calculate_distance(solution)

    altitude = distance - Earth.radius

    return altitude
def calculate_orbital_period(radius):

    period = 2 * np.pi * np.sqrt(
        radius**3 / Earth.mu
    )

    return period
def calculate_eccentricity(solution):

    position = solution.y[:3]
    velocity = solution.y[3:]

    r = np.linalg.norm(position, axis=0)
    v = np.linalg.norm(velocity, axis=0)

    angular_momentum = np.cross(
        position.T,
        velocity.T
    ).T

    eccentricity_vector = (
        np.cross(velocity.T, angular_momentum.T).T / Earth.mu
        - position / r
    )

    eccentricity = np.linalg.norm(
        eccentricity_vector,
        axis=0
    )

    return eccentricity