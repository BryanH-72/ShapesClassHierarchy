from rectangle import Rectangle

class Square(Rectangle):
    def __init__(self, s, name="Square"):
        super().__init__(s, s, name) #side = both length and width
        self._side=s
    
    @property
    def side(self):
        return self._side
    
    @side.setter
    def side(self, value):
        self._side=value
        self.length=value
        self.width=value #area auto recalc from rectangle