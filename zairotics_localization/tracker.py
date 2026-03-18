import math

class Tracker:
    def __init__(self, position):
        self.position = position
        self.previous_position = (position.x, position.y)

    def move(self, dx, dy):
        self.previous_position = (self.position.x, self.position.y)
        self.position.update(dx, dy)

    def distance_traveled(self):
        x1, y1 = self.previous_position
        x2, y2 = self.position.get_coordinates()

        return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)