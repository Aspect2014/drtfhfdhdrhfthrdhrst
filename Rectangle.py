class rectangle:
       def __init__(self,l,w):
              self.l=l
              self.w=w
       def area(self):
              return self.l*self.w
obj=rectangle(67,76)
print("area of rectangle-",obj.area())   