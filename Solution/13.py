import math

def circle_area(radius: float) -> float:
    return math.pi * radius ** 2

def rectangle_area(width: float, height: float) -> float:
    return width * height

def triangle_area(base: float, height: float) -> float:
    return 0.5 * base * height

def trapezoid_area(base1: float, base2: float, height: float) -> float:
    return 0.5 * (base1 + base2) * height

shape = input("Choose shape (circle, rectangle, triangle, trapezoid): ").strip().lower()

match shape:
    case 'circle':
        r = float(input("Enter radius: "))
        area = circle_area(r)
    case 'rectangle':
        w = float(input("Enter width: "))
        h = float(input("Enter height: "))
        area = rectangle_area(w, h)
    case 'triangle':
        b = float(input("Enter base: "))
        h = float(input("Enter height: "))
        rea = triangle_area(b, h)
    case 'trapezoid':
        b1 = float(input("Enter base 1: "))
        b2 = float(input("Enter base 2: "))
        h = float(input("Enter height: "))
        area = trapezoid_area(b1, b2, h)
    case _:
        print("Invalid shape.")
        exit()

print(f"Area of {shape}: {area:.2f}")