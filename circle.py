from basic_shape import BasicShape
import math

class Circle(BasicShape):
    def __init__(self, x, y, r, name="Circle"):
        super().__init__(name)
        self._x_center=x
        self._y_center=y
        self._radius=r
        self.calc_area() #calc area right away
    
    @property
    def x_center(self):
        return self._x_center
    
    @property
    def y_center(self):
        return self._y_center
    
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        self._radius=value
        self.calc_area() #auto recalc
    
    #pi r squared
    def calc_area(self):
        self.area = math.pi * (self._radius ** 2)