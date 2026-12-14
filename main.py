from src.spacecraft import Spacecraft
from src.simulation import simulate_orbit,check_earth_collision
from src.visualization import plot_orbit
from src.analysis import calculate_distance,calculate_eccentricity,calculate_orbital_period,calculate_energy,calculate_circular_velocity,calculate_altitude,calculate_speed
import numpy as np

satellite = Spacecraft(
    name="OrbitLab-1",
    mass=500,
    position=[7000000, 0, 0],
    velocity=[0, 7000, 0]
)

result = simulate_orbit(
    satellite,
    duration=6000,
    time_step=1
)

print("Simulation successful:", result.success)
print("Final position:", result.y[:3, -1])
print("Final velocity:", result.y[3:, -1])

distance = calculate_distance(result)

print("Initial distance:", distance[0])
print("Final distance:", distance[-1])
print("Minimum distance:", np.min(distance))
print("Maximum distance:", np.max(distance))

energy = calculate_energy(result, satellite)

print("\n--- Energy Analysis ---")
print("Initial Energy:", energy[0])
print("Final Energy:", energy[-1])
print("Minimum Energy:", np.min(energy))
print("Maximum Energy:", np.max(energy))

print("Energy Variation:", np.max(energy) - np.min(energy))

radius = distance[0]

circular_velocity = calculate_circular_velocity(radius)

print("\n--- Orbital Parameters ---")
print("Circular orbital velocity:", circular_velocity, "m/s")

speed = calculate_speed(result)

print("\n--- Speed Analysis ---")
print("Initial speed:", speed[0])
print("Final speed:", speed[-1])
print("Minimum speed:", np.min(speed))
print("Maximum speed:", np.max(speed))


altitude = calculate_altitude(result)

print("\n--- Altitude Analysis ---")
print("Initial altitude:", altitude[0] / 1000, "km")
print("Final altitude:", altitude[-1] / 1000, "km")
print("Minimum altitude:", np.min(altitude) / 1000, "km")
print("Maximum altitude:", np.max(altitude) / 1000, "km")


period = calculate_orbital_period(distance[0])

print("\n--- Orbital Period ---")
print("Orbital period:", period, "seconds")
print("Orbital period:", period / 60, "minutes")


eccentricity = calculate_eccentricity(result)

print("\n--- Orbital Eccentricity ---")
print("Initial eccentricity:", eccentricity[0])
print("Final eccentricity:", eccentricity[-1])
print("Maximum eccentricity:", np.max(eccentricity))

collision = check_earth_collision(result)

print("Earth collision:", collision)
print("Simulation successful:", result.success)
print("Impact time:", result.t_events)
print("Impact state:", result.y_events)


plot_orbit(result)

