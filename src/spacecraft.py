import numpy as np


class Spacecraft:

    def __init__(self, name, mass, position, velocity):

        self.name = name
        self.mass = mass

        self.position = np.array(position, dtype=float)
        self.velocity = np.array(velocity, dtype=float)