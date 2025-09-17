import random

print(random.randint(2,35))

import math as m

x = float(input("vvedite x: "))
z = int(input("vvedite z: "))
if (x == 2.33 ):
    y = (x**2)   - (2*(x**(3*z))) + float(3.222) + ((2.5)**5)
elif (x > 15):
    y = m.sin(m.pi * x**3) + m.tan(x**3)
elif (0<=x<=3):
    y = m.sqrt(x**5 + m.cos(9*x)) - pow(m.e,3*x)
                    
print(y)
