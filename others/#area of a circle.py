#area of a circle


def findArea(r):
    PI = 3.142
    return PI  * (r*r)
print ('Area is %.6f' % findArea(5)) 


#using math library
import math
def area(r):
    area = math.pi* pow(r,2)
    return print('Area of a circle is:', area)
area(4)



