#Distance calculation
import math
def distance(x1,x2,x3,y1,y2,y3):
    dist = math.sqrt(pow(x2-x1,2)+pow(y2-y1,2))
    return dist
x1 = int(input('Enter x1 :'))
x2 = int(input('Enter x2 :'))
x3 = int(input('Enter x3 :'))
y1 = int(input('Enter y1 :'))
y2 = int(input('Enter y2 :'))
y3 = int(input('Enter y3 :'))
print(distance(x1,x2,x3,y1,y2,y3))