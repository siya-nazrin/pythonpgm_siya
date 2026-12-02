class rectangle:
  def __init__(self,lenghth,breadth):
     self.lenghth=lenghth
     self.breadth=breadth
     
  def area(self):
     return self.lenghth*self.breadth
     
  def perimeter(self):
     return 2*(self.lenghth+self.breadth)
     
r1=rectangle(10,5)
r2=rectangle(8,6)

print("rectangle 1")
print("area:",r1.area())
print("perimeter:",r1.perimeter())

print("rectangle 2")
print("area:",r2.area())
print("perimeter:",r2.perimeter())

if r1.area()>r2.area():
   print("\n rectangle 1 has greter area")
elif r1.area()<r2.area():
   print("\n ractangle 2 has greater area")
else:
   print("\n both rectangles have same area")
   
   


