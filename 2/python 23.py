import math as m

x = int(input())
e = 0.001
k = 0
while(k <= 10 ):
    k += 1
    y = ((-1)**k) * (x**(2*k + 1))/(m.factorial(k)*(2*k+1))
    print(y)
