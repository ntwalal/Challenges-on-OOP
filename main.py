#comining two coordinate points
class Point:
    #constructor
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    #convert number to string
    def __str__(self):
        return "({0},{1})".format(self.x,self.y) #accessing the points &storing in an order
    #special function to add the two points
    def __add__(self, other):
        x=self.x+other.x
        y=self.y+other.y
        return Point(x,y)
#objects for class
p1=Point(1,2)
p2=Point(2,4)
print(p1+p2)
