def check(value):
    result = ""
    n = 0
    if (value != None):
        try:
            float(value)
            if (float(value) % 1 > 0 and float(value) < 0):
                result = float(value)
            else:
                result = None
        except ValueError:
            for j in range(0,len(str(value))):
                n = 0
                if str(value)[j:j + 1] in "EUIOAY":
                    n += 1
                    result += (str(value)[j:j + 1])
            if (n == 0):
                result = None

    else:
        print("pusto")
        result = None
    return result
def vvod(array):
    a = None
    while True:
        a = input("vvedite znachenye: ")

        if a == "end":
            break
        result = check(a)
        if result is not None:
            array.append(result)

def decorator(func):
    def funkcia(list):
        simv = 0
        result_simv = 0
        poisk_simv = None
        for i in range(0,len(list)):
            if type(list[i]) is float:
                list[i] *= 2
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
        return result_simv, func(list)
    return funkcia
@decorator
#Вывод(декоратор повторение третьей буквы,(стандартные значения мин.число и кол-во повторений всех букв))
def calc(list):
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
    for i in range(len(chisla)):
        c = minimum(chisla[i],c)
    for i in range(len(bukvi)):
        for j in range(0,len(bukvi[i])):
            s += 1
    return c,s
massiv= []
vvod(massiv)
print(massiv)
print(calc(massiv))
print(massiv)

