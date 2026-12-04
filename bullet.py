import numpy as np

class Bullet:
    def __init__(self, speed, power, x, y):
        self.speed = speed
        self.position = np.array([x, y])
        self.power = power
        self.ready = 1