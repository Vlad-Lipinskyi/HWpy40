from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14159 * self.radius ** 2 

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        return 0.5 * self.base * self.height

def print_areas(shapes: list[Shape]):
    for shape in shapes:
        print(f"{type(shape).__name__}: {shape.calculate_area()}")

shapes = [
    Rectangle(5, 4),
    Circle(3),
    Triangle(6, 2)
]

print_areas(shapes)