class Square:
    def __init__(self, side):
        self.side = side

    def perimeter(self):
        return 4 * self.side


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def perimeter(self):
        return 2 * 3.1416 * self.radius


class Triangle:
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def perimeter(self):
        return self.a + self.b + self.c


shapes = [
    Square(5),
    Circle(3),
    Triangle(3, 4, 5)
]

for shape in shapes:
    print(shape.perimeter())
