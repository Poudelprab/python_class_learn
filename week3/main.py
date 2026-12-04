import circle

def main():
    radius = 5
    circle_area = circle.area(radius)
    circle_circumference = circle.circumference(radius)
    print(f"Area of circle with radius {radius}: {circle_area:.2f}")
    print(f"Circumference of circle with radius {radius}: {circle_circumference:.2f}")  

if __name__ == "__main__":
    main()    