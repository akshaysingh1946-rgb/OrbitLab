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

def calculate_specific_energy(solution):

    position = solution.y[:3]
    velocity = solution.y[3:]

    distance = np.linalg.norm(position, axis=0)
    speed_squared = np.sum(velocity**2, axis=0)

    specific_energy = (
        0.5 * speed_squared
        - Earth.mu / distance
    )

    return specific_energy

def calculate_semi_major_axis(solution):

    specific_energy = calculate_specific_energy(solution)

    if np.any(np.isclose(specific_energy, 0, atol=1e-10)):
        return None

    semi_major_axis = -Earth.mu / (2 * specific_energy)

    return semi_major_axis

def calculate_perigee(solution):

    position = solution.y[:3]
    velocity = solution.y[3:]

    angular_momentum = np.cross(
        position.T,
        velocity.T
    )

    h_squared = np.sum(angular_momentum**2, axis=1)

    eccentricity = calculate_eccentricity(solution)

    perigee = h_squared / (
        Earth.mu * (1 + eccentricity)
    )

    return perigee

def calculate_perigee_altitude(solution):

    return calculate_perigee(solution) - Earth.radius

def calculate_apogee_altitude(solution):

    apogee = calculate_apogee(solution)

    if apogee is None:
        return None

    return apogee - Earth.radius

def calculate_apogee(solution):

    eccentricity = calculate_eccentricity(solution)

    if np.any(eccentricity >= 1):
        return None

    a = calculate_semi_major_axis(solution)

    apogee = a * (1 + eccentricity)

    return apogee

def classify_orbit(solution):

    eccentricity = calculate_eccentricity(solution)[0]
    
    if np.isclose(eccentricity, 0, atol=1e-3):
        return "Circular Orbit"

    elif eccentricity < 1:
        return "Elliptical Orbit"

    elif np.isclose(eccentricity, 1, atol=1e-3):
        return "Parabolic Trajectory"

    else:
        return "Hyperbolic Trajectory"

def generate_orbital_report(solution):

    apogee = calculate_apogee(solution)
    semi_major_axis = calculate_semi_major_axis(solution)

    report = {
        "orbit_type": classify_orbit(solution),

        "semi_major_axis_km": (
            semi_major_axis[0] / 1000
            if semi_major_axis is not None
            else None
        ),

        "eccentricity": calculate_eccentricity(solution)[0],

        "perigee_km": calculate_perigee(solution)[0] / 1000,

        "apogee_km": (
            apogee[0] / 1000
            if apogee is not None
            else None
        ),

        "specific_energy": calculate_specific_energy(solution)[0]
    }

    return report