import numpy as np
from scipy.integrate import solve_ivp
from src.environment import Earth
from src.physics import gravitational_acceleration

def check_earth_collision(solution):

    if len(solution.t_events[0]) > 0:
        print("WARNING: Spacecraft collided with Earth!")
        return True

    return False

def orbital_equations(t, state):
    

    position = state[:3]
    velocity = state[3:]

    acceleration = gravitational_acceleration(position)

    return np.concatenate((velocity, acceleration))


def simulate_orbit(spacecraft, duration, time_step):

    initial_state = np.concatenate((
        spacecraft.position,
        spacecraft.velocity
    ))

    time_values = np.arange(0, duration, time_step)

    if not np.isclose(time_values[-1], duration):
         time_values = np.append(time_values, duration)
    else:
        time_values[-1] = duration

    solution = solve_ivp(
        orbital_equations,
        (0, duration),
        initial_state,
        t_eval=time_values,
        rtol=1e-9,
        atol=1e-9,
        events=earth_collision_event
    )


    return solution

def earth_collision_event(t, state):

    position = state[:3]

    distance = np.linalg.norm(position)

    return distance - Earth.radius


earth_collision_event.terminal = True
earth_collision_event.direction = -1