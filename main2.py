import Bike as b
import Car as c
import Plane as p

bike = b.Bike("Honda Bike")
car = c.Car("OD car ")
plane = p.Plane("Air Blue plan")
 
list = [ bike, car, plane]

for i in list:
    i.moving()
