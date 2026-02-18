from circle import Circle
from rectangle import Rectangle
from square import Square

def main():
    print("SHAPES CLASS HIERARCHY")
    print("-" * 40)
    
    #making a list of different shapes
    shapes = [
        Circle(0, 0, 4, "Circle_1"),
        Circle(5, 5, 9, "Circle_2"),
        Rectangle(10, 20, "Rectangle_1"),
        Rectangle(30, 20, "Rectangle_2"),
        Square(10, "Square")
    ]
    
    #polymorphism - loop through and call same methods
    print("\n--- Polymorphism ---")
    for shape in shapes:
        print(f"{shape.name} Area = {shape.area:.5f}")
    
    #testing setters with auto recalc
    print("\n--- Getter/Setter ---")
    
    #circle test
    c = shapes[0]
    print(f"\nCircle_1 Current: {c.radius} {c.area:.5f}")
    c.radius = 8 #double it
    print(f"Circle_1 Doubled: {c.radius} {c.area:.5f}")
    
    #rectangle test
    r = shapes[2]
    print(f"\nRectangle_1 Current: {r.length} {r.width} {r.area:.5f}")
    r.length = 20
    r.width = 40 #both doubled
    print(f"Rectangle_1 Doubled: {r.length} {r.width} {r.area:.5f}")
    
    #square test
    s = shapes[4]
    print(f"\nSquare Current: {s.side} {s.area:.5f}")
    s.side = 20 #double side
    print(f"Square Doubled: {s.side} {s.area:.5f}")

if __name__ == "__main__":
    main()