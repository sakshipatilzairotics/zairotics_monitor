class Position:
    def __init__(self, x=0.0, y=0.0):
        self.x = x
        self.y = y

    def update(self, dx, dy):
        self.x += dx
        self.y += dy

    def get_coordinates(self):
        return (self.x, self.y)