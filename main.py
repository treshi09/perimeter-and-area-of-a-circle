import math

class Circle:
    # This stores the radius when the Circle object is created
    def __init__(self, radius):
        self.r = radius
        
    # Calculates and returns the area (pi * r^2)
    def get_area(self):
        return math.pi * (self.r ** 2)
        
    # Calculates and returns the perimeter (2 * pi * r)
    def get_perimeter(self):
        return 2 * math.pi * self.r