import numpy as np

class rectangle_class:
    def __init__(self, a, b):
        self._a = a
        self._b = b

    def __repr__(self):
        return f"Rectangle with width(a) of {self._a}, and length(b) of {self._b}"
    def area(self):
        return self._a * self._b

    def perimeter(self):
        return 2 * (self._a + self._b)

    def diagonal(self):
        return np.sqrt(self._a**2 + self._b**2)

    def set_perimeters(self, a = None, b=None):
        if not a is None:
            self._a = a

        if not b is None:
            self._b = b
        
rec = rectangle_class(3,4)
rec

rec.area()

rec.perimeter()

rec.diagonal()

rec.set_perimeters(a=5, b=6)

rec