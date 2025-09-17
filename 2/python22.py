import math as m

x = 3
y = 0
for x in range(3,13):
    x += 0.7
    y = m.atan(x) + m.cos(x)
    print(y)
    
