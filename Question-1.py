from abc import ABC, abstractmethod
import math


class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length=10, breadth=5):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        return self.length * self.breadth


class Circle(Shape):
    def __init__(self, radius=7):
        self.radius = radius

    def calculate_area(self):
        return round(math.pi * self.radius * self.radius, 2)


rect = Rectangle()
circ = Circle()

print(f"Area of Rectangle (length={rect.length}, breadth={rect.breadth}): {rect.calculate_area()}")
print(f"Area of Circle (radius={circ.radius}): {circ.calculate_area()}")
