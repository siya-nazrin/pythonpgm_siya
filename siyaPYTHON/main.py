from graphics import rect

l = float(input("Enter length of rectangle: "))
b = float(input("Enter breadth of rectangle: "))
rect.rect(l,b)


from graphics import cir

r = float(input("\nEnter radius of circle: "))
cir.circle(r)


from graphics.ThreeD_Graphics import cubo

l = float(input("\nEnter length of cuboid: "))
b = float(input("Enter breadth of cuboid: "))
h = float(input("Enter height of cuboid: "))
cubo.cuboid(l,b,h)


from graphics.ThreeD_Graphics import sphere

r = float(input("\nEnter radius of sphere: "))
sphere.sphere(r)
