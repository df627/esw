import numpy as np

class Item:
    def __init__(self, speed, x, y):
        self.speed = speed
        self.position = np.array([x, y])
        self.run = 1