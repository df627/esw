import numpy as np

class Enemy:
    def __init__(self, hp, speed, x, y, time):
        self.HP = hp
        self.speed = speed
        self.position = np.array([x, y])
        self.time = time

