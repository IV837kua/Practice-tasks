import math

class VECTOR:
    def __init__(self, Name, x1, y1, x2, y2):
        self.Name = Name
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
    def GetLen(self):
        return math.sqrt((self.x2 - self.x1)**2 +
                         (self.y2 - self.y1)**2)
    def Plus(self, other):
        x = (self.x2 - self.x1) + (other.x2 - other.x1)
        y = (self.y2 - self.y1) + (other.y2 - other.y1)
        return VECTOR("V3", 0, 0, x, y)

    def ShowName(self):
        print("Назва вектора:", self.Name)
    def SetCoord(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2