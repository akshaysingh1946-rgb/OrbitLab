import matplotlib.pyplot as plt
from src.environment import Earth


def plot_orbit(solution):

    x = solution.y[0]
    y = solution.y[1]

    plt.figure(figsize=(8, 8))

    # Satellite trajectory
    plt.plot(x, y, label="Satellite trajectory")

    # Earth
    earth = plt.Circle(
        (0, 0),
        Earth.radius,
        color="royalblue",
        alpha=0.6,
        label="Earth"
    )

    plt.gca().add_patch(earth)

    # Starting point
    plt.scatter(x[0], y[0], color="green", label="Start")

    # Final position
    plt.scatter(x[-1], y[-1], color="red", label="End")

    # Satellite position
    plt.scatter(x[-1], y[-1], color="black", marker="*", s=150)

    plt.xlabel("X Position (m)")
    plt.ylabel("Y Position (m)")

    plt.title("OrbitLab - Satellite Trajectory")

    plt.xlim(-8e6, 8e6)
    plt.ylim(-8e6, 8e6)

    plt.axis("equal")
    plt.grid()
    plt.legend()

    plt.show()