import numpy as np

from src.spacecraft import Spacecraft
from src.simulation import simulate_orbit, check_earth_collision
from src.visualization import plot_orbit
from src.config import get_simulation_settings, get_spacecraft_details

from src.analysis import (
    generate_orbital_report,
    calculate_distance,
    calculate_eccentricity,
    calculate_orbital_period,
    calculate_energy,
    calculate_circular_velocity,
    calculate_altitude,
    calculate_speed,
    classify_orbit,
    calculate_specific_energy,
    calculate_semi_major_axis,
    calculate_perigee,
    calculate_apogee,
)


# Get spacecraft details
name, mass, position, velocity = get_spacecraft_details()
# Create spacecraft
satellite = Spacecraft(
    name=name,
    mass=mass,
    position=position,
    velocity=velocity
)


duration, time_step = get_simulation_settings()

try:
    result = simulate_orbit(
        satellite,
        duration=duration,
        time_step=time_step
    )

except (ValueError, RuntimeError) as error:
    print("\nSimulation failed!")
    print("Reason:", error)
    exit()
    
if result.success:
    print("\nSimulation completed successfully.")
else:
    print("\nSimulation failed:", result.message)

print("\n--- Final Spacecraft State ---")
print("Spacecraft:", satellite.name)
print("Mass:", satellite.mass, "kg")
print("Final position:", result.y[:3, -1], "m")
print("Final velocity:", result.y[3:, -1], "m/s")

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

specific_energy = calculate_specific_energy(result)

print("\n--- Specific Orbital Energy ---")
print("Initial:", specific_energy[0], "J/kg")
print("Final:", specific_energy[-1], "J/kg")

collision = check_earth_collision(result)

print("\n--- Collision Analysis ---")
print("Earth collision:", collision)

if collision:
    impact_time = result.t_events[0][0]
    impact_state = result.y_events[0][0]

    print("Impact time:", impact_time, "seconds")
    print("Impact position:", impact_state[:3], "m")
    print("Impact velocity:", impact_state[3:], "m/s")
else:
    print("No collision detected.")

semi_major_axis = calculate_semi_major_axis(result)

if semi_major_axis is not None:
    print("Semi-major axis:", semi_major_axis[0], "m")
else:
    print("Semi-major axis: Undefined for a parabolic trajectory.")


perigee = calculate_perigee(result)
apogee = calculate_apogee(result)

print("\n--- Orbital Geometry ---")
print("Perigee:", perigee[0] / 1000, "km")
if apogee is not None:
    print("Apogee:", apogee[0] / 1000, "km")
else:
    print("Apogee: No finite apogee (escaping trajectory)")
orbit_type = classify_orbit(result)

print("\n--- Orbit Classification ---")
print("Orbit Type:", orbit_type)

report = generate_orbital_report(result)

print("\n--- ORBITAL REPORT ---")

for key, value in report.items():
    print(f"{key}: {value}")

plot_orbit(result)



