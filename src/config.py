import numpy as np
from src.environment import Earth


def get_positive_number(prompt):

    while True:
        try:
            value = float(input(prompt))

            if value <= 0:
                print("Error: Value must be positive.")
                continue

            return value

        except ValueError:
            print("Error: Please enter a valid number.")

def get_number(prompt):

    while True:
        try:
            return float(input(prompt))

        except ValueError:
            print("Error: Please enter a valid number.")

def get_spacecraft_details():

    print("\n===== ORBITLAB =====")

    name = input("Enter spacecraft name: ")
    mass = get_positive_number("Enter spacecraft mass (kg): ")
    
    while True:

        print("\nInitial position (m)")

        x = get_number("X: ")
        y = get_number("Y: ")
        z = get_number("Z: ")

        position = np.array([x, y, z])

        if np.linalg.norm(position) < Earth.radius:
         print("Error: Spacecraft cannot start inside Earth.")
         continue

        break
    
    print("\nInitial velocity (m/s)")

    
    vx = get_number("VX: ")
    vy = get_number("VY: ")
    vz = get_number("VZ: ")
    velocity = np.array([vx, vy, vz])

    if np.linalg.norm(velocity) == 0:
         print("Warning: Initial velocity is zero. Spacecraft will fall toward Earth.")
    return name, mass, position, velocity

def get_simulation_settings():

    print("\n===== SIMULATION SETTINGS =====")

    duration = get_positive_number("Simulation duration (seconds): ")
    time_step = get_positive_number("Time step (seconds): ")
    while time_step > duration:
     print("Error: Time step cannot exceed simulation duration.")
     time_step = get_positive_number("Time step (seconds): ")
    return duration, time_step