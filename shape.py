from abc import ABC, abstractmethod
import math

class Polygon(ABC):
    @abstractmethod
    def area(self):
        pass

class Triangle(Polygon):
    def __init__(self, base, height):
        self._base = base
        self._height = height

    def area(self):
        return 0.5 * self._base * self._height


class Rectangle(Polygon):
    def __init__(self, length, width):
        self._length = length
        self._width = width

    def area(self):
        return self._length * self._width


class Circle(Polygon):
    def __init__(self, radius):
        self._radius = radius

    def area(self):
        return math.pi * self._radius ** 2

def main():
    print("Polygon Area Calculator")
    print("1. Triangle")
    print("2. Rectangle")
    print("3. Circle")
    choice = input("Choose a polygon (1/2/3): ")

    if choice == "1":
        base = float(input("Enter base of triangle: "))
        height = float(input("Enter height of triangle: "))
        polygon = Triangle(base, height)
    elif choice == "2":
        length = float(input("Enter length of rectangle: "))
        width = float(input("Enter width of rectangle: "))
        polygon = Rectangle(length, width)
    elif choice == "3":
        radius = float(input("Enter radius of circle: "))
        polygon = Circle(radius)
    else:
        print("Invalid choice.")
        return

    print(f"Area: {polygon.area():.2f}")

if __name__ == "__main__":
    main()