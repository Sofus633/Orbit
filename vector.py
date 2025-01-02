import math

class Vector2:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector2({"%.2f" % round(self.x, 2)}, {"%.2f" % round(self.y, 2)})"

    def __add__(self, other):

        if type(other) == list or type(other) == tuple:
            return [self.x + other[0], self.y + other[1]]
        return Vector2(self.x + other.x, self.y + other.y)
    def __sub__(self, other):
        return Vector2(self.x - other.x, self.y - other.y)
    def __mul__(self, scalar):
        return Vector2(self.x * scalar, self.y * scalar)

    def __truediv__(self, scalar):
        return Vector2(self.x / scalar, self.y / scalar)

    def length(self):
        return math.sqrt(self.x **2 + self.y**2)

    def set_norm(self, newnorm):
        norm = self.length()
        if norm == 0:
            norm = 0.01
        return Vector2(self.x /norm, self.y/norm) *newnorm

    def get(self):
        return [self.x, self.y]

    def dot(self, other):
        return self.x * other.x + self.y * other.y
