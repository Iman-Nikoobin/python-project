
class Shape:
    def area(self):
        pass

    def perimeter(self):
        pass

    def show(self):
        pass


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

    def perimeter(self):
        return 4 * self.side

    def show(self):
        print("Square:")
        for i in range(self.side):
            print("* " * self.side)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def perimeter(self):
        return 2 * 3.14 * self.radius

    def show(self):
        print("Circle:")
        print("  ***")
        print(" *   *")
        print("*     *")
        print(" *   *")
        print("  ***")


class Triangle(Shape):
    def __init__(self, base, height, side1, side2):
        self.base = base
        self.height = height
        self.side1 = side1
        self.side2 = side2

    def area(self):
        return (self.base * self.height) / 2

    def perimeter(self):
        return self.base + self.side1 + self.side2

    def show(self):
        print("Triangle:")
        for i in range(1, self.height + 1):
            print(" " * (self.height - i) + "*" * (2 * i - 1))


square = Square(4)
circle = Circle(3)
triangle = Triangle(6, 4, 5, 5)


print("Square Area:", square.area())
print("Square Perimeter:", square.perimeter())
square.show()

print("------------------")

print("Circle Area:", circle.area())
print("Circle Perimeter:", circle.perimeter())
circle.show()

print("------------------")

print("Triangle Area:", triangle.area())
print("Triangle Perimeter:", triangle.perimeter())
triangle.show()
