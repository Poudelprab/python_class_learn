import math
print(math.pi)
print(math.sqrt(23.456))

def area(radius):
    return math.pi * radius ** 2
def circumference(radius):
    return 2 * math.pi * radius

if __name__ == "__main__":
    radius = 5
    circle_area = area(radius)
    circle_circumference = circumference(radius)
    print(f"Area of circle with radius {radius}: {circle_area:.2f}")
    print(f"Circumference of circle with radius {radius}: {circle_circumference:.2f}")