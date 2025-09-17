from math import exp
from time import perf_counter
from itertools import filterfalse
import rand
from string import ascii_lowercase,ascii_letters,ascii_uppercase
def check(value):
    result = ""
    n = 0
    if value != "":
        try:
            float(value)
            if (float(value) % 1 > 0 and float(value) < 0):
                result = float(value)
            else:
                result = None
        except ValueError:
            for j in range(0,len(str(value))):
                n = 0
                let = "EUIOAY"
                fl = list(filterfalse(lambda x:x in let,value))
                if str(value)[j:j + 1] not in fl:
                    n += 1
                    result += (str(value)[j:j + 1])
            if (n == 0):
                result = None
    else:
        print("pusto")
        result = None
    return result
def vvod(array):
    a = ''
    while True:
        a = input("vvedite znachenye: ")

        if a == "end":
            break
        result = check(a)
        if result is not None:
            array.append(result)
def decorator(func):
    def funkcia(list):
        start_time = perf_counter()
        simv = 0
        result_simv = 0
        poisk_simv = None
        for i in range(0,len(list)):
            if type(list[i]) is float:
                list[i] = exp((list[i]) / 2)
            else:
                if poisk_simv is None and simv == 3:
                    poisk_simv = list[i]
                else:
                    for j in range(0, len(str(list[i]))):
                        simv += 1
                        if(simv == 3):
                            poisk_simv = (str(list[i])[j:j + 1])
        for i in range(0, len(list)):
            if type(list[i]) is str:
                for j in range(0,len(str(list[i]))):
                    if (poisk_simv == list[i][j:j + 1]):
                        result_simv += 1
        end_time = perf_counter()
        all_time = end_time - start_time
        return result_simv, func(list)
    return funkcia
@decorator
def calc(list):
    time1 = perf_counter()
    bukvi = []
    chisla =[]
    c = 0
    s = 0
    for i in list:
        if type(i) is float:
            chisla.append(i)
        else:
            bukvi.append(i)
    minimum = lambda a, b: a if a < b else b
    summ = lambda a,b: a + len(b)
    for i in range(len(chisla)):
        c = minimum(chisla[i],c)
    for i in range(len(bukvi)):
        s = summ(s,bukvi[i])
    alltime = -1 * (time1 - perf_counter())
    return c,s
a = 0
massiv= []
ch1 = list(ascii_lowercase)
ch2 = list(ascii_letters)
ch3 = list(ascii_uppercase)
vvod(massiv)
print(massiv)
print(calc(massiv))
for i in ch1:
    if check(i) != None:
        print("1." + check(i))
for i in ch2:
    if check(i) != None:
        print("2." + check(i))
for i in ch3:
    if check(i) != None:
        print("3." + check(i))